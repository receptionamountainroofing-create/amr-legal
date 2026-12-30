from reportlab.lib.pagesizes import letter
from reportlab.platypus import Image, PageBreak, KeepTogether, SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import os
from PIL import Image as PI
D=os.path.dirname(os.path.abspath(__file__))+'/teves'
OUT=D+'/INVOICE_Teves_2662_Prado_Del_Sol_Travelers_JGA8317.pdf'
NAVY=colors.HexColor('#1f3864');LB=colors.HexColor('#e8edf5')
B=ParagraphStyle('b',fontName='Helvetica',fontSize=8.8,leading=11.2)
H=ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=NAVY,spaceBefore=7,spaceAfter=3)
T=ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=13,leading=16,textColor=NAVY,spaceAfter=4)
def foot(c,d):
    c.saveState();c.setFont('Helvetica',7);c.drawCentredString(letter[0]/2,0.4*inch,'A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d'%d.page);c.restoreState()
m=lambda v:'${:,.2f}'.format(v)
items=[('Pressure wash and prep entire flat roof surface','2,083.00 SF','$0.40',833.20),
('Repair blisters and roof defects; seal all penetrations with mastic and embedded reinforcing mesh - 11 scuppers, 9 exhaust caps, 9 pipe jacks (incl. 2 split boot), 1 dome skylight, 7 roof jacks, A/C stands and drains','1.00 LS','$1,250.48',1250.48),
('Silicone Roofing System - Uniflex Silicone 44 with bleed-blocker primer, applied to 44-mil dry film thickness over the entire flat roof','20.83 SQ','$475.00',9894.25),
('Parapet caps - remove loose stucco, bonding agent, embedded fiberglass mesh and Unibond Foam Kote, full length of all caps; seal cap-to-roof transitions','260.00 LF','$12.50',3250.00),
('Exterior stucco crack repair - open, clean, bond, mesh and patch','40.00 EA','$90.00',3600.00)]
sub=round(sum(i[3] for i in items),2);tax=round(sub*0.0839,2);tot=round(sub+tax,2)
s=[]
s.append(Paragraph('A MOUNTAIN ROOFING LLC',ParagraphStyle('x',fontName='Helvetica-Bold',fontSize=15,textColor=NAVY,leading=18)))
s.append(Paragraph('7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | reception.amountainroofing@gmail.com | NM License #419991',B))
s.append(Spacer(1,6));s.append(Paragraph('FINAL INVOICE - INSURANCE CLAIM',T))
info=Table([[Paragraph('<b>Invoice No.</b>',B),Paragraph('INV-2026-TEVES-FINAL',B),Paragraph('<b>Invoice Date</b>',B),Paragraph('December 30, 2026',B)],
[Paragraph('<b>Carrier</b>',B),Paragraph('Travelers',B),Paragraph('<b>Claim No.</b>',B),Paragraph('JGA8317',B)],
[Paragraph('<b>Claim Professional</b>',B),Paragraph('Stephan Hertel',B),Paragraph('<b>Carrier Estimate</b>',B),Paragraph('JOHN_TEVES_2, dated 9/24/2026',B)],
[Paragraph('<b>Insured</b>',B),Paragraph('John Teves',B),Paragraph('<b>Property</b>',B),Paragraph('2662 Prado Del Sol Ave, Las Cruces, NM 88011',B)],
[Paragraph('<b>Work Status</b>',B),Paragraph('Complete',B),Paragraph('<b>Date Completed</b>',B),Paragraph('December 26, 2026',B)]],colWidths=[1.25*inch,2.35*inch,1.3*inch,2.6*inch])
info.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(0,-1),LB),('BACKGROUND',(2,0),(2,-1),LB)]))
s.append(info)
s.append(Paragraph('SCOPE OF REPAIR',H))
s.append(Paragraph('The Travelers estimate dated 9/24/2026 provides for removal and replacement of the flat roof (20.83 SQ). With the insured\'s approval, the flat roof was instead restored with a fully adhered Silicone Roofing System over the existing roof, after pressure washing, defect repair and sealing of every penetration. The parapet caps were restored the full length and the exterior stucco cracks were repaired. All work below is complete.',B))
s.append(Paragraph('COMPLETED WORK - PART A: CLAIM JGA8317 (TRAVELERS)',H))
def table(its,start,label):
    rows=[[Paragraph('<b>#</b>',B),Paragraph('<b>Description</b>',B),Paragraph('<b>Qty</b>',B),Paragraph('<b>Unit Price</b>',B),Paragraph('<b>Total</b>',B)]]
    for k,(d,q,u,v) in enumerate(its):rows.append([str(start+k),Paragraph(d,B),q,u,m(v)])
    st=round(sum(i[3] for i in its),2);tx=round(st*0.0839,2)
    rows+=[['','Subtotal','','',m(st)],['','NM Gross Receipts Tax (8.39%)','','',m(tx)],['',label,'','',m(round(st+tx,2))]]
    n=len(its);tb=Table(rows,colWidths=[0.3*inch,4.6*inch,0.85*inch,0.85*inch,0.9*inch])
    tb.setStyle(TableStyle([('GRID',(0,0),(-1,n),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),LB),('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(2,0),(-1,-1),'RIGHT'),('FONTSIZE',(0,0),(-1,-1),8.8),('ALIGN',(1,n+1),(1,-1),'RIGHT'),('FONTNAME',(0,-1),(-1,-1),'Helvetica-Bold'),('LINEABOVE',(0,-1),(-1,-1),0.8,NAVY)]))
    return tb,round(st+tx,2)
ta,A=table(items,1,'TOTAL - PART A (CLAIM WORK)')
s.append(ta)
s.append(Paragraph('PART B: NOT PART OF CLAIM - REQUESTED AND PAID BY HOMEOWNER',H))
tile=[('Front decorative tile - detach and reset existing tile (10.00 SQ + 10% waste) with new underlayment, battens, drip edge, bird stop and ridge mortar','11.00 SQ','$725.00',7975.00)]
tb,Bt=table(tile,6,'TOTAL - PART B (HOMEOWNER)')
s.append(tb)
s.append(Spacer(1,4))
gt=Table([['TOTAL JOB (PART A + PART B)',m(round(A+Bt,2))]],colWidths=[6.6*inch,0.9*inch])
gt.setStyle(TableStyle([('FONTNAME',(0,0),(-1,-1),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('ALIGN',(0,0),(-1,-1),'RIGHT'),('BACKGROUND',(0,0),(-1,-1),LB)]))
s.append(gt)
s.append(Paragraph('Part B is not submitted to Travelers for payment and is not part of the depreciation request. It is shown so the full scope performed at the property is documented.',B))
s.append(PageBreak());s.append(Paragraph('CLAIM PAYMENT SUMMARY',H))
ps=[['Travelers Replacement Cost Value (9/24/2026)','$26,496.46'],['Less Deductible','($2,500.00)'],['Net Claim (Actual Cash Value less deductible)','$19,131.19'],['Recoverable Depreciation withheld','$4,865.27'],['Payments received by A Mountain Roofing LLC to date','$0.00']]
pt=Table(ps,colWidths=[5.6*inch,1.9*inch])
pt.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('ALIGN',(1,0),(1,-1),'RIGHT'),('FONTSIZE',(0,0),(-1,-1),8.8),('BACKGROUND',(0,3),(-1,3),LB),('FONTNAME',(0,3),(-1,3),'Helvetica-Bold')]))
s.append(pt);s.append(Spacer(1,4))
s.append(Paragraph('<b>Request:</b> The repairs are complete. Please release the recoverable depreciation of <b>$4,865.27</b> on Claim JGA8317, payable to the insured and A Mountain Roofing LLC.',B))
s.append(Paragraph('NOTES',H))
for x in ['Interior items in the Travelers estimate (TV Room) were not performed by A Mountain Roofing LLC and are not included in this invoice.',
'Warranty: Silicone Roofing System - 8-Year Workmanship; parapet cap restoration - 3-Year Workmanship; decorative tile reset - 7-Year Workmanship.',
'Completion photos are attached (pages 3-4).']:
    s.append(Paragraph('&bull; '+x,B))
cert=[Paragraph('CERTIFICATE OF COMPLETION',H)]
cert.append(Paragraph('The undersigned certify that the work described above at 2662 Prado Del Sol Ave, Las Cruces, NM 88011 has been completed.',B));cert.append(Spacer(1,22))
sg=Table([['______________________________','__________________________','______________'],['Homeowner Signature','Printed Name','Date'],['','',''],['______________________________','__________________________','______________'],['Contractor Signature','Taylor Gibbs, Owner','Date']],colWidths=[2.9*inch,2.6*inch,2*inch])
sg.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),8),('TOPPADDING',(0,3),(-1,3),14)]));cert+=[sg,Spacer(1,6),Paragraph('Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner',B)];s.append(KeepTogether(cert))
P=D+'/photos/'
C=ParagraphStyle('c',fontName='Helvetica',fontSize=7.6,leading=9.2,alignment=1)
def grid(items,cols,mw,mh):
    cells=[]
    for f,c in items:
        w,h=PI.open(P+f).size;r=min(mw/w,mh/h)
        cells.append([Image(P+f,w*r,h*r),Paragraph(c,C)])
    g=[cells[i:i+cols] for i in range(0,len(cells),cols)]
    g[-1]+=['']*(cols-len(g[-1]))
    tb=Table(g,colWidths=[7.5*inch/cols]*cols)
    tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(0,0),(-1,-1),'CENTER'),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return tb
s.append(PageBreak());s.append(Paragraph('COMPLETION PHOTOS - PART A: CLAIM WORK',H))
s.append(grid([('a1.jpg','Overhead view - Silicone Roofing System complete on all flat roof sections, parapet caps restored'),
('a2.jpg','Aerial view - completed flat roof, parapet caps and penetrations')],2,3.6*inch,2.7*inch))
s.append(grid([('a3.jpg','Crew completing parapet cap restoration and penetration detail'),
('a4.jpg','Parapet cap restored - silicone carried up into the cap transition'),
('a5.jpg','Parapet cap restored full length - silicone on roof side')],3,2.4*inch,3.3*inch))
s.append(PageBreak());s.append(Paragraph('COMPLETION PHOTOS - PART B: FRONT TILE (HOMEOWNER - NOT PART OF CLAIM)',H))
s.append(grid([('b1.jpg','Tile detached - roof deck exposed'),
('b2.jpg','New underlayment installed'),
('b3.jpg','New underlayment and flashing at skylight before tile reset')],3,2.4*inch,3.6*inch))
doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.45*inch,bottomMargin=0.6*inch)
doc.build(s,onFirstPage=foot,onLaterPages=foot)
print(OUT,A,Bt,A+Bt)
