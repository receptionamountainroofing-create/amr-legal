from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from decimal import Decimal as D
from PIL import Image
import os, sys
PH=sys.argv[1]
OUT="/home/user/amr-legal/for_taylor/maint/MAINTENANCE_REPORT_Campos_6676_Blackbird_Rd_Las_Cruces_2026-12-30.pdf"
ss=getSampleStyleSheet(); B=ss["BodyText"]; B.fontSize=9.5; B.leading=12.5
H=ParagraphStyle("h",parent=ss["Heading2"],fontSize=12,spaceBefore=8,spaceAfter=4,textColor=colors.HexColor("#1f3b5a"))
S=ParagraphStyle("s",parent=B,fontSize=7.5,leading=9,textColor=colors.grey)
price=D("2250.00"); tax=(price*D("0.0839")).quantize(D("0.01")); tot=price+tax
el=[]
hdr=Table([[Paragraph("<b>A Mountain Roofing LLC</b><br/>NM Contractor License #419991<br/>7690 Eagle Vista St, Las Cruces, NM 88012<br/>(575) 640-0794",B),
 Paragraph("<b>ROOF MAINTENANCE REPORT</b><br/>Date: December 30, 2026",ParagraphStyle("r",parent=B,alignment=2))]],colWidths=[3.7*inch,3.3*inch])
el+= [hdr,Spacer(1,8)]
info=Table([["Customer","Geo Campos | (575) 495-6136 | ag13campos@gmail.com"],["Property","6676 Blackbird Rd, Las Cruces, NM 88012"],["Builder","Arista (new-build home)"],["Roof type","Flat roof, granulated modified bitumen roll roofing, with canales"]],colWidths=[1.1*inch,5.9*inch])
info.setStyle(TableStyle([("FONT",(0,0),(0,-1),"Helvetica-Bold",9),("FONT",(1,0),(1,-1),"Helvetica",9),("GRID",(0,0),(-1,-1),0.4,colors.lightgrey),("BACKGROUND",(0,0),(0,-1),colors.HexColor("#eef2f6"))]))
el+=[info]
el+=[Paragraph("Inspection Findings",H)]
for t in ["<b>Purpose.</b> Roof inspection and maintenance on the new-build home to keep the roof in good condition and maintain the warranty.<br/><br/><b>Canales.</b> The roofing is not sealed correctly where the canale liners meet the roof and the parapet walls. There are open gaps and voids at the canale throats and sides, separated roofing at the edges of the metal, and debris built up inside the canales. Water running off the roof can get behind the roofing at these points.",
"<b>Pipe penetrations and problem areas.</b> Pipe penetrations and five areas of the roof need to be sealed, including open laps where the roll roofing has separated and exposed nail heads."]:
    el.append(Paragraph(t,B)); el.append(Spacer(1,4))
el+=[Paragraph("Scope of Work",H)]
for t in ["1. Clean and prepare each area being sealed.",
"2. Seal the pipe penetrations and the five problem areas with plastic roof cement, embedded fiberglass mesh, a top coat of plastic roof cement and granules to match the existing roof.",
"3. Seal all canales correctly: plastic roof cement and embedded fiberglass mesh at every canale-to-roof and canale-to-wall transition, a top coat of plastic roof cement and granules to match.",
"4. Clean up and haul off all debris from the work."]:
    el.append(Paragraph(t,B))
el+=[Paragraph("Price",H)]
pt=Table([["Roof maintenance - scope above","$%s"%format(price,",.2f")],["NM gross receipts tax (Las Cruces 8.39%)","$%s"%format(tax,",.2f")],["Total","$%s"%format(tot,",.2f")]],colWidths=[5.4*inch,1.6*inch])
pt.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",9.5),("FONT",(0,-1),(-1,-1),"Helvetica-Bold",10),("ALIGN",(1,0),(1,-1),"RIGHT"),("LINEABOVE",(0,-1),(-1,-1),0.8,colors.black),("GRID",(0,0),(-1,-2),0.3,colors.lightgrey)]))
el+=[pt]
el+=[Paragraph("Warranty",H),Paragraph("3-year workmanship warranty from A Mountain Roofing LLC on the areas worked, from the date of completion.",B)]
el+=[Spacer(1,22)]
sig=Table([["Homeowner signature: ______________________________","Date: ______________"],["",""],["Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner",""]],colWidths=[4.9*inch,2.1*inch])
sig.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",9.5)]))
el+=[sig]
el+=[PageBreak(),Paragraph("Photos",H)]
pics=["p16","p03","p07","p13","p01","p08","p14","p28"]
caps=["Property","Canale - open gap at liner","Canale - void at throat","Canale - separated roofing","Canale - open edge","Open lap, roll roofing","Open lap and cracking","Pipe penetration"]
cells=[];row=[]
for p,c in zip(pics,caps):
    f=os.path.join(PH,p+".jpg"); im=Image.open(f); im.thumbnail((900,900)); t="/tmp/claude-0/s/596537458016/scratchpad/cc/s_"+p+".jpg"; im.convert("RGB").save(t,quality=80)
    w,h=im.size; s=min(3.3*inch/w,1.85*inch/h)
    row.append([RLImage(t,w*s,h*s),Paragraph(c,S)])
    if len(row)==2: cells.append(row); row=[]
pt=Table(cells,colWidths=[3.5*inch,3.5*inch]); pt.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("ALIGN",(0,0),(-1,-1),"CENTER"),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
el+=[pt]
def foot(c,d):
    c.setFont("Helvetica",7.5); c.setFillColor(colors.grey)
    c.drawCentredString(letter[0]/2,0.45*inch,"A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d"%d.page)
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.75*inch,rightMargin=0.75*inch,topMargin=0.6*inch,bottomMargin=0.7*inch).build(el,onFirstPage=foot,onLaterPages=foot)
print(price,tax,tot)
