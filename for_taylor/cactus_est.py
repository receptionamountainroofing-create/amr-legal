from decimal import Decimal as D, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, KeepTogether, PageBreak, Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
OUT="/home/user/amr-legal/for_taylor/cactus_cafe/ESTIMATE_Cactus_Cafe_218_W_Cedar_St_Deming_Saguaro_Unlimited.pdf"
NAVY=colors.HexColor("#1F3A5F"); LIGHT=colors.HexColor("#EEF3F8"); TAX=D("0.0825")
r2=lambda v: D(v).quantize(D("0.01"), rounding=ROUND_HALF_UP); m=lambda v:"${:,.2f}".format(v)
ss=getSampleStyleSheet()
n=ParagraphStyle("n",parent=ss["Normal"],fontName="Helvetica",fontSize=9.2,leading=12)
nb=ParagraphStyle("nb",parent=n,fontName="Helvetica-Bold"); nr=ParagraphStyle("nr",parent=n,alignment=2); nbr=ParagraphStyle("nbr",parent=nb,alignment=2)
hb=ParagraphStyle("hb",parent=nb,textColor=NAVY,fontSize=10.5,spaceBefore=7,spaceAfter=3); t1=ParagraphStyle("t1",parent=nb,fontSize=15,leading=18,textColor=NAVY)
def footer(c,d):
    c.saveState(); c.setFont("Helvetica",7.5); c.setFillColor(colors.HexColor("#555555"))
    c.drawCentredString(letter[0]/2,0.4*inch,"A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d"%d.page); c.restoreState()
W=letter[0]-1.2*inch
doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.6*inch,rightMargin=0.6*inch,topMargin=0.5*inch,bottomMargin=0.7*inch,title="Estimate - Silicone Roofing System - Cactus Cafe",author="A Mountain Roofing LLC")
s=[]
hdr=Table([[Paragraph("A Mountain Roofing LLC",t1),Paragraph("<b>ESTIMATE</b>",ParagraphStyle("r",parent=t1,fontSize=14,alignment=2))],
 [Paragraph("NM Contractor License #419991 | Licensed - Bonded - Insured<br/>7690 Eagle Vista St, Las Cruces, NM 88012<br/>(575) 640-0794 | reception.amountainroofing@gmail.com",n),
  Paragraph("<b>EST-2026-CACTUS-001</b><br/>Date: December 30, 2026<br/>Valid 30 days",nr)]],colWidths=[W*0.6,W*0.4])
hdr.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,1),1.4,NAVY),("BOTTOMPADDING",(0,1),(-1,1),6)])
s+=[hdr,Spacer(1,8)]
info=Table([[Paragraph("<font color='#1F3A5F'><b>Owner</b></font><br/>Saguaro Unlimited LLC<br/>Attn: Marco Molina<br/>218 W Cedar St<br/>Deming, NM 88030",n),
 Paragraph("<font color='#1F3A5F'><b>Property</b></font><br/>Cactus Cafe (restaurant)<br/>218 W Cedar St, Deming, NM 88030<br/>Flat commercial roof - 5,659 SF (56.59 SQ), 306 LF perimeter<br/>Shingle mansard - 6 ft around the full perimeter (1,836 SF)<br/>Rooftop: 3 evaporative coolers, 1 AC unit, kitchen exhaust fan, 3 turbines, 2 skylights<br/>Insurance carrier / claim #: ____________________",n)]],colWidths=[W*0.42,W*0.58])
