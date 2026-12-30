from decimal import Decimal as D, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether, PageBreak
r2=lambda v:D(v).quantize(D("0.01"),ROUND_HALF_UP)
m=lambda v:("-$" if v<0 else "$")+"{:,.2f}".format(abs(v))
OUT="/home/user/amr-legal/for_taylor/ihop/SUPPLEMENT_IHOP_3454_813_E_Pine_St_Deming_Travelers_FRC8402001H.pdf"
NAVY=colors.HexColor("#1F3A5F"); LIGHT=colors.HexColor("#E8EEF5")
ss=getSampleStyleSheet()
n=ParagraphStyle("n",parent=ss["Normal"],fontName="Helvetica",fontSize=9,leading=11.5)
nb=ParagraphStyle("nb",parent=n,fontName="Helvetica-Bold")
nr=ParagraphStyle("nr",parent=n,alignment=2); nbr=ParagraphStyle("nbr",parent=nb,alignment=2)
sm=ParagraphStyle("sm",parent=n,fontSize=8,leading=10,textColor=colors.HexColor("#444444"))
h=ParagraphStyle("h",parent=nb,fontSize=11,textColor=NAVY,spaceBefore=8,spaceAfter=4)
t=ParagraphStyle("t",parent=nb,fontSize=15,textColor=NAVY,alignment=1,spaceAfter=6)
W=7.5*inch
def footer(c,d):
    c.saveState();c.setFont("Helvetica",7.5);c.setFillColor(colors.grey)
    c.drawCentredString(4.25*inch,0.4*inch,"A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d"%d.page);c.restoreState()
s=[]
hdr=Table([[Paragraph("<b>A Mountain Roofing LLC</b><br/>NM Contractor License #419991<br/>7690 Eagle Vista St, Las Cruces, NM 88012<br/>(575) 640-0794",n),
 Paragraph("<b>SUPPLEMENT REQUEST</b><br/>SUPP-2026-IHOP-001<br/>Date: December 30, 2026",nr)]],colWidths=[W/2,W/2])
s+=[hdr,Spacer(1,6)]
info=[["Insured","Hoppers Management, Inc.","Carrier","Fidelity and Guaranty Insurance Company (Travelers)"],
 ["Property","IHOP 3454, 813 E Pine St, Deming, NM 88030","Claim #","FRC8402001H"],
 ["Policy #","BIP C8366562","Claim rep","Alex Soucy"],
 ["Date of loss","10/19/2026 - Hail","Carrier estimate","HOPPERS_MANAGEMENT_1, 11/17/2026, price list NMLC8X_NOV26"]]
