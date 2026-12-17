#!/usr/bin/env python3
"""
A Mountain Roofing - Roof Measurement Tool
==========================================

Measures a building from the FEMA / Oak Ridge National Lab "USA Structures"
building-footprint database (traced from aerial imagery) and draws the outline
on current Esri World Imagery so you can check it.

What it gives you:
  * footprint area (sq ft) and squares
  * every wall/eave edge length (ft) with its compass direction
  * total perimeter (eave / stucco cap / gutter length)
  * roof surface area for a pitch (e.g. --pitch 4 for 4/12)
  * overhang adjustment (--overhang 2 adds 2 ft on every side)
  * parapet wall area for flat roofs (--parapet N=3 --parapet S=1.5 ...)
  * a marked-up aerial image (PNG) with every edge numbered

Usage examples:
  python3 tools/roof_measure.py --address "1324 SOUTH 9TH STREET" --city DEMING
  python3 tools/roof_measure.py --latlon 32.25514,-107.77021 --pitch 3.5 --overhang 3
  python3 tools/roof_measure.py --address "500 1ST STREET" --city TULAROSA --flat \
      --parapet E=3 --parapet W=1.5 --parapet N=1.5 --parapet S=1.5

Addresses must be written the way the FEMA database stores them: house number,
then direction and street type spelled out in capitals
(e.g. "1324 SOUTH 9TH STREET", "7690 EAGLE VISTA STREET").  If the address is
not found, use --latlon with the point from Google Maps.

Accuracy: footprints are traced from imagery; check the image and field-verify
critical dimensions.  Typical error is a few percent.

Needs: python3, Pillow (pip install pillow).  Network hosts used:
services2.arcgis.com and server.arcgisonline.com.
"""
import argparse, json, math, os, sys, urllib.parse, urllib.request

FEMA = ("https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/"
        "USA_Structures_View/FeatureServer/0/query")
IMAGERY = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export"
FT = 3.28084


def get(url, params, binary=False):
    full = url + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(full, timeout=90) as r:
        data = r.read()
    return data if binary else json.loads(data)


def find_footprints(args):
    base = {"outFields": "PROP_ADDR,PROP_CITY,PROP_ZIP,SQFEET,OCC_CLS,PRIM_OCC,IMAGE_DATE",
            "outSR": "4326", "returnGeometry": "true", "f": "json"}
    if args.latlon:
        lat, lon = [float(x) for x in args.latlon.split(",")]
        base.update({"geometry": f"{lon},{lat}", "geometryType": "esriGeometryPoint",
                     "inSR": "4326", "spatialRel": "esriSpatialRelIntersects", "where": "1=1"})
        feats = get(FEMA, base).get("features", [])
        if not feats:  # point missed the roof: take nearest buildings within ~30 m
            d = 0.0003
            base.update({"geometry": f"{lon-d},{lat-d},{lon+d},{lat+d}",
                         "geometryType": "esriGeometryEnvelope"})
            feats = get(FEMA, base).get("features", [])
            feats.sort(key=lambda f: (centroid(f)[0] - lon) ** 2 + (centroid(f)[1] - lat) ** 2)
            feats = feats[:1]
        return feats
    where = "PROP_ADDR LIKE '%s'" % args.address.upper().replace("'", "''")
    if args.city:
        where += " AND PROP_CITY LIKE '%s%%'" % args.city.upper().replace("'", "''")
    base["where"] = where
    return get(FEMA, base).get("features", [])


def centroid(f):
    r = f["geometry"]["rings"][0]
    return (sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r))