info.setStyle([("BACKGROUND",(0,0),(-1,-1),LIGHT),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)])
s+=[info,Paragraph("SCOPE OF WORK - HAIL DAMAGE: FOAM ROOF, ROOFTOP EQUIPMENT AND SHINGLE MANSARD",hb)]
steps=["<b>Clean and prep:</b> pressure wash the entire roof, roof edges and around all rooftop equipment; full dry time before work.",
"<b>Scarify:</b> hail impacts are spread across the entire roof surface; scarify the entire foam roof down to sound foam, including by hand around every rooftop unit, curb, pipe, conduit, gas line and skylight; all grindings vacuumed and hauled off.",
"<b>Re-foam:</b> new sprayed polyurethane foam over the entire scarified roof to restore thickness and drainage. A core sample shows sound foam over the existing roof and deck.",
"<b>Silicone Roofing System:</b> primer and Uniflex Silicone 44 over the entire roof to manufacturer-required thickness for one continuous, waterproof roof.",
"<b>Rooftop equipment:</b> detach and reset the 3 evaporative coolers and the AC unit with a crane; reset condensate lines; flash every unit curb and every stand leg with new pitch pans.",
"<b>Kitchen exhaust fan:</b> detach and reset the kitchen exhaust fan; flash the curb.",
"<b>Vents, pipes and skylights:</b> replace the turbine vents and pipe flashings; new skylight flashing.",
"<b>Shingle mansard:</b> tear off the hail-damaged shingles on the 6 ft mansard around the full building perimeter; new synthetic underlayment, starter, drip edge, laminated shingles and new metal flashing where the mansard meets the roof.",
"<b>Permit, supervision and clean-up:</b> City of Deming roofing permit; on-site supervision; work scheduled to keep the restaurant open; all debris hauled off; final walk-through with owner."]
for i,x in enumerate(steps,1): s.append(Paragraph("%d. %s"%(i,x),n))
F=D("5659"); MS=D("18.36"); MW=D("20.20"); P=D("306")
L=[("ROOF",),
 ("Clean with pressure/chemical spray","5,659","SF",D("0.38"),F),
 ("Scarify sprayed polyurethane foam roofing (SPF)","5,659","SF",D("1.17"),F),
 ("Re-coat with sprayed polyurethane foam roofing (SPF)","5,659","SF",D("6.30"),F),
 ("Roofer - labor to scarify around roof penetrations, HVAC, electrical and gas conduit","6","HR",D("135.74"),D("6")),
 ("Roofer - labor to scarify around skylights","2.5","HR",D("135.74"),D("2.5")),
 ("Silicone Roofing System - elastomeric roof primer","56.59","SQ",D("90.65"),D("56.59")),
 ("Silicone Roofing System - Uniflex Silicone 44, elastomeric roof system (includes 10% waste)","62.25","SQ",D("186.75"),D("62.25")),
 ("ROOFTOP EQUIPMENT",),
 ("Evaporative cooler - detach and reset","3","EA",D("636.95"),D("3")),
 ("Rooftop AC unit - detach and reset","1","EA",D("615.29"),D("1")),
 ("Crane and operator - 14 ton, 65' boom (2.5 hours per unit, 4 units)","10","HR",D("128.00"),D("10")),
 ("R&amp;R condensate drain line","4","EA",D("76.51"),D("4")),
 ("Curb flashing - rooftop units","64","LF",D("20.13"),D("64")),
 ("Pitch pan - equipment stand legs","16","EA",D("136.58"),D("16")),
 ("Kitchen exhaust fan - remove","1","EA",D("21.07"),D("1")),
 ("Kitchen exhaust fan - install (detach and reset)","1","EA",D("463.39"),D("1")),
 ("Curb flashing - kitchen exhaust fan","12","LF",D("20.13"),D("12")),
 ("R&amp;R roof vent - turbine type","3","EA",D("184.95"),D("3")),
 ("R&amp;R flashing - pipe jack","5","EA",D("65.82"),D("5")),
 ("R&amp;R skylight flashing kit","2","EA",D("118.13"),D("2")),
 ("SHINGLE MANSARD (306 LF x 6 FT)",),
 ("Tear off, haul and dispose of comp. shingles - laminated","18.36","SQ",D("61.25"),MS),
 ("Steep roof charge - tear out (mansard)","18.36","SQ",D("15.33"),MS),
 ("Laminated comp. shingle roofing - w/out felt (includes waste)","20.20","SQ",D("283.22"),MW),
 ("Steep roof charge - replace (mansard)","18.36","SQ",D("40.40"),MS),
 ("Roofing felt - synthetic underlayment","18.36","SQ",D("47.48"),MS),
 ("Asphalt starter - universal starter course","306","LF",D("2.16"),P),
 ("Drip edge","306","LF",D("3.11"),P),
 ("R&amp;R counterflashing - apron flashing at roof-to-mansard transition","306","LF",D("11.49"),P),
 ("GENERAL",),
 ("Dumpster load - approx. 30 yards, 5-7 tons","2","EA",D("871.00"),D("2")),
 ("Roofing permit","1","EA",D("200.00"),D("1")),
 ("Supervision / project management","12","HR",D("72.06"),D("12"))]
rows=[[Paragraph(x,nb if i==0 else nbr) for i,x in enumerate(["Description","Qty","Unit","Unit Price","Amount"])]]
sub=D(0)
secs=[]
for it in L:
    if len(it)==1:
        secs.append(len(rows)); rows.append([Paragraph("<b>%s</b>"%it[0],n),"","","",""]); continue
    d,q,u,p,qq=it
    a=r2(p*qq); sub+=a
    rows.append([Paragraph(d,n),Paragraph(q,nr),Paragraph(u,nr),Paragraph(m(p),nr),Paragraph(m(a),nr)])