it=Table([[Paragraph("<b>%s</b>"%r[0],n),Paragraph(r[1],n),Paragraph("<b>%s</b>"%r[2],n),Paragraph(r[3],n)] for r in info],colWidths=[0.95*inch,2.6*inch,1.15*inch,2.8*inch])
it.setStyle([("GRID",(0,0),(-1,-1),0.4,colors.grey),("BACKGROUND",(0,0),(0,-1),LIGHT),("BACKGROUND",(2,0),(2,-1),LIGHT),("VALIGN",(0,0),(-1,-1),"TOP")])
s+=[it,Spacer(1,6)]
s.append(Paragraph("Summary",h))
s.append(Paragraph("A Mountain Roofing LLC has reviewed the Travelers estimate dated 11/17/2026. The approved scope is accepted as written. This supplement requests the items needed to complete the roof replacement that are not in the estimate: the entry roof left out of the priced areas, membrane waste, the ISO insulation under the new membrane to energy code, the parapet cap, rooftop unit detach and reset, penetrations and drainage, protection of the building interior for an operating restaurant, a dumpster sized for the tear-off, and general contractor overhead and profit for a project that involves roofing, HVAC, awnings, electrical, drywall and painting. Unit prices are taken from the Travelers estimate itself wherever the item appears there; other items are priced from New Mexico carrier pricing (Xactimate NMLC8X October 2026 and January 2026 lists, and November 2026 carrier pricing), as noted on each line. New Mexico gross receipts tax is applied at the Deming rate of 8.25% used in the Travelers estimate, including on overhead and profit.",n))
TAX=D("0.0825")
L=[("R&amp;R Standing seam metal roofing - 24 ga - entry roof (Roof2 / Roof5)","Travelers' Hover measurements total 3,960.15 SF of roof (estimate page 6), and the sketch (page 12) shows the pitched entry roof sections Roof2 and Roof5 at the front of the building. Only the flat roof (3,452.90 SF) and lower roof (214.92 SF) are priced; the remaining 292.33 SF is left out. The entry roof is the blue standing seam metal roof over the front entrance (aerial imagery), separate from the flat membrane roof. 2.92 SQ + 10% waste = 3.21 SQ. Like kind and quality.",D("3.21"),"SQ",D("1200.00")),
 ("High-temperature synthetic underlayment - entry roof","Underlayment under the new standing seam metal on the entry roof, 2.92 SQ. May 2026 New Mexico Xactimate pricing (NMLC8X_MAY26).",D("2.92"),"SQ",D("127.22")),
 ("R&amp;R Single-ply membrane - Perimeter adhered system - 45 mil - waste","Travelers lines 2 and 9 use the measured membrane area only, with no waste. 10% waste on the 36.68 SQ of flat and lower roof membrane is needed for laps, cuts and fitting around 157 LF of curbs, 19 pipe jacks and 214 LF of parapet walls. Unit price from Travelers line 2.",D("3.67"),"SQ",D("350.89")),
 ("Insulation - ISO board, 2\" (polyisocyanurate), first layer","ISO insulation board over the entire roof under the new membrane, mechanically fastened to the deck, replacing in like kind: 3,452.90 SF flat roof + 214.92 SF lower roof = 36.68 SQ (Travelers measurements). No waste added. Carrier pricing for R&amp;R ISO board, 1\", is $254.86 per SQ.",D("36.68"),"SQ",D("285.00")),
 ("Insulation - ISO board, 2.5\" (polyisocyanurate), second layer","Commercial roof replacement: the 2021 New Mexico Commercial Energy Conservation Code requires R-25 continuous insulation above the deck in Deming (climate zone 3B), and the existing R-value may not be reduced. 2\" + 2.5\" ISO (about R-25.7). 36.68 SQ (Travelers measurements). Priced at the 2\" unit price.",D("36.68"),"SQ",D("285.00")),
 ("Tear off existing insulation board","Existing insulation under the membrane is removed to the deck for the new insulation. Travelers line 2 removes the membrane only. 36.68 SQ (Travelers measurements).",D("36.68"),"SQ",D("40.66")),
 ("R&amp;R Parapet cap / counterflashing metal","The parapet wall flashing in Travelers lines 6 and 7 (155.42 + 58.50 = 213.92 LF) cannot be installed without removing the metal cap on the parapet and replacing it over the new flashing. Jan 2026 New Mexico Xactimate pricing (NMLC8X_JAN26).",D("213.92"),"LF",D("11.49")),
 ("Rooftop unit - Detach &amp; reset (lift unit off curb)","Travelers line 3 flashes 157 LF of curbs but includes no detach and reset of the rooftop units sitting on them. Units must be lifted off their curbs to replace the membrane and curb flashing. Count from 157 LF of curb at about 30 LF per curb, less the kitchen exhaust fan; to be adjusted to the actual count. New Mexico Travelers pricing.",D("4"),"EA",D("593.77")),
 ("Pitch pan / pocket - PVC/TPO/Rubber","Gas line and electrical conduit penetrations and supports through the new membrane.",D("4"),"EA",D("136.58")),
 ("R&amp;R Scupper - metal","Rear roof drainage: Travelers line 20 replaces the rear downspout extender, so the scupper feeding it must be replaced and flashed into the new membrane. Nov 2026 New Mexico carrier pricing.",D("1"),"EA",D("252.50")),
 ("R&amp;R Flash parapet wall only - PVC/TPO - up to 3' - lower roof","Travelers line 9 prices membrane only on the 214.92 SF lower roof. Its 17.33 LF side against the main building (Travelers sketch, page 12) needs wall flashing. Unit price from Travelers line 6.",D("17.33"),"LF",D("15.46")),
 ("R&amp;R Drip edge - PVC/TPO clad metal - lower roof","Open edges of the lower roof: 59.46 LF perimeter (17.33 LF by 214.92 SF per Travelers) less the 17.33 LF wall side. Oct 2026 New Mexico Xactimate pricing (NMLC8X_OCT26).",D("42.13"),"LF",D("7.56")),
 ("Remove Exhaust fan - kitchen exhaust fan","The kitchen exhaust fan must come off its curb to replace the membrane and curb flashing beneath it. Oct 2026 New Mexico Xactimate pricing (NMLC8X_OCT26).",D("1"),"EA",D("21.07")),
 ("Install Exhaust fan - kitchen exhaust fan","Reset on the new curb flashing. Oct 2026 New Mexico Xactimate pricing (NMLC8X_OCT26).",D("1"),"EA",D("463.39")),
 ("Crane rental with operator","Lift membrane rolls and about 115 sheets of insulation board per layer to the roof of the commercial building, and lower tear-off debris.",D("1"),"EA",D("1250.00")),
 ("Protect contents - Cover with plastic - balance of building interior","Travelers line 18 covers only 300 SF of restaurant tables and chairs. The full membrane, insulation and fasteners are removed over the whole building while the restaurant stays open, so the kitchen, equipment and the rest of the dining room under the 3,452.90 SF roof must be covered against falling debris and dust. Unit price from Travelers line 18.",D("3152.90"),"SF",D("0.22")),
 ("Floor protection - Cover and protect","Floors throughout the building covered under the work area during tear-off and installation. Nov 2026 New Mexico carrier pricing.",D("3452.90"),"SF",D("0.27")),
 ("Final cleaning - construction","Construction cleaning of the restaurant interior after the work so the business can operate: 3,452.90 SF building footprint per Travelers. Jan 2026 New Mexico Xactimate pricing (NMLC8X_JAN26).",D("3452.90"),"SF",D("0.28")),
 ("Dumpster, 20 Yard","Tear-off debris from 39.60 SQ of membrane, flashings, curb and parapet materials. Nov 2026 New Mexico carrier pricing.",D("1"),"EA",D("638.51")),
 ("Credit - Single axle dump truck - per load (Travelers line 1)","Replaced by the dumpster above.",D("-1"),"EA",D("250.69"))]
