import re, sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
exec(open('/tmp/claude-0/s/596537458016/scratchpad/ikard/paper.py').read())

# Email-only purchases (not in the paper stack)
E = [
("E-01","2026-10-29","ABC Interiors / L&W Supply (PO majestic ridge)",108.15,[("Unicoat pre-mix stucco base 80 lb (10) + card fee",108.15,"")],"Email ticket 1019777083"),
("E-02","2026-10-31","Lowe's Las Cruces (PO megestic ridge)",778.00,[("Sunset 36x81 almond security screen doors (2)",778.00,"")],"Email receipt, invoice 70198"),
("E-03","2026-11-19","Lowe's N. El Paso (PO magestic ridge)",421.09,[("Sunset 32x81 white security screen door (1)",389.00,"")],"Email receipt, invoice 90841"),
("E-05","2026-09-24","Foxworth-Galbraith (quote 21746, ref Majestic Ridge A)",1324.72,[("Unit A interior doors: 1 fiberglass 6-panel exterior, 8 Colonist interior, 2 bifolds",1324.72,"")],"Paid on Amex 10/16/2026, $1,324.72"),
("E-06","2026-09-22","McCoy's Las Cruces (invoice 24323065)",21.85,[("Roof fabric and granules - porch roof",21.85,"")],"Porch roof"),
("E-07","2026-11-01","Home Depot",13.00,[("Light bulbs (4)",13.00,"")],"Per Taylor, no receipt"),
("E-08","2026-09-27","Home Depot (order WN71730722)",214.43,[("Porch roof - Henry 289 roof sealant (4), ElastoTape, hose",214.43,"")],"Email receipt"),
("E-09","2026-11-19","Foxworth-Galbraith Las Cruces",1873.68,[("Exterior entry doors - remaining 5 of 8 (front and back)",1873.68,"")],"Amex charge 11/19/2026. Foxworth Las Cruces is the door supplier for this job. No invoice in email - ask Foxworth for a copy"),
("E-10","2026-09-28","Foxworth-Galbraith Las Cruces",181.75,[("Door material",181.75,"")],"Amex charge 9/28/2026, right after the Unit A and B door quotes. No invoice in email"),
("E-11","2026-10-14","Foxworth-Galbraith Las Cruces",189.18,[("Door material",189.18,"")],"Amex charge 10/14/2026. No invoice in email"),
("E-04","2026-12-04","Foxworth-Galbraith (SO 20261950)",1324.71,[("Unit B interior doors: 1 fiberglass 6-panel exterior, 8 Colonist interior, 2 bifolds",1324.71,"")],"Matches quote 21751 (Majestic Ridge B). Paid on Amex 12/04/2026: $1,152.43 + $172.28"),
]
# Email purchases that are probably NOT this job (questions)
EQ = [
 ("Home Depot Las Cruces, 12/2 (Amex, no receipt)","December charge during the job - no item detail",1205.35),
 ("Lowe's Las Cruces, 12/5 (Amex, no receipt)","December charge during the job - no item detail",771.65),
 ("Home Depot, 12/6 (Amex, no receipt)","December charge during the job - no item detail",183.76),
 ("Lowe's Las Cruces, 12/8 (Amex, no receipt)","December charge during the job - no item detail",130.66),
]