oh=r2(sub*D("0.10")); pr=r2(sub*D("0.10")); tax=r2((sub+oh+pr)*TAX); tot=sub+oh+pr+tax
k0=len(rows)
rows+=[[Paragraph("Subtotal",nr),"","","",Paragraph(m(sub),nr)],[Paragraph("Overhead (10%)",nr),"","","",Paragraph(m(oh),nr)],[Paragraph("Profit (10%)",nr),"","","",Paragraph(m(pr),nr)],[Paragraph("NM GRT - Deming (8.25%)",nr),"","","",Paragraph(m(tax),nr)],[Paragraph("<b>Total</b>",nbr),"","","",Paragraph("<b>%s</b>"%m(tot),nbr)]]
t=Table(rows,repeatRows=1,colWidths=[W-3.3*inch,0.6*inch,0.5*inch,1.0*inch,1.2*inch])
sty=[("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,k0-1),0.25,colors.HexColor("#DDDDDD")),("LINEABOVE",(0,k0),(-1,k0),0.8,NAVY),("LINEABOVE",(0,k0+4),(-1,k0+4),1.2,NAVY),("BACKGROUND",(0,k0+4),(-1,k0+4),LIGHT)]
for i in secs: sty+=[("SPAN",(0,i),(-1,i)),("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F6F8FA"))]
for i in range(k0,len(rows)): sty.append(("SPAN",(0,i),(3,i)))
t.setStyle(sty); s+=[Spacer(1,8),Paragraph("ESTIMATE",hb),t]

mt=Table([[Paragraph("<b>Foam</b>",n),Paragraph("Sprayed polyurethane foam roofing (SPF)",n)],[Paragraph("<b>Silicone roof system</b>",n),Paragraph("Uniflex Silicone 44",n)],[Paragraph("<b>Detail sealant</b>",n),Paragraph("Uniflex One Flash",n)],[Paragraph("<b>Mansard</b>",n),Paragraph("Laminated asphalt shingles, synthetic underlayment, starter, drip edge, apron flashing",n)],[Paragraph("<b>Reinforcement</b>",n),Paragraph("Polyester reinforcing mesh at all penetrations, curbs and transitions",n)]],colWidths=[W*0.3,W*0.7])
mt.setStyle([("LINEBELOW",(0,0),(-1,-1),0.25,colors.HexColor("#DDDDDD"))]); s.append(KeepTogether([Paragraph("Materials",hb),mt]))
W1=Paragraph("<b>8-Year Workmanship Warranty</b> from A Mountain Roofing LLC on the Silicone Roofing System from the completion date. The Uniflex manufacturer warranty applies separately under its own terms.<br/><b>7-Year Workmanship Warranty</b> on the shingle mansard from the completion date.",n)
sig=Table([[Paragraph("Owner signature: ______________________________<br/><br/>Printed name: Marco Molina, Saguaro Unlimited LLC<br/><br/>Date: ______________",n),Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner<br/><br/>Signature: ______________________________<br/><br/>Date: ______________",n)]],colWidths=[W*0.5,W*0.5])
sig.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),10)])
s.append(KeepTogether([Paragraph("Warranty",hb),W1,Spacer(1,10),sig]))
PH="/home/user/amr-legal/for_taylor/cactus_cafe/photos/"
caps=[("1_overview","Roof overview"),("2_equipment","Rooftop units, pipes and vents"),("3_foam_cooler","Exposed foam next to evaporative cooler"),("4_hail_impacts","Hail impact marks in the foam surface"),("5_roof_edge","Roof edge - surface loss"),("6_mansard","Shingle mansard and roof edge metal"),("7_core_depth","Core sample - foam depth measured"),("8_core_foam_layer","Core sample - foam layer"),("9_core_layers","Core sample - foam over existing roof and deck"),("10_core_patched","Core sample location sealed")]
cells=[]
for f,c in caps:
    from PIL import Image as PI
    iw,ih=PI.open(PH+f+".jpg").size; sc=min(W*0.48/iw,W*0.36/ih)
    cells.append([RLImage(PH+f+".jpg",width=iw*sc,height=ih*sc),Paragraph(c,ParagraphStyle("cap",parent=n,fontSize=8.5,alignment=1))])
grid=[]
for i in range(0,len(cells),2):
    grid.append([cells[i][0],cells[i+1][0]]); grid.append([cells[i][1],cells[i+1][1]])
g=Table(grid,colWidths=[W*0.5,W*0.5]); g.setStyle([("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"TOP"),("BOTTOMPADDING",(0,0),(-1,-1),4)])
s+=[PageBreak(),Paragraph("PHOTOS",hb),g]
doc.build(s,onFirstPage=footer,onLaterPages=footer); print(sub,tax,tot)
