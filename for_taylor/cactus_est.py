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
 Paragraph("<font color='#1F3A5F'><b>Property</b></font><br/>Cactus Cafe (restaurant)<br/>218 W Cedar St, Deming, NM 88030<br/>Flat commercial roof - 5,659 SF (56.59 SQ), 306 LF perimeter<br/>Shingle mansard - 6 ft, near-vertical, around the full perimeter (1,836 SF)<br/>Rooftop: 3 evaporative coolers, 1 AC unit, kitchen exhaust fan, 2 turbines, 3 skylights (1 octagon dome, 2 flat), 5 pipe vents<br/>Insurance carrier / claim #: ____________________",n)]],colWidths=[W*0.42,W*0.58])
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
F=D("5659"); MS=D("18.36"); P=D("306")
MW=D("20.33")   # 18.36 SQ + 10% waste = 20.20, rounded up to the next 1/3 SQ the way Xactimate does
# (description, note, qty, unit, unit price)
L=[("Roof1 - Flat Roof (SPF)","5,659.00 Surface Area &nbsp;&nbsp; 56.59 Number of Squares &nbsp;&nbsp; 306.00 Total Perimeter Length &nbsp;&nbsp; Pitch 0/12"),
 ("Clean with pressure/chemical spray","",F,"SF",D("0.38")),
 ("Scarify Sprayed Polyurethane Foam Roofing (SPF)","Hail impacts spread across the entire roof surface.",F,"SF",D("1.17")),
 ("Re-coat with Sprayed Polyurethane Foam Roofing (SPF)","Core sample: sound foam over existing roof and wood deck.",F,"SF",D("6.30")),
 ("Roofer - per hour","Labor to scarify around roof penetrations and HVAC, and electrical and gas conduit.",D("6"),"HR",D("135.74")),
 ("Roofer - per hour","Labor to scarify around skylights (3).",D("3"),"HR",D("135.74")),
 ("Silicone Roofing System - Elastomeric roof primer","",D("56.59"),"SQ",D("90.65")),
 ("Silicone Roofing System - Uniflex Silicone 44 (elastomeric roof system)","Includes 10% waste.",D("62.25"),"SQ",D("186.75")),
 ("Roof1 - Rooftop Equipment","3 evaporative coolers, 1 AC unit, kitchen exhaust fan, 2 turbines, 3 skylights (1 octagon dome, 2 flat), 5 pipe vents"),
 ("Evaporative cooler - Detach & reset","Detach and reset to facilitate roof replacement.",D("3"),"EA",D("636.95")),
 ("Central air - condenser unit - Detach & reset","Rooftop AC unit.",D("1"),"EA",D("615.29")),
 ("Crane and operator - 14 ton capacity - 65' extension boom","2.5 hours per rooftop unit, 4 units.",D("10"),"HR",D("128.00")),
 ("R&amp;R Condensate drain line","",D("4"),"EA",D("76.51")),
 ("R&amp;R Curb flashing - PVC/TPO","Rooftop unit curbs.",D("64"),"LF",D("19.61")),
 ("Pitch pan / pocket - PVC/TPO/Rubber","Equipment stand legs.",D("16"),"EA",D("136.58")),
 ("Remove Exhaust fan - large room","Kitchen exhaust fan.",D("1"),"EA",D("21.07")),
 ("Install Exhaust fan - large room","Kitchen exhaust fan.",D("1"),"EA",D("463.39")),
 ("R&amp;R Curb flashing - PVC/TPO","Kitchen exhaust fan curb.",D("12"),"LF",D("19.61")),
 ("R&amp;R Roof vent - turbine type","",D("2"),"EA",D("184.92")),
 ("R&amp;R Flashing - pipe jack","3 PVC plumbing vents, 1 metal flue vent, 1 small vent pipe.",D("5"),"EA",D("65.81")),
 ("R&amp;R Skylight flashing kit - dome","2 flat skylights.",D("2"),"EA",D("118.13")),
 ("R&amp;R Curb flashing - PVC/TPO","Octagon dome skylight curb.",D("24"),"LF",D("19.61")),
 ("Roof2 - Shingle Mansard","306.00 LF x 6.00 FT &nbsp;&nbsp; 1,836.00 Surface Area &nbsp;&nbsp; 18.36 Number of Squares &nbsp;&nbsp; 4 corners &nbsp;&nbsp; Near-vertical skirt below the roof edge"),
 ("Tear off, haul and dispose of comp. shingles - Laminated","",MS,"SQ",D("61.25")),
 ("Steep Roof Charge, Asphalt Shingle Roof, 10/12-12/12 - Tear Out","Mansard is near vertical - steeper than 12/12.",MS,"SQ",D("15.33")),
 ("Laminated - comp. shingle rfg. - w/out felt","18.36 SQ + 10% waste, rounded to the next 1/3 SQ.",MW,"SQ",D("283.22")),
 ("Steep Roof Charge, Asphalt Shingle Roof, 10/12-12/12 - Replace","Mansard is near vertical - steeper than 12/12.",MS,"SQ",D("40.40")),
 ("Roofing felt - synthetic underlayment","",MS,"SQ",D("47.48")),
 ("Asphalt starter - universal starter course","Mansard eave.",P,"LF",D("2.16")),
 ("Drip edge","Mansard eave.",P,"LF",D("3.11")),
 ("Hip / Ridge cap - Standard profile - composition shingles","4 mansard corners x 6 ft.",D("24"),"LF",D("6.56")),
 ("R&amp;R Counterflashing - Apron flashing","Where the mansard meets the flat roof.",P,"LF",D("11.49")),
 ("General","",),
 ("Dumpster load - Approx. 30 yards, 5-7 tons of debris","Foam grindings and shingle tear-off.",D("2"),"EA",D("871.00")),
 ("Roofing Permit","City of Deming.",D("1"),"EA",D("200.00")),
 ("Supervision / Project Management - per hour","",D("12"),"HR",D("72.06"))]