def cat(d):
    s=d.lower()
    if 'security' in s or 'sunburst' in s: return 'Security screen doors / exterior door'
    if 'foxworth' in s or 'interior doors' in s or 'knob' in s or 'brick mould' in s or 'casing' in s or 'door stop' in s or 'hardboard' in s or 'poplar' in s or '1x2' in s or '1x6' in s or 'shims' in s or 'one-way' in s or 'dowel' in s or 'wood glue' in s or 'staples' in s: return 'Doors, trim and hardware'
    if 'tile' in s or 'mortar' in s or 'grout' in s or 'prim grip' in s or 'acrylpro' in s or 'underlayment' in s or 'rubi' in s or 'qep' in s or 'kraflex' in s: return 'Tile and flooring'
    if any(k in s for k in ['pex','sharkbite','push','moen','faucet','supply line','nipple','ptfe','crimp','trap','drain','gasket','washing machine','pvc cement','copper','flex coupling','extension tube','dwv']): return 'Plumbing'
    if any(k in s for k in ['fan','light','outlet','gfci','plate','switch','smoke','voltage','wire','nutone','vanity','return air','hex bolt']): return 'Electrical, lighting and fans'
    if any(k in s for k in ['paint','primer','popcorn','knockdown','texture','orange peel','block-it','stain','ready seal','joint tape','drywall','sponge','pole','spray']): return 'Paint, texture and drywall'
    if any(k in s for k in ['stucco','quikrete','concrete','mortar mix','block']): return 'Concrete and stucco'
    if 'bulb' in s: return 'Electrical, lighting and fans'
    if 'roof' in s or 'granule' in s: return 'Porch roof'
    if 'dump' in s: return 'Dump fees'
    return 'Tools, fasteners and supplies'

rows=[]; excl=[]; ques=[]
for (rid,dt,ven,tot,items,note) in P+E:
    s=sum(a for _,a,_ in items)
    k=tot/s if s else 1
    for d,a,f in items:
        amt=round(a*k,2)
        if f=='X': excl.append((dt,ven,d,amt,'Personal / food'))
        elif f=='OTHER': excl.append((dt,ven,d,amt,'Other job (Redmond Rd)'))
        elif f=='Q': ques.append((dt,ven,d,amt))
        else: rows.append((dt,ven,d,amt,cat(d+' '+ven if 'Foxworth' in ven else d),rid))

rows.sort(); tot_in=round(sum(r[3] for r in rows),2)
cats={}
for r in rows: cats[r[4]]=cats.get(r[4],0)+r[3]

W=[("Porch roof - Uniflex Silicone 44, 5 gal pails","4 @ $399.00",1596.00),
("Porch roof - bleed blocker primer","2 @ $190.00",380.00),
("Porch roof - pressure wash, prep, leveler and Silicone Roofing System labor","3 men x 3 days @ $180",1620.00),
("Add 4 exterior water spigots - material and labor","Flat",425.00),
("Final clean-out of units","4 men x 2 days @ $180",1440.00)]
tot_w=sum(x[2] for x in W)
ss=getSampleStyleSheet()
H=ParagraphStyle('h',parent=ss['Heading1'],fontSize=16,spaceAfter=4)
H2=ParagraphStyle('h2',parent=ss['Heading2'],fontSize=12,spaceBefore=10,spaceAfter=4)
N=ParagraphStyle('n',parent=ss['Normal'],fontSize=9,leading=11)
S=ParagraphStyle('s',parent=N,fontSize=7.5,leading=9)
def p(t,st=N): return Paragraph(t.replace('&','&amp;'),st)
def m(x): return f"${x:,.2f}"
def tbl(data,widths,hdr=True,bold_last=False):
    t=Table(data,colWidths=widths,repeatRows=1 if hdr else 0)
    st=[('GRID',(0,0),(-1,-1),0.3,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),8)]
    if hdr: st+= [('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1f3a5f')),('TEXTCOLOR',(0,0),(-1,0),colors.white)]
    if bold_last: st+=[('BACKGROUND',(0,-1),(-1,-1),colors.HexColor('#e8eef5'))]
    t.setStyle(TableStyle(st)); return t

