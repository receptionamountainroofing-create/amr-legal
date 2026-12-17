# amr-legal
A Mountain Roofing LLC - Legal Pages

## Roof Measurement Tool

`tools/roof_measure.py` measures a building from the FEMA / Oak Ridge National Lab
"USA Structures" footprint database and draws the outline on current aerial
imagery so it can be checked by eye.

```
python3 tools/roof_measure.py --latlon 32.25514,-107.77021 --pitch 3.5 --overhang 3
python3 tools/roof_measure.py --latlon 33.0736,-106.0133 --flat --parapet E=3 --parapet ALL=1.5
python3 tools/roof_measure.py --address "1324 SOUTH 9TH STREET" --city DEMING
```

Output: footprint area, every edge length and the side it faces, perimeter
(eave / gutter / stucco cap length), roof surface at the given pitch, parapet
wall area by side, and a numbered PNG of the outline on the aerial image.

Always check the image: FEMA footprints were traced from 2016-2019 imagery and
can miss additions, garages or patio covers. Use `--latlon` (drop a pin in
Google Maps and copy the coordinates) when the address search finds nothing.
Requires Pillow and network access to services2.arcgis.com and
server.arcgisonline.com.