H=["#","DESCRIPTION","QTY","UNIT PRICE","TAX","RCV"]
rows=[[Paragraph("<b>%s</b>"%x,nbr if i>1 else nb) for i,x in enumerate(H)]]
sub=D(0);tx=D(0)
for k,(d,note,q,u,p) in enumerate(L,1):
    a=r2(p*q); tt=r2(a*TAX); sub+=a; tx+=tt
    rows.append([Paragraph("%d."%k,n),Paragraph("<b>%s</b><br/><font size=8 color='#444444'>%s</font>"%(d,note),n),Paragraph("{:,.2f} {}".format(q,u),nr),Paragraph("{:,.2f}".format(p),nr),Paragraph(m(tt),nr),Paragraph(m(a+tt),nr)])
tb=Table(rows,colWidths=[0.4*inch,3.9*inch,0.85*inch,0.75*inch,0.7*inch,0.9*inch],repeatRows=1)
tb.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("LINEBELOW",(0,1),(-1,-1),0.25,colors.HexColor("#DDDDDD")),("VALIGN",(0,0),(-1,-1),"TOP")])
s+=[Paragraph("Supplement Line Items",h),tb,Spacer(1,6)]
trav_li=D("69143.83"); trav_rcv=D("74848.19")
base=trav_li+sub; oh=r2(base*D("0.10")); pr=r2(base*D("0.10"))
optx=r2((oh+pr)*TAX)
supp=sub+tx+oh+pr+optx
ophd=[Paragraph("General Contractor Overhead and Profit",h),Paragraph("The project requires a general contractor to schedule and coordinate roofing, HVAC repair, awning replacement, light fixture replacement, drywall and painting at an operating commercial restaurant, including protecting the building interior and keeping the business open during the work. Overhead and profit of 10% and 10% is requested on the Travelers line item total ($69,143.83) and the supplement line items.",n)]
st=[("Supplement line items",sub),("Sales tax on supplement items (8.25%)",tx),("Overhead (10%%) on %s"%m(base),oh),("Profit (10%%) on %s"%m(base),pr),("NM gross receipts tax on overhead and profit (8.25%)",optx),("Total supplement requested",supp)]
s.append(Spacer(1,4))
tt=Table([[Paragraph(("<b>%s</b>" if i==len(st)-1 else "%s")%a,nbr),Paragraph(("<b>%s</b>" if i==len(st)-1 else "%s")%m(b),nbr)] for i,(a,b) in enumerate(st)],colWidths=[W-1.3*inch,1.3*inch])
tt.setStyle([("LINEABOVE",(0,0),(-1,0),0.8,NAVY),("LINEABOVE",(0,-1),(-1,-1),1.2,NAVY),("BACKGROUND",(0,-1),(-1,-1),LIGHT)])
s.append(KeepTogether(ophd+[Spacer(1,4),tt]))
rec=[("Travelers RCV (11/17/2026)",trav_rcv),("Supplement requested",supp),("Revised RCV",trav_rcv+supp),("Less deductible",D("-5000")),("Revised net claim if depreciation is recovered",trav_rcv+supp-D("5000"))]
rt=Table([[Paragraph(("<b>%s</b>" if i in (2,4) else "%s")%a,nbr),Paragraph(("<b>%s</b>" if i in (2,4) else "%s")%m(b),nbr)] for i,(a,b) in enumerate(rec)],colWidths=[W-1.3*inch,1.3*inch])
rt.setStyle([("LINEABOVE",(0,0),(-1,0),0.8,NAVY),("BACKGROUND",(0,2),(-1,2),LIGHT),("BACKGROUND",(0,4),(-1,4),LIGHT)])
s.append(KeepTogether([Paragraph("Claim Recap",h),rt]))
notes=[
"<b>Kitchen exhaust grease protection.</b> The membrane around the kitchen exhaust fan needs grease protection so kitchen grease does not damage the new membrane. It will be added once the fan is measured.",
"<b>Roof safety.</b> Low-slope roof work on a commercial building requires a perimeter warning line or guardrail system for fall protection. It is not in the estimate and will be added.",
"<b>Membrane thickness and attachment.</b> The estimate prices a 45 mil perimeter adhered system. If the existing membrane is 60 mil, or fully adhered or mechanically attached, lines 2 and 9 should be priced to match the existing system in like kind and quality. October 2026 New Mexico Xactimate pricing for R&amp;R single-ply membrane, mechanically attached, 60 mil is $456.86 per SQ, against $350.89 in the estimate.",
]
s.append(Paragraph("Items To Be Confirmed On Site",h))
for x in notes: s.append(Paragraph("&bull; "+x,n)); s.append(Spacer(1,3))
s.append(Spacer(1,10))
s.append(Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner",n))
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.5*inch,bottomMargin=0.65*inch).build(s,onFirstPage=footer,onLaterPages=footer)
print(sub,tx,oh,pr,supp,trav_rcv+supp)
