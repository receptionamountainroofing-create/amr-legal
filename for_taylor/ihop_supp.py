from decimal import Decimal as D, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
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
s.append(Paragraph("A Mountain Roofing LLC has reviewed the Travelers estimate dated 11/17/2026. The approved scope is accepted as written. This supplement requests the items needed to complete the roof replacement that are not in the estimate: membrane waste, the gypsum cover board under the new membrane, a dumpster sized for the tear-off, and general contractor overhead and profit for a project that involves roofing, HVAC, awnings, electrical, drywall and painting. Unit prices are taken from the Travelers estimate itself wherever the item appears there; the dumpster is priced from November 2026 New Mexico carrier pricing.",n))
TAX=D("0.0825")
L=[("R&amp;R Single-ply membrane - Perimeter adhered system - 45 mil - waste","Travelers lines 2 and 9 use the measured area only (34.53 SQ + 2.15 SQ) with no waste. 10% waste is needed for laps, cuts and fitting around 157 LF of curbs, 19 pipe jacks and 214 LF of parapet walls. Unit price from Travelers line 2.",D("3.67"),"SQ",D("350.89")),
 ("1/2\" gypsum roof cover board (DensDeck Prime)","Cover board installed over the full roof under the new membrane: 3,452.90 SF flat roof + 214.92 SF lower roof.",D("3668"),"SF",D("1.73")),
 ("Dumpster, 20 Yard","Tear-off debris from 36.68 SQ of membrane, flashings, curb and parapet materials. Nov 2026 New Mexico carrier pricing.",D("1"),"EA",D("638.51")),
 ("Credit - Single axle dump truck - per load (Travelers line 1)","Replaced by the dumpster above.",D("-1"),"EA",D("250.69"))]
H=["#","DESCRIPTION","QTY","UNIT PRICE","TAX","RCV"]
rows=[[Paragraph("<b>%s</b>"%x,nbr if i>1 else nb) for i,x in enumerate(H)]]
sub=D(0);tx=D(0)
for k,(d,note,q,u,p) in enumerate(L,1):
    a=r2(p*q); tt=r2(a*TAX); sub+=a; tx+=tt
    rows.append([Paragraph("%d."%k,n),Paragraph("<b>%s</b><br/><font size=8 color='#444444'>%s</font>"%(d,note),n),Paragraph("{:,.2f} {}".format(q,u),nr),Paragraph("{:,.2f}".format(p),nr),Paragraph(m(tt),nr),Paragraph(m(a+tt),nr)])
tb=Table(rows,colWidths=[0.3*inch,4.0*inch,0.85*inch,0.75*inch,0.7*inch,0.9*inch],repeatRows=1)
tb.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("LINEBELOW",(0,1),(-1,-1),0.25,colors.HexColor("#DDDDDD")),("VALIGN",(0,0),(-1,-1),"TOP")])
s+=[Paragraph("Supplement Line Items",h),tb,Spacer(1,6)]
trav_li=D("69143.83"); trav_rcv=D("74848.19")
base=trav_li+sub; oh=r2(base*D("0.10")); pr=r2(base*D("0.10"))
supp=sub+tx+oh+pr
s.append(Paragraph("General Contractor Overhead and Profit",h))
s.append(Paragraph("The project requires a general contractor to schedule and coordinate roofing, HVAC repair, awning replacement, light fixture replacement, drywall and painting at an operating restaurant, including protecting the dining room during the work. Overhead and profit of 10% and 10% is requested on the Travelers line item total ($69,143.83) and the supplement line items.",n))
st=[("Supplement line items",sub),("Sales tax on supplement items (8.25%)",tx),("Overhead (10%%) on %s"%m(base),oh),("Profit (10%%) on %s"%m(base),pr),("Total supplement requested",supp)]
s.append(Spacer(1,4))
tt=Table([[Paragraph(("<b>%s</b>" if i==len(st)-1 else "%s")%a,nbr),Paragraph(("<b>%s</b>" if i==len(st)-1 else "%s")%m(b),nbr)] for i,(a,b) in enumerate(st)],colWidths=[W-1.3*inch,1.3*inch])
tt.setStyle([("LINEABOVE",(0,0),(-1,0),0.8,NAVY),("LINEABOVE",(0,-1),(-1,-1),1.2,NAVY),("BACKGROUND",(0,-1),(-1,-1),LIGHT)])
s.append(KeepTogether([tt]))
rec=[("Travelers RCV (11/17/2026)",trav_rcv),("Supplement requested",supp),("Revised RCV",trav_rcv+supp),("Less deductible",D("-5000")),("Revised net claim if depreciation is recovered",trav_rcv+supp-D("5000"))]
rt=Table([[Paragraph(("<b>%s</b>" if i in (2,4) else "%s")%a,nbr),Paragraph(("<b>%s</b>" if i in (2,4) else "%s")%m(b),nbr)] for i,(a,b) in enumerate(rec)],colWidths=[W-1.3*inch,1.3*inch])
rt.setStyle([("LINEABOVE",(0,0),(-1,0),0.8,NAVY),("BACKGROUND",(0,2),(-1,2),LIGHT),("BACKGROUND",(0,4),(-1,4),LIGHT)])
s.append(KeepTogether([Paragraph("Claim Recap",h),rt]))
notes=["<b>Membrane thickness.</b> The estimate prices 45 mil. If the existing membrane is 60 mil, lines 2 and 9 should be priced at 60 mil to replace like kind and quality.",
"<b>Parapet coping.</b> The parapet wall flashing (lines 6 and 7, 213.92 LF) cannot be installed without removing and resetting the metal coping or cap on top of the parapet walls. That detach and reset is not in the estimate and will be added once measured.",
"<b>Rooftop HVAC units.</b> The estimate has 157 LF of curb flashing but no detach and reset of the rooftop units. If the units are not being replaced under HVAC line 21, they must be lifted to replace the membrane under them, and a detach and reset with crane time will be added.",
"<b>Roof drainage.</b> The estimate has no scuppers or roof drains. Any scuppers or drains in the parapet walls must be replaced and flashed into the new membrane, and will be added by count at $252.50 each (Nov 2026 New Mexico carrier pricing for a 3\" scupper)."]
s.append(Paragraph("Items To Be Confirmed On Site",h))
for x in notes: s.append(Paragraph("&bull; "+x,n)); s.append(Spacer(1,3))
s.append(Spacer(1,10))
s.append(Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner",n))
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.5*inch,bottomMargin=0.65*inch).build(s,onFirstPage=footer,onLaterPages=footer)
print(sub,tx,oh,pr,supp,trav_rcv+supp)
