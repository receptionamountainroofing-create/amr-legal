from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from PIL import Image as PI
import os
D=os.path.dirname(os.path.abspath(__file__))+'/wyatt'; P=D+'/photos/'
OUT=D+'/ESTIMATE_138_Wyatt_Metal_Roof_Revised.pdf'
NAVY=colors.HexColor('#1f3864')
B=ParagraphStyle('b',fontName='Helvetica',fontSize=8.6,leading=11)
BB=ParagraphStyle('bb',parent=B,fontName='Helvetica-Bold')
H=ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=NAVY,spaceBefore=6,spaceAfter=3)
T=ParagraphStyle('t',fontName='Helvetica-Bold',fontSize=13,leading=16,textColor=NAVY,spaceAfter=4)
C=ParagraphStyle('c',fontName='Helvetica',fontSize=7.2,leading=8.6,alignment=1)
def foot(c,d):
    c.saveState();c.setFont('Helvetica',7);c.drawCentredString(letter[0]/2,0.4*inch,'A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d'%d.page);c.restoreState()
s=[]
s.append(Paragraph('A MOUNTAIN ROOFING LLC',ParagraphStyle('x',fontName='Helvetica-Bold',fontSize=15,textColor=NAVY,leading=18)))
s.append(Paragraph('7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | taylor.amountainconstruction@gmail.com | NM License #419991',B))
s.append(Spacer(1,6));s.append(Paragraph('ROOF INSPECTION REPORT &amp; ESTIMATE',T))
info=Table([[Paragraph('<b>Property</b>',B),Paragraph('138 Wyatt',B),Paragraph('<b>Date</b>',B),Paragraph('December 30, 2026',B)],
 [Paragraph('<b>Building</b>',B),Paragraph('Commercial building - exposed-fastener galvanized metal roof (corrugated / ribbed panels, low-slope arched section)',B),Paragraph('<b>Estimate No.</b>',B),Paragraph('EST-2026-METAL-002',B)]],colWidths=[0.9*inch,3.7*inch,0.95*inch,1.95*inch])
info.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#e8edf5')),('BACKGROUND',(2,0),(2,-1),colors.HexColor('#e8edf5'))]))
s.append(info)
s.append(Paragraph('SUMMARY OF FINDINGS',H))
for b in ['<b>Rake trim and pipes:</b> The rake trim is fastened down and the pipes and vent stacks are sealed at the roof line.',
 '<b>Touch-ups:</b> A few areas need sealant touch-ups: the exhaust fan curb base and the open lap next to it, panel laps where the sealant is thin or separating, and the edges of sealant at some pipes and penetrations.',
 '<b>Fasteners:</b> Exposed fasteners across the roof are still rusted, several are backed out, and there are open screw holes where fasteners are missing. From inside the building, open fastener holes and rust are visible through the panels. The roof still needs to be re-screwed.']:
    s.append(Paragraph('&bull; '+b,B));s.append(Spacer(1,2))
s.append(Paragraph('RECOMMENDATION',H))
s.append(Paragraph('The metal panels are still serviceable. Full replacement is not required at this time. Touch up the sealant in the areas noted and re-screw the entire roof with new oversized gasketed fasteners. If the owner wants a long-term solution after these repairs, a Silicone Roofing System can be installed over the metal.',B))
s.append(Paragraph('ESTIMATE',H))
def item(t,bl):return Paragraph('<b>'+t+'</b><br/>'+'<br/>'.join('&bull; '+x for x in bl),B)
HR=4.0;RT=135.74;tu=round(HR*RT,2);rs=2440.00;sub=round(tu+rs,2);tax=round(sub*0.0839,2);tot=round(sub+tax,2)
m=lambda v:'${:,.2f}'.format(v)
rows=[[Paragraph('<b>Description</b>',B),Paragraph('<b>Total</b>',B)],
 [item('1. Sealant Touch-Ups',['Touch up sealant at the exhaust fan curb base and the open lap next to the curb.','Touch up thin or separating sealant at panel laps and at the edges of sealant around pipes and penetrations (%.2f HR @ $%.2f)'%(HR,RT)]),m(tu)],
 [item('2. Re-Screw Entire Roof',['Remove rusted, loose and missing fasteners across the entire roof and install new oversized gasketed screws.','Clean up and haul off all debris.']),m(rs)],
 ['Subtotal',m(sub)],['NM Gross Receipts Tax (8.39%)',m(tax)],['TOTAL ESTIMATE',m(tot)]]
et=Table(rows,colWidths=[6.3*inch,1.2*inch])
et.setStyle(TableStyle([('GRID',(0,0),(-1,2),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8edf5')),('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(1,0),(1,-1),'RIGHT'),('ALIGN',(0,3),(0,-1),'RIGHT'),('FONTSIZE',(0,0),(-1,-1),8.6),('FONTNAME',(0,5),(-1,5),'Helvetica-Bold'),('LINEABOVE',(0,5),(-1,5),0.8,NAVY)]))
s.append(et)
s.append(Paragraph('NOTES',H))
for n in ['Price includes all materials: oversized gasketed fasteners and sealant.','Warranty: 3-Year Workmanship Warranty on all areas worked, effective upon payment in full.','Payment is due upon completion. This estimate is valid for 30 days.']:
    s.append(Paragraph('&bull; '+n,B))
