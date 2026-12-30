from decimal import Decimal as D, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, KeepTogether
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
  Paragraph("<b>EST-2026-CACTUS-001</b><br/>Date: December 29, 2026<br/>Valid 30 days",nr)]],colWidths=[W*0.6,W*0.4])
hdr.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,1),1.4,NAVY),("BOTTOMPADDING",(0,1),(-1,1),6)])
s+=[hdr,Spacer(1,8)]
info=Table([[Paragraph("<font color='#1F3A5F'><b>Owner</b></font><br/>Saguaro Unlimited LLC<br/>Attn: Marco Molina<br/>218 W Cedar St<br/>Deming, NM 88030",n),
 Paragraph("<font color='#1F3A5F'><b>Property</b></font><br/>Cactus Cafe (restaurant)<br/>218 W Cedar St, Deming, NM 88030<br/>Flat commercial roof - 5,659 SF (56.59 SQ), 306 LF perimeter<br/>Shingle mansard strip around the full building perimeter<br/>Insurance carrier / claim #: ____________________",n)]],colWidths=[W*0.42,W*0.58])
info.setStyle([("BACKGROUND",(0,0),(-1,-1),LIGHT),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)])
s+=[info,Paragraph("SCOPE OF WORK - SCARIFY, SILICONE ROOFING SYSTEM AND SHINGLE MANSARD",hb)]
steps=["<b>Clean and prep:</b> sweep, blow off and pressure wash the entire roof surface, roof edges, drains and around all rooftop equipment; full dry time before application.",
"<b>Scarify:</b> scarify the entire foam roof surface to remove the hail-damaged and weathered top layer down to sound foam; all grindings swept, vacuumed and hauled off before the roof system goes on.",
"<b>Roof repairs and penetrations:</b> repair damaged areas found during prep; flash and seal every rooftop unit curb, the kitchen exhaust hood, pipes, vents and drains with Uniflex One Flash and embedded polyester reinforcing mesh.",
"<b>Silicone Roofing System:</b> Uniflex Silicone 44 applied over the entire roof to the manufacturer-required thickness for one continuous, seamless, waterproof roof that holds up to UV, hail and standing water.",
"<b>Shingle mansard:</b> tear off the hail-damaged shingles on the mansard strip around the full building perimeter; install new felt, starter row, drip edge and new shingles, tied in under the roof edge metal.",
"<b>Restaurant operations:</b> work scheduled to keep the restaurant open; rooftop equipment protected during cleaning and application.",
"<b>Clean-up:</b> all debris hauled off; final walk-through with owner."]
for i,x in enumerate(steps,1): s.append(Paragraph("%d. %s"%(i,x),n))
SCARIFY=None  # $/SF - Taylor's price needed
L=[("Clean and pressure wash roof surface","5,659","SF",D("0.40"),D("5659")),
   ("Scarify foam roof surface - remove hail-damaged and weathered foam to sound foam, haul off grindings","5,659","SF",SCARIFY,D("5659")),
   ("Roof repairs and penetration flashing - rooftop unit curbs, kitchen exhaust hood, pipes, vents and drains (One Flash with embedded mesh)","1","LS",D("1250.48"),D("1")),
   ("Silicone Roofing System - Uniflex Silicone 44, complete","56.59","SQ",D("475.00"),D("56.59")),
   ("Mansard - tear off shingles","12.24","SQ",D("47.00"),D("12.24")),
   ("Mansard - shingles, supply (includes 10% waste)","13.46","SQ",D("124.88"),D("13.46")),
   ("Mansard - shingles, install","12.24","SQ",D("118.28"),D("12.24")),
   ("Mansard - felt underlayment, 15 lb","12.24","SQ",D("30.76"),D("12.24")),
   ("Mansard - starter row","306","LF",D("1.82"),D("306")),
   ("Mansard - drip edge, aluminum","306","LF",D("2.67"),D("306"))]
rows=[[Paragraph(x,nb if i==0 else nbr) for i,x in enumerate(["Description","Qty","Unit","Unit Price","Amount"])]]
sub=D(0)
for d,q,u,p,qq in L:
    if p is None:
        rows.append([Paragraph(d,n),Paragraph(q,nr),Paragraph(u,nr),Paragraph("TBD",nr),Paragraph("TBD",nr)]); continue
    a=r2(p*qq); sub+=a
    rows.append([Paragraph(d,n),Paragraph(q,nr),Paragraph(u,nr),Paragraph(m(p),nr),Paragraph(m(a),nr)])
tax=r2(sub*TAX); tot=sub+tax
k0=len(rows)
rows+=[[Paragraph("Subtotal",nr),"","","",Paragraph(m(sub),nr)],[Paragraph("NM GRT - Deming (8.25%)",nr),"","","",Paragraph(m(tax),nr)],[Paragraph("<b>Total</b>",nbr),"","","",Paragraph("<b>%s</b>"%m(tot),nbr)]]
t=Table(rows,colWidths=[W-3.3*inch,0.6*inch,0.5*inch,1.0*inch,1.2*inch])
sty=[("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,k0-1),0.25,colors.HexColor("#DDDDDD")),("LINEABOVE",(0,k0),(-1,k0),0.8,NAVY),("LINEABOVE",(0,k0+2),(-1,k0+2),1.2,NAVY),("BACKGROUND",(0,k0+2),(-1,k0+2),LIGHT)]
for i in range(k0,len(rows)): sty.append(("SPAN",(0,i),(3,i)))
t.setStyle(sty); s+=[Spacer(1,8),KeepTogether([Paragraph("ESTIMATE",hb),t])]

mt=Table([[Paragraph("<b>Silicone roof system</b>",n),Paragraph("Uniflex Silicone 44",n)],[Paragraph("<b>Detail sealant</b>",n),Paragraph("Uniflex One Flash",n)],[Paragraph("<b>Mansard</b>",n),Paragraph("Asphalt shingles, 15 lb felt, starter row, aluminum drip edge",n)],[Paragraph("<b>Reinforcement</b>",n),Paragraph("Polyester reinforcing mesh at all penetrations, curbs and transitions",n)]],colWidths=[W*0.3,W*0.7])
mt.setStyle([("LINEBELOW",(0,0),(-1,-1),0.25,colors.HexColor("#DDDDDD"))]); s.append(KeepTogether([Paragraph("Materials",hb),mt]))
s.append(Paragraph("Warranty",hb)); s.append(Paragraph("<b>8-Year Workmanship Warranty</b> from A Mountain Roofing LLC on the Silicone Roofing System from the completion date. The Uniflex manufacturer warranty applies separately under its own terms.<br/><b>7-Year Workmanship Warranty</b> on the shingle mansard from the completion date.",n))
sig=Table([[Paragraph("Owner signature: ______________________________<br/><br/>Printed name: Marco Molina, Saguaro Unlimited LLC<br/><br/>Date: ______________",n),Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner<br/><br/>Signature: ______________________________<br/><br/>Date: ______________",n)]],colWidths=[W*0.5,W*0.5])
sig.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),10)])
s.append(KeepTogether([Spacer(1,10),sig]))
doc.build(s,onFirstPage=footer,onLaterPages=footer); print(sub,tax,tot)