out='/home/user/amr-legal/for_taylor/ikard/Ikard_2927_Majestic_Ridge_Remodel_Materials.pdf'
doc=SimpleDocTemplate(out,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.5*inch,bottomMargin=0.5*inch)
f=[]
f.append(p('Materials and Labor - 2927 Majestic Ridge, Las Cruces NM',H))
f.append(p('Owner: Paul Ikard / Desert Oasis Leasing. Contractor: A Mountain Roofing LLC. Purchases Sep 19 - Dec 4, 2026, plus additional work and labor. Built from 52 paper receipt photos plus Home Depot, Lowe\'s, Foxworth and L&W emails. Amounts include sales tax where the store charged it.'))
f.append(Spacer(1,6))
f.append(p('Scope of work - fourplex, 4 units',H2))
d=[['Work','Units']]
for a,b in [
 ('Full interior remodel (see foreman labor)','2 units'),
 ('New toilets','2 remodeled units'),
 ('Bathroom countertops','2 remodeled units'),
 ('Shower valves, trim and shower parts','2 remodeled units'),
 ('Tile and porcelain tile','2 remodeled units'),
 ('Sinks, faucets, disposals, piping and fittings','2 remodeled units'),
 ('Cabinets, shelving, blinds, switches, ceiling fans','2 remodeled units'),
 ('New exterior entry doors, front and back','All 4 units'),
 ('New metal security screen doors, front and back','All 4 units'),
 ('New light fixtures','All 4 units'),
 ('GFI outlets - 4 front, 4 back, with covers','All 4 units'),
 ('Doorbell repair (labor)','2 remodeled units'),
 ('Rock wall and stucco wall work','Building'),
 ('Building exterior work, roof stucco paint','Building'),
 ('Concrete mini walls and outer walls, wood beams, yard','Building'),
 ('Porch, spigots, clean-out, silicone and primer (Taylor-priced work)','Building'),
]: d.append([p(a,S),p(b,S)])
f.append(tbl(d,[5.0*inch,1.6*inch]))
f.append(Spacer(1,6))
f.append(p('Summary by category',H2))
d=[['Category','Amount']]+[[c,m(v)] for c,v in sorted(cats.items(),key=lambda x:-x[1])]+[['TOTAL REMODEL MATERIALS',m(tot_in)]]
f.append(tbl(d,[4.8*inch,1.4*inch],bold_last=True))
FL=[("Interior paint and texture (2,514 sq ft x $3.50)",8799),("Interior doors",880),("Exterior doors",800),("Trim / molding",300),("Checos",300),("Toilet and sink install",400),("Water plumbing",1800),("Tile",900),("Cabinet refacing",900),("Ceiling fans",600),("Bathroom exhaust fans",150),("Light fixtures replaced",200),("Interior outlets replaced",400),("Switches replaced",450),("GFCI / breaker outlets",200),("Paint and sand front posts",700),("Steps",800),("Carpet demo",500)]
per_apt=sum(x[1] for x in FL)
fl_total=per_apt*2+2250+3727
mat_extra=1596.00+380.00
crew=2220.00+2200.00+2025.00
lab=1620.00+1440.00+crew
f.append(p('Materials and labor - no markup',H2))
d=[['','Amount'],
 [p('<b>MATERIALS</b>',S),''],
 [p('Remodel materials from receipts (breakdown above and on following pages)',S),m(tot_in)],
 [p('Porch roof: Uniflex Silicone 44, 5 gal pails - 4 @ $399.00',S),m(1596.00)],
 [p('Porch roof: bleed blocker primer - 2 @ $190.00',S),m(380.00)],
 [p('<b>Total materials</b>',S),m(tot_in+mat_extra)],
 [p('<b>LABOR</b>',S),''],
 [p('Apartment B - foreman labor (detail on next page)',S),m(per_apt)],
 [p('Apartment C - foreman labor (detail on next page)',S),m(per_apt)],
 [p('Stucco wall at front - 70 yd x $32',S),m(2250)],
 [p('Stone wall pointing - 1,491 x $2.50',S),m(3727)],
 [p('Porch roof: pressure wash, prep, leveler and Silicone Roofing System - 3 men x 3 days @ $180',S),m(1620.00)],
 [p('Final clean-out of units - 4 men x 2 days @ $180',S),m(1440.00)],
 [p('Crew pay - Patas, Gordo, Juanito (foreman notes)',S),m(2220.00)],
 [p('Crew pay - 800 + 700 + 700 (foreman notes)',S),m(2200.00)],
 [p('Crew pay - additional (foreman notes total)',S),m(2025.00)],
 [p('<b>Total labor</b>',S),m(lab+fl_total)],
 [p('<b>MATERIAL AND LABOR</b>',S),''],
 [p('Add 4 exterior water spigots - material and labor, flat',S),m(425.00)],
 [p('<b>JOB TOTAL - REMODEL</b>',S),m(tot_in+mat_extra+lab+425.00+fl_total)],
 [p('<b>UNPAID - PRIOR INVOICE</b>',S),''],
 [p('INV-2026-IKARD-001, 9/14/2026 - stucco cap, stucco patches, viga stucco, fascia, decking, additional work, roof maintenance (not paid)',S),m(14297.25)],
 [p('<b>TOTAL OWED BY PAUL</b>',S),m(tot_in+mat_extra+lab+425.00+fl_total+14297.25)]]