def q(v,u):
    v=D(v); return "{:,.2f} {}".format(v,u)
sm=ParagraphStyle("sm",parent=n,fontSize=7.8,leading=9.5,textColor=colors.HexColor("#555555"))
H=["","DESCRIPTION","QUANTITY","UNIT PRICE","O&amp;P","RCV"]
rows=[[Paragraph("<b>%s</b>"%h,nbr if i>1 else nb) for i,h in enumerate(H)]]
sub=D(0); op_t=D(0); secs=[]; k=0
for it in L:
    if len(it)==2:
        secs.append(len(rows)); rows.append([Paragraph("<b>%s</b><br/>%s"%(it[0],"<font size=7.8 color='#555555'>%s</font>"%it[1] if it[1] else ""),n),"","","","",""]); continue
    d,note,qq,u,p=it; k+=1
    a=r2(p*qq); op=r2(a*D("0.20")); sub+=a; op_t+=op
    rows.append([Paragraph("%d."%k,n),Paragraph(d+("<br/><font size=7.8 color='#555555'>%s</font>"%note if note else ""),n),Paragraph(q(qq,u),nr),Paragraph("{:,.2f}".format(p),nr),Paragraph("{:,.2f}".format(op),nr),Paragraph("{:,.2f}".format(a+op),nr)])
