from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import os
D=os.path.dirname(os.path.abspath(__file__))+'/teves'
OUT=D+'/INVOICE_Teves_2662_Prado_Del_Sol_Homeowner.pdf'
NAVY=colors.HexColor('#1f3864');LB=colors.HexColor('#e8edf5')
B=ParagraphStyle('b',fontName='Helvetica',fontSize=8.8,leading=11.2)
H=ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=NAVY,spaceBefore=7,spaceAfter=3)
T=ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=13,leading=16,textColor=NAVY,spaceAfter=4)
def foot(c,d):
    c.saveState();c.setFont('Helvetica',7);c.drawCentredString(letter[0]/2,0.4*inch,'A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d'%d.page);c.restoreState()
m=lambda v:'${:,.2f}'.format(v)
A=[('Pressure wash and prep entire flat roof surface','2,083.00 SF','$0.40',833.20),
('Repair blisters and roof defects; seal all penetrations with mastic and embedded reinforcing mesh','1.00 LS','$1,250.48',1250.48),
('Silicone Roofing System - Uniflex Silicone 44 with bleed-blocker primer, 44-mil dry film thickness, entire flat roof','20.83 SQ','$475.00',9894.25),
('Parapet caps - full-length restoration with bonding agent, embedded fiberglass mesh and Unibond Foam Kote','260.00 LF','$12.50',3250.00),
('Exterior stucco crack repair - open, clean, bond, mesh and patch','40.00 EA','$90.00',3600.00)]
Bi=[('Front decorative tile - detach and reset existing tile over new high-temp ice and water shield with Stinger synthetic underlayment over it; battens, drip edge, bird stop and ridge mortar','11.00 SQ','$725.00',7975.00)]
def table(its,start,label):
    rows=[[Paragraph('<b>#</b>',B),Paragraph('<b>Description</b>',B),Paragraph('<b>Qty</b>',B),Paragraph('<b>Unit Price</b>',B),Paragraph('<b>Total</b>',B)]]
    for k,(d,q,u,v) in enumerate(its):rows.append([str(start+k),Paragraph(d,B),q,u,m(v)])
    st=round(sum(i[3] for i in its),2);tx=round(st*0.0839,2)
    rows+=[['','Subtotal','','',m(st)],['','NM Gross Receipts Tax (8.39%)','','',m(tx)],['',label,'','',m(round(st+tx,2))]]
    n=len(its);tb=Table(rows,colWidths=[0.3*inch,4.6*inch,0.85*inch,0.85*inch,0.9*inch])
    tb.setStyle(TableStyle([('GRID',(0,0),(-1,n),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),LB),('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(2,0),(-1,-1),'RIGHT'),('FONTSIZE',(0,0),(-1,-1),8.8),('ALIGN',(1,n+1),(1,-1),'RIGHT'),('FONTNAME',(0,-1),(-1,-1),'Helvetica-Bold'),('LINEABOVE',(0,-1),(-1,-1),0.8,NAVY)]))
    return tb,round(st+tx,2)
s=[Paragraph('A MOUNTAIN ROOFING LLC',ParagraphStyle('x',fontName='Helvetica-Bold',fontSize=15,textColor=NAVY,leading=18)),
Paragraph('7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | reception.amountainroofing@gmail.com | NM License #419991',B),
Spacer(1,6),Paragraph('FINAL INVOICE',T)]
info=Table([[Paragraph('<b>Invoice No.</b>',B),Paragraph('INV-2026-TEVES-HO',B),Paragraph('<b>Invoice Date</b>',B),Paragraph('December 30, 2026',B)],
[Paragraph('<b>Bill To</b>',B),Paragraph('John and Nancy Teves',B),Paragraph('<b>Property</b>',B),Paragraph('2662 Prado Del Sol Ave, Las Cruces, NM 88011',B)],
[Paragraph('<b>Insurance Claim</b>',B),Paragraph('Travelers JGA8317',B),Paragraph('<b>Date Completed</b>',B),Paragraph('December 26, 2026',B)]],colWidths=[1.25*inch,2.35*inch,1.3*inch,2.6*inch])
info.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(0,-1),LB),('BACKGROUND',(2,0),(2,-1),LB)]))
s+=[info,Paragraph('PART A: ROOF AND STUCCO WORK (TRAVELERS CLAIM)',H)]
ta,At=table(A,1,'TOTAL - PART A');s.append(ta)
s.append(Paragraph('PART B: FRONT DECORATIVE TILE (NOT PART OF CLAIM)',H))
tb,Bt=table(Bi,6,'TOTAL - PART B');s.append(tb)
tot=round(At+Bt,2);chk=19131.19;dep=4865.27
s.append(Paragraph('BALANCE',H))
bal=[['Total Job (Part A + Part B)',m(tot)],['Less: Travelers claim payment issued to you (please endorse to A Mountain Roofing LLC)','('+m(chk)+')'],['Payments received by A Mountain Roofing LLC to date','$0.00'],['BALANCE DUE',m(round(tot-chk,2))]]
bt=Table(bal,colWidths=[5.6*inch,1.9*inch])
bt.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('ALIGN',(1,0),(1,-1),'RIGHT'),('FONTSIZE',(0,0),(-1,-1),8.8),('BACKGROUND',(0,-1),(-1,-1),LB),('FONTNAME',(0,-1),(-1,-1),'Helvetica-Bold')]))
s.append(bt);s.append(Spacer(1,4))
s.append(Paragraph('Travelers is holding <b>%s</b> in recoverable depreciation on your claim. We have submitted the final invoice and completion photos to Travelers and requested its release. Any amount Travelers releases will be credited to your balance.'%m(dep),B))
s.append(Paragraph('NOTES',H))
for x in ['Warranty: Silicone Roofing System - 20-Year Manufacturer Warranty and 8-Year Workmanship; parapet cap restoration - 3-Year Workmanship; decorative tile reset - 7-Year Workmanship. Warranties are effective upon payment in full.',
'Payment is due upon receipt.']:
    s.append(Paragraph('&bull; '+x,B))
s+=[Spacer(1,8),Paragraph('Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner',B)]
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.45*inch,bottomMargin=0.6*inch).build(s,onFirstPage=foot,onLaterPages=foot)
print(OUT,At,Bt,tot,round(tot-chk,2),round(tot-chk-dep,2))