t=tbl(d,[5.4*inch,1.2*inch],bold_last=True)
f.append(t)
f.append(PageBreak())
f.append(p('Foreman labor (from foreman notes, no markup)',H2))
d=[['Labor per apartment','Amount']]+[[p(a,S),m(b)] for a,b in FL]+[['Per apartment',m(per_apt)]]
f.append(tbl(d,[5.0*inch,1.4*inch],bold_last=True))
f.append(Spacer(1,6))
d=[['','Amount'],['Apartment B',m(per_apt)],['Apartment C',m(per_apt)],[p('Stucco wall at front (70 yd x $32)',S),m(2250)],[p('Stone wall pointing (1,491 x $2.50)',S),m(3727)],['TOTAL FOREMAN LABOR',m(fl_total)]]
f.append(tbl(d,[5.0*inch,1.4*inch],bold_last=True))
f.append(p('Security screen doors - 8 total',H2))
d=[['Date','Store','Doors','Paid with','Total paid'],
 ['10/31',p('Lowe\'s Las Cruces #1158, inv 70198 (PO megestic ridge)',S),p('2 - 36x81 almond',S),p('Pit (Mastercard), Taylor paid him back',S),'$778.00'],
 ['10/31',p('Lowe\'s El Paso Redd Rd #1152, inv 52792 (code 2927 majestic)',S),p('3 - 32in almond, 2 - 36in almond',S),p('Amex',S),'$2,105.46'],
 ['11/19',p('Lowe\'s N. El Paso #1137, inv 90841 (PO magestic ridge)',S),p('1 - 32x81 white',S),p('Amex',S),'$421.09'],
 ['','','8 security doors','','$3,304.55']]
f.append(tbl(d,[0.5*inch,2.4*inch,1.6*inch,1.0*inch,0.9*inch],bold_last=True))
f.append(p('All 8 security doors are $389 each. The 6 bought in El Paso carried Texas tax ($192.55 total); the 2 bought in Las Cruces had no tax. 4 front + 4 back = 8, matches what was ordered. The Las Cruces pair is not a duplicate - it was a separate pickup Pit paid for; Taylor paid him back.',S))
f.append(p('Exterior entry doors found',H2))
d=[['Date','Source','Door','Paid with','Amount'],
 ['10/16',p('Foxworth LC, quote 21746 (Unit A)',S),p('1 fiberglass 6-panel exterior (in the $1,324.72 order)',S),p('Amex',S),'$314.55'],
 ['12/04',p('Foxworth LC, SO 20261950 (Unit B)',S),p('1 fiberglass 6-panel exterior (in the $1,324.71 order)',S),p('Amex',S),'$314.55'],
 ['10/31',p('Lowe\'s El Paso Rojas #1146, inv 54749',S),p('ReliaBilt 32in Sunburst RH',S),p('Pit (Mastercard), Taylor paid him back',S),'$355.06'],
 ['11/19',p('Foxworth LC (Amex charge, no invoice in email)',S),p('Remaining 5 exterior doors',S),p('Amex',S),'$1,873.68'],
 ['','','8 exterior doors','','$2,857.84']]