oh=r2(sub*D("0.10")); pr=op_t-oh; rcv=sub+op_t; tax=r2(rcv*TAX); tot=rcv+tax
CW=[0.3*inch,W-4.25*inch,1.05*inch,0.85*inch,0.85*inch,1.2*inch]
GR=colors.HexColor("#DDDDDD")
ht=Table([rows[0]],colWidths=CW); ht.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3)])
s+=[Spacer(1,8),Paragraph("ESTIMATE",hb)]
bounds=secs+[len(rows)]
for j in range(len(secs)):
    last=(j==len(secs)-1)
    part=([] if last else [rows[0]])+rows[bounds[j]:bounds[j+1]]
    h0=0 if last else 1
    st=Table(part,colWidths=CW,repeatRows=h0)
    st.setStyle(([] if last else [("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY)])+[("SPAN",(0,h0),(-1,h0)),("BACKGROUND",(0,h0),(-1,h0),colors.HexColor("#F6F8FA")),("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,0),(-1,-1),0.25,GR),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3)])
    s.append(KeepTogether([st]) if len(part)<=6 else st); s.append(Spacer(1,4))
tr=[]
for lab,v,b in [("Line Item Total",sub,0),("Overhead (10%)",oh,0),("Profit (10%)",pr,0),("Replacement Cost Value",rcv,1),("NM Gross Receipts Tax - Deming (8.25%)",tax,0),("Total",tot,1)]:
    tr.append([Paragraph(("<b>%s</b>" if b else "%s")%lab,nbr),Paragraph(("<b>%s</b>" if b else "%s")%m(v),nbr)])
tt=Table(tr,colWidths=[W-1.2*inch,1.2*inch]); tt.setStyle([("LINEABOVE",(0,0),(-1,0),0.8,NAVY),("LINEABOVE",(0,5),(-1,5),1.2,NAVY),("BACKGROUND",(0,5),(-1,5),LIGHT),("RIGHTPADDING",(0,0),(-1,-1),3)])
s.append(KeepTogether([tt]))


mt=Table([[Paragraph("<b>Foam</b>",n),Paragraph("Sprayed polyurethane foam roofing (SPF)",n)],[Paragraph("<b>Silicone roof system</b>",n),Paragraph("Uniflex Silicone 44",n)],[Paragraph("<b>Detail sealant</b>",n),Paragraph("Uniflex One Flash",n)],[Paragraph("<b>Mansard</b>",n),Paragraph("Laminated asphalt shingles, synthetic underlayment, starter, drip edge, apron flashing",n)],[Paragraph("<b>Reinforcement</b>",n),Paragraph("Polyester reinforcing mesh at all penetrations, curbs and transitions",n)]],colWidths=[W*0.3,W*0.7])
mt.setStyle([("LINEBELOW",(0,0),(-1,-1),0.25,colors.HexColor("#DDDDDD"))]); s.append(KeepTogether([Paragraph("Materials",hb),mt]))
W1=Paragraph("<b>8-Year Workmanship Warranty</b> from A Mountain Roofing LLC on the Silicone Roofing System from the completion date. The Uniflex manufacturer warranty applies separately under its own terms.<br/><b>7-Year Workmanship Warranty</b> on the shingle mansard from the completion date.",n)
sig=Table([[Paragraph("Owner signature: ______________________________<br/><br/>Printed name: Marco Molina, Saguaro Unlimited LLC<br/><br/>Date: ______________",n),Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner<br/><br/>Signature: ______________________________<br/><br/>Date: ______________",n)]],colWidths=[W*0.5,W*0.5])
sig.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),10)])
s.append(KeepTogether([Paragraph("Warranty",hb),W1,Spacer(1,10),sig]))
PH="/home/user/amr-legal/for_taylor/cactus_cafe/photos/"
caps=[("1_overview","Roof overview"),("2_equipment","Rooftop units, pipes and vents"),("3_foam_cooler","Exposed foam next to evaporative cooler"),("4_hail_impacts","Hail impact marks in the foam surface"),("5_roof_edge","Roof edge - surface loss"),("6_mansard","Shingle mansard and roof edge metal"),("7_core_depth","Core sample - foam depth measured"),("8_core_foam_layer","Core sample - foam layer"),("9_core_layers","Core sample - foam over existing roof and deck"),("10_core_patched","Core sample location sealed"),("11_mansard_corner","Shingle mansard corner - near-vertical skirt"),("12_octagon_skylight","Octagon dome skylight, AC unit and evaporative cooler")]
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
doc.build(s,onFirstPage=footer,onLaterPages=footer); print(sub,op_t,rcv,tax,tot)