s.append(Spacer(1,6))
s.append(Paragraph('<b>AUTHORIZATION TO PROCEED</b> - By signing below, I authorize A Mountain Roofing LLC to perform the work described in this estimate for the stated price.',B))
s.append(Spacer(1,22))
sg=Table([['______________________________','__________________________','______________'],['Owner / Authorized Signature','Printed Name','Date']],colWidths=[2.9*inch,2.6*inch,2*inch])
sg.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),8)]));s.append(sg);s.append(Spacer(1,6))
s.append(Paragraph('Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner',B))
old=['Rake edge - rake trim and edge fasteners','Rake trim corner lifting and loose; patched panel at edge','Panel end lap with failed patch and rust staining','Rusted exposed fasteners','Vents sealed only with mastic - mastic cracked, vent rusted','Mastic patch across ribs cracked and lifting','Pipe sealed only with mastic, rusted pipe','Vent stack rusted, layered mastic and tape, no boot','Panel edge - rusted fastener washers','Panel end lap - sealant failed, lap lifting','Panel end lap - failed sealant and old patch','End lap with tar patch, rust at lap and fasteners','Panel end lap and rusted fasteners','Rusted fastener heads','Vent stack rusted at roof line, mastic flashing','Patched section, rusted fasteners','Roof edge and HVAC units','Rusted fastener','Vent stack rusted, mastic flashing failing','Backed-out fastener / open hole at panel edge','Open fastener holes and rust at edge panel','Open screw hole - missing fastener','Antenna mast sealed with mastic - failing','Building front','End lap - rusted fasteners, sealant failed','Rake trim bent and loose at corner','Rusted fastener','Antenna mast on roof - overview','HVAC curb - rust and patched sealant','Panel edge - rusted fasteners']
new=['Underside of roof - open fastener holes with rust','Underside - open fastener hole, rust at hole','Underside - rusted open fastener holes across panels','Underside - open fastener holes at panel ribs','Vent stack sealed at base - touch up sealant edges','End lap sealed - rust at fasteners, re-screw needed','Vent stack sealed at base','Pipe sealed at base - touch up sealant edges','Exhaust fan curb - touch up sealant at curb base','Pipe sealed at base - rust staining on panel','Panel end laps - touch up sealant, rust at laps','End lap - sealant separating, loose fastener','Roof overview - sealed laps, rusted fasteners','Roof overview - end laps, rust staining']
more=['End lap - rusted fasteners, re-screw needed','Vent stack sealed at base','Pipe sealed at base','Exhaust fan curb - open lap next to curb, touch up needed','Open fastener holes and rusted fasteners','Wire penetration sealed - rust staining on panel','Panel laps - rusted fasteners at lap','Panel laps - rust at laps and fasteners','Panel laps and fasteners sealed','Panel side lap and fasteners sealed']
cap={('n%02d.jpg'%(i+1)):c for i,c in enumerate(new)}
cap.update({('m%02d.jpg'%(i+1)):c for i,c in enumerate(more)})
groups=[('1. Roof Overview','Current condition of the roof after the rake trim was fastened down and the pipes were sealed.',['n13.jpg','n14.jpg']),
('2. Sealant Touch-Ups Needed','Areas where sealant is thin, separating or open and needs to be touched up (Estimate Item 1).',['n09.jpg','m04.jpg','n11.jpg','n12.jpg','n05.jpg','n08.jpg']),
('3. Re-Screw Needed - Roof Surface','Rusted, loose and missing fasteners across the roof (Estimate Item 2).',['n06.jpg','m01.jpg','m05.jpg','m07.jpg','m08.jpg','n10.jpg']),
('4. Re-Screw Needed - Underside of Roof','From inside the building, open fastener holes and rust are visible through the panels (Estimate Item 2).',['n01.jpg','n02.jpg','n03.jpg','n04.jpg']),
('5. Pipes and Penetrations Sealed','Pipes, vent stacks and penetrations are sealed at the roof line.',['n07.jpg','m02.jpg','m03.jpg','m06.jpg','m09.jpg','m10.jpg'])]
G=ParagraphStyle('g',parent=B,textColor=colors.HexColor('#444444'),spaceAfter=4)
s.append(PageBreak());s.append(Paragraph('PHOTO REPORT',T))
k=0
for title,desc,fs in groups:
    cells=[]
    for f in fs:
        k+=1;w,h=PI.open(P+f).size;mw,mh=2.3*inch,1.75*inch;r=min(mw/w,mh/h)
        cells.append([Image(P+f,w*r,h*r),Paragraph('Photo %d. %s'%(k,cap[f]),C)])
    grid=[cells[i:i+3] for i in range(0,len(cells),3)];grid[-1]+=['']*(3-len(grid[-1]))
    g=Table(grid,colWidths=[2.5*inch]*3)
    g.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(0,0),(-1,-1),'CENTER'),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    s.append(KeepTogether([Paragraph(title,H),Paragraph(desc,G),g]))
doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.5*inch,rightMargin=0.5*inch,topMargin=0.45*inch,bottomMargin=0.6*inch)
doc.build(s,onFirstPage=foot,onLaterPages=foot)
print(OUT)