f.append(tbl(d,[0.5*inch,2.0*inch,2.2*inch,0.9*inch,0.8*inch],bold_last=True))
f.append(p('8 exterior doors were ordered from Foxworth on 10/11 (4 front, 4 back). Foxworth Las Cruces is the store used for this job\'s doors; the 11/19 charge of $1,873.68 is counted as the remaining 5 doors. Ask Foxworth to email that invoice so it can be attached.',S))
f.append(p('Also 10/31 Lowe\'s El Paso Rojas: 32in Sunburst RH exterior door $355.06. Plus 10 packs of 4in one-way security screws $160.70 (HD 11/2).',S))

f.append(PageBreak())
f.append(p('What is missing - foreman receipts vs receipts on file',H2))
d=[['','Amount'],
 [p('Foreman receipts he paid (his notes: 9 entries, written total)',S),m(13984)],
 [p('Receipts Taylor paid (foreman notes)',S),m(2588)],
 [p('<b>Foreman receipt total</b>',S),m(16572)],
 [p("Receipts on file - paper receipts, remodel items, not counting Taylor's Lowe's El Paso doors",S),m(8597.29-2105.46-355.06)],
 [p('<b>Not on file - foreman receipts never received</b>',S),m(16572-(8597.29-2105.46-355.06))]]
f.append(tbl(d,[5.0*inch,1.4*inch],bold_last=True))
f.append(Spacer(1,6))
f.append(p('Items the foreman billed labor for that have little or no receipt on file: toilets (his notes: first toilets $650), sinks, vanities (one $99.94 on file), cabinet refacing material, faucets (one on file), stone wall mortar ($155 on file), stucco wall material ($108 on file). The foreman notes say the Foxworth interior doors, the Lowe\'s Rojas door and the neighbors\' doors are not in his receipt total.',S))
f.append(Spacer(1,6))
d=[['If the foreman receipt total is used','Amount'],
 [p('Foreman receipt total',S),m(16572)],
 [p('Foxworth interior doors, units A and B (Taylor)',S),m(2649.43)],
 [p("Lowe's security screen doors - 8 (Taylor)",S),m(3304.55)],
 [p("Lowe's El Paso (Rojas) Sunburst 32 in door (Taylor)",S),m(355.06)],
 [p('Foxworth Las Cruces - 5 exterior doors and door material (Taylor, Amex)',S),m(2244.61)],
 [p('Porch roof - silicone, primer, sealant, fabric',S),m(1976+236.28)],
 [p('<b>Materials</b>',S),m(16572+2649.43+3304.55+355.06+2244.61+1976+236.28)],
 [p('Labor (unchanged)',S),m(lab+fl_total)],
 [p('Water spigots',S),m(425)],
 [p('<b>Job total - remodel</b>',S),m(16572+2649.43+3304.55+355.06+2244.61+1976+236.28+lab+fl_total+425)],
 [p('Unpaid 9/14 stucco invoice',S),m(14297.25)],
 [p('<b>Total owed by Paul</b>',S),m(16572+2649.43+3304.55+355.06+2244.61+1976+236.28+lab+fl_total+425+14297.25)]]