def compass(deg):
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    return dirs[int(((deg % 360) + 22.5) // 45) % 8]


def measure(f, args):
    rings = f["geometry"]["rings"]
    lon0, lat0 = centroid(f)
    mx = 111320 * math.cos(math.radians(lat0)); my = 110940
    out = {"edges": [], "area_sf": 0.0, "perimeter_ft": 0.0}
    for ring in rings:
        pts = [((x - lon0) * mx, (y - lat0) * my) for x, y in ring]
        a = 0.0
        for i in range(len(pts) - 1):
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            a += x1 * y2 - x2 * y1
            L = math.hypot(x2 - x1, y2 - y1) * FT
            if L < 0.5:
                continue
            # outward side the edge faces (ring is clockwise in Esri polygons)
            heading = math.degrees(math.atan2(x2 - x1, y2 - y1))
            faces = compass(heading - 90)
            out["edges"].append({"n": len(out["edges"]) + 1, "len_ft": L, "faces": faces})
            out["perimeter_ft"] += L
        out["area_sf"] += abs(a) / 2 * FT * FT
    o = args.overhang
    n_corners = max(4, len(out["edges"]))
    out["eave_ft"] = out["perimeter_ft"] + 8 * o if o else out["perimeter_ft"]
    out["plan_sf"] = out["area_sf"] + out["perimeter_ft"] * o + 4 * o * o if o else out["area_sf"]
    factor = math.sqrt(1 + (args.pitch / 12) ** 2) if args.pitch else 1.0
    out["pitch_factor"] = factor
    out["roof_sf"] = out["plan_sf"] * factor
    para = {}
    for p in args.parapet or []:
        side, h = p.split("="); para[side.upper()] = float(h)
    out["parapet_sf"] = 0.0
    if para:
        for e in out["edges"]:
            h = para.get(e["faces"])
            if h is None:
                h = next((v for k, v in para.items() if len(k) == 1 and k in e["faces"]), para.get("ALL", 0))
            e["parapet_h"] = h
            out["parapet_sf"] += e["len_ft"] * h
    return out


def draw(f, args, path):
    from PIL import Image, ImageDraw, ImageFont
    rings = f["geometry"]["rings"]
    xs = [p[0] for r in rings for p in r]; ys = [p[1] for r in rings for p in r]
    pad = 0.0004
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    merc = lambda lon, lat: (lon * 20037508.34 / 180,
                             math.log(math.tan((90 + lat) * math.pi / 360)) * 20037508.34 / math.pi)
    a0, b0 = merc(x0, y0); a1, b1 = merc(x1, y1)
    k = 1 / math.cos(math.radians((y0 + y1) / 2)); gsd = 0.3
    W = int((a1 - a0) / k / gsd); H = int((b1 - b0) / k / gsd)
    W = max(200, min(W, 4000)); H = max(200, min(H, 4000))
    png = get(IMAGERY, {"bbox": f"{a0:.2f},{b0:.2f},{a1:.2f},{b1:.2f}", "bboxSR": 3857, "imageSR": 3857,
                        "size": f"{W},{H}", "format": "jpg", "f": "image"}, binary=True)
    tmp = path + ".raw"; open(tmp, "wb").write(png)
    im = Image.open(tmp).convert("RGB"); os.remove(tmp)
    im = im.resize((im.width * 2, im.height * 2)); W, H = im.size
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.load_default(size=18)
    except TypeError:
        font = ImageFont.load_default()
    n = 0
    for r in rings:
        P = []
        for x, y in r:
            m1, m2 = merc(x, y); P.append(((m1 - a0) / (a1 - a0) * W, (b1 - m2) / (b1 - b0) * H))
        d.line(P, fill=(255, 0, 0), width=3)
        for i in range(len(P) - 1):
            if math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) < 4:
                continue
            n += 1
            cx = (P[i][0] + P[i + 1][0]) / 2; cy = (P[i][1] + P[i + 1][1]) / 2
            d.text((cx, cy), str(n), fill=(255, 255, 0), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
    im.save(path)


def main():
    ap = argparse.ArgumentParser(description="A Mountain Roofing roof measurement tool")
    ap.add_argument("--address", help='e.g. "1324 SOUTH 9TH STREET"')
    ap.add_argument("--city", help="e.g. DEMING")
    ap.add_argument("--latlon", help="lat,lon of the roof, e.g. 32.25514,-107.77021")
    ap.add_argument("--pitch", type=float, default=0, help="rise per 12 (0 = flat)")
    ap.add_argument("--flat", action="store_true", help="flat roof (pitch 0)")
    ap.add_argument("--overhang", type=float, default=0, help="eave overhang in ft beyond the footprint")
    ap.add_argument("--parapet", action="append", help="parapet height by side, e.g. E=3 or ALL=2")
    ap.add_argument("--out", default="roof_measure.png", help="marked-up aerial image path")
    args = ap.parse_args()
    if args.flat:
        args.pitch = 0
    if not (args.address or args.latlon):
        ap.error("give --address (with --city) or --latlon")
    feats = find_footprints(args)
    if not feats:
        sys.exit("No footprint found. Check the address spelling (e.g. '1324 SOUTH 9TH STREET') or use --latlon.")
    for i, f in enumerate(feats, 1):
        a = f["attributes"]
        m = measure(f, args)
        print(f"\n=== Building {i}: {a.get('PROP_ADDR')} {a.get('PROP_CITY') or ''} {a.get('PROP_ZIP') or ''}")
        print(f"Use: {a.get('OCC_CLS')} / {a.get('PRIM_OCC')}   FEMA footprint: {a.get('SQFEET'):,.0f} sf")
        print(f"Footprint area: {m['area_sf']:,.0f} sf   Perimeter: {m['perimeter_ft']:,.1f} ft")
        if args.overhang:
            print(f"With {args.overhang} ft overhang: plan {m['plan_sf']:,.0f} sf, eave length {m['eave_ft']:,.1f} ft")
        print(f"Pitch {args.pitch}/12 (factor {m['pitch_factor']:.3f}): roof surface {m['roof_sf']:,.0f} sf = {m['roof_sf']/100:.2f} SQ")
        print("Edges:")
        for e in m["edges"]:
            extra = f"   parapet {e['parapet_h']} ft = {e['len_ft']*e['parapet_h']:,.0f} sf" if "parapet_h" in e else ""
            print(f"  {e['n']:>2}. {e['len_ft']:7.1f} ft  faces {e['faces']}{extra}")
        if m["parapet_sf"]:
            tot = m["roof_sf"] + m["parapet_sf"]
            print(f"Parapet wall area: {m['parapet_sf']:,.0f} sf")
            print(f"Roof + parapets: {tot:,.0f} sf = {tot/100:.2f} SQ")
        out = args.out if len(feats) == 1 else args.out.replace(".png", f"_{i}.png")
        try:
            draw(f, args, out); print(f"Image: {out}")
        except Exception as ex:
            print(f"(image not drawn: {ex})")


if __name__ == "__main__":
    main()
