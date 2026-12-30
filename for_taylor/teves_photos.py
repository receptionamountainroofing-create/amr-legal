from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from PIL import Image as PI
import os
D=os.path.dirname(os.path.abspath(__file__))+'/teves';P=D+'/photos/'
OUT=D+'/COMPLETION_PHOTO_REPORT_Teves_2662_Prado_Del_Sol_JGA8317.pdf'
NAVY=colors.HexColor('#1f3864');LB=colors.HexColor('#e8edf5')
B=ParagraphStyle('b',fontName='Helvetica',fontSize=8.8,leading=11.2)
H=ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=NAVY,spaceBefore=7,spaceAfter=4)
T=ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=13,leading=16,textColor=NAVY,spaceAfter=4)
C=ParagraphStyle('c',fontName='Helvetica',fontSize=8,leading=9.6,alignment=1)
def foot(c,d):
    c.saveState();c.setFont('Helvetica',7);c.drawCentredString(letter[0]/2,0.4*inch,'A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d'%d.page);c.restoreState()
n=[0]
def grid(items,cols,mw,mh):
    cells=[]
    for f,c in items:
        n[0]+=1;w,h=PI.open(P+f).size;r=min(mw/w,mh/h)
        cells.append([Image(P+f,w*r,h*r),Paragraph('Photo %d. %s'%(n[0],c),C)])
    g=[cells[i:i+cols] for i in range(0,len(cells),cols)];g[-1]+=['']*(cols-len(g[-1]))
    tb=Table(g,colWidths=[7.5*inch/cols]*cols)
    tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(0,0),(-1,-1),'CENTER'),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
    return tb
s=[Paragraph('A MOUNTAIN ROOFING LLC',ParagraphStyle('x',fontName='Helvetica-Bold',fontSize=15,textColor=NAVY,leading=18)),
Paragraph('7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | reception.amountainroofing@gmail.com | NM License #419991',B),
Spacer(1,6),Paragraph('COMPLETION PHOTO REPORT',T)]
info=Table([[Paragraph('<b>Insured</b>',B),Paragraph('John Teves',B),Paragraph('<b>Property</b>',B),Paragraph('2662 Prado Del Sol Ave, Las Cruces, NM 88011',B)],
[Paragraph('<b>Carrier</b>',B),Paragraph('Travelers',B),Paragraph('<b>Claim No.</b>',B),Paragraph('JGA8317',B)],
[Paragraph('<b>Claim Professional</b>',B),Paragraph('Stephan Hertel',B),Paragraph('<b>Date Completed</b>',B),Paragraph('December 26, 2026',B)]],colWidths=[1.25*inch,2.35*inch,1.3*inch,2.6*inch])
info.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(0,-1),LB),('BACKGROUND',(2,0),(2,-1),LB)]))
s+=[info,Paragraph('SUMMARY',H),
Paragraph('All work at the property is complete. The flat roof was pressure washed, defects were repaired, all penetrations were sealed with One Flash and embedded mesh, and a Silicone Roofing System (Uniflex Silicone 44 with bleed-blocker primer) was installed over the entire flat roof. The parapet caps were restored the full length. At the front decorative tile, requested and paid for by the homeowner, the tile was detached, high-temp ice and water shield and Stinger synthetic underlayment were installed, and the tile was reset. The photos below document the completed work. This report accompanies Final Invoice INV-2026-TEVES-FINAL.',B),
Paragraph('PART A: CLAIM WORK - SILICONE ROOFING SYSTEM AND PARAPET CAPS',H),
grid([('a1.jpg','Overhead view - Silicone Roofing System complete on all flat roof sections, parapet caps restored'),
('a2.jpg','Aerial view - completed flat roof, parapet caps and penetrations')],2,3.6*inch,2.7*inch),
PageBreak(),Paragraph('PART A: CLAIM WORK (CONTINUED)',H),
grid([('a3.jpg','Crew completing parapet cap restoration and penetration detail'),
('a4.jpg','Parapet cap restored - silicone carried up into the cap transition'),
('a5.jpg','Parapet cap restored full length - silicone on roof side')],3,2.4*inch,3.4*inch),
Paragraph('PART B: FRONT DECORATIVE TILE - REQUESTED AND PAID BY HOMEOWNER (NOT PART OF CLAIM)',H),
grid([('b1.jpg','Tile detached - roof deck exposed'),
('b3.jpg','High-temp ice and water shield installed over the deck, including around the skylight'),
('b2.jpg','Stinger synthetic underlayment installed over the ice and water shield before the tile was reset')],3,2.4*inch,3.4*inch),
Spacer(1,8),Paragraph('Prepared by: A Mountain Roofing LLC, Taylor Gibbs, Owner',B)]
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.45*inch,bottomMargin=0.6*inch).build(s,onFirstPage=foot,onLaterPages=foot)
print(OUT)