f.append(tbl(d,[5.0*inch,1.4*inch],bold_last=True))
f.append(PageBreak())
f.append(p('Still no receipt - items Taylor bought or installed',H2))
d=[['Item','What is on file','Where it probably is']]
for a,b,c in [
 ('GFIs - 8 (4 front, 4 back) with covers','2 on paper receipts','Bought by the foreman, Taylor paid him back - in the foreman receipts not turned in'),
 ('Garbage disposals','None','Foreman receipts not turned in'),
 ('Blinds','None','Foreman receipts not turned in'),
 ('Light switches (most)','A few on paper receipts','Foreman receipts not turned in'),
 ('New toilets - 2 remodeled units','None (foreman notes: first toilets $650)','Foreman receipts not turned in'),
 ('Bathroom countertops - 2 remodeled units','None','Foreman receipts not turned in'),
 ('Shower parts - 2 remodeled units','2 Moen tub/shower valve trims $278 (Lowe\'s 9/19), PEX fittings','Rest in foreman receipts not turned in'),
 ('Sinks','None','Foreman receipts not turned in'),
 ('Porcelain tile','Only Farmhouse Chestnut tile on file','Foreman receipts not turned in'),
 ('Shelving renewal and cabinet restore material','None','Foreman receipts not turned in'),
 ('Interior paint, exterior stucco paint','Dunn-Edwards $429.78 only','Sherwin-Williams Amex - none of those receipts say Majestic'),
 ('Concrete and stucco for mini walls and outer walls','ABC $108.15 stucco base, $155 stone mortar','ABC Interiors and McCoy\'s Amex - emailed ABC tickets are for other jobs'),
 ('Wood beam refinishing material','None','Sherwin-Williams or foreman receipts'),
]: d.append([p(a,S),p(b,S),p(c,S)])
f.append(tbl(d,[2.0*inch,2.0*inch,2.6*inch]))
f.append(Spacer(1,6))
f.append(p('Checked and ruled out for this job: Home Depot H3505-380134 (roof cement, 11/30), H3516-182218 (Alamogordo roof), H3505-372909 (Arnold Palmer tarps), H3505-378882 (impact driver, T or C), H3505-380739 (bonding adhesive), HD online orders (garage LED lights, pegboard, 12/5 tools order), Lowes.com 11/2 roofing nailer, Lowe\'s 11/10 contractor bags (Winchester Rd), Lowe\'s 12/7 lumber. ABC emailed tickets 10/2, 10/29, 11/9, 11/20, 11/25 are for Santa Sabina, Prado del Sol, Webb Rd and unmarked orders. The 9/22 Walmart.com charge of $2,752.52 was Taylor\'s garage cabinets.',S))
f.append(PageBreak()); f.append(p('Every remodel line item',H2))
d=[['Date','Store','Item','Category','Amount']]
for dt,ven,it,amt,c,rid in rows:
    d.append([dt[5:].replace('-','/'),p(ven,S),p(it,S),p(c,S),m(amt)])
d.append(['','','','TOTAL',m(tot_in)])
f.append(tbl(d,[0.5*inch,1.7*inch,2.9*inch,1.5*inch,0.8*inch],bold_last=True))
f.append(p('Excluded - not part of the remodel',H2))
d=[['Date','Store','Item','Reason','Amount']]+[[dt[5:].replace('-','/'),p(v,S),p(i,S),r,m(a)] for dt,v,i,a,r in sorted(excl)]
d.append(['','','','TOTAL EXCLUDED',m(sum(x[3] for x in excl))])
f.append(tbl(d,[0.5*inch,1.8*inch,2.6*inch,1.6*inch,0.9*inch],bold_last=True))
f.append(p('Also left out: Home Depot and Lowe\'s email orders marked for other jobs (Arnold Palmer Ct, Alamogordo, T or C, Winchester Rd, Deming, Datura), garage pegboard and shop lights, and an HVAC service call for another customer.',S))
if ques or EQ: f.append(p('Not counted yet - charges during the job with no receipt',H2))
d=[['Date','Store','Item','Amount']]+[[dt[5:].replace('-','/'),p(v,S),p(i,S),m(a)] for dt,v,i,a in sorted(ques)]
d+= [['',p(a,S),p(b,S),m(c)] for a,b,c in EQ]
d.append(['','','TOTAL IF ALL ADDED',m(sum(x[3] for x in ques)+sum(x[2] for x in EQ))])
if ques or EQ: f.append(tbl(d,[0.5*inch,2.2*inch,3.4*inch,1.0*inch],bold_last=True))
f.append(Spacer(1,6))
f.append(p('Notes: (1) Unit A interior doors from Foxworth counted at quote 21746 price per Taylor. (2) 6 ceiling fans and 4 exterior lights confirmed. (3) Light bulbs $13 per Taylor, no receipt. (4) One paper Home Depot receipt (9/23 10:50 AM) has the total covered; the subtotal is used.',S))
doc.build(f)
print(out, tot_in, len(rows), round(sum(x[3] for x in excl),2), round(sum(x[3] for x in ques),2))
