from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,KeepTogether,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from PIL import Image as PI
import os
D=os.path.dirname(os.path.abspath(__file__))+'/via_estrella/'
P=D+'photos/'
OUT=D+'INSPECTION_REPORT_5637_Via_Estrella_Las_Cruces.pdf'
ss=getSampleStyleSheet()
H=ParagraphStyle('h',parent=ss['Heading2'],textColor=colors.HexColor('#1f3a5f'),spaceBefore=10,spaceAfter=6)
B=ParagraphStyle('b',parent=ss['BodyText'],fontSize=10,leading=14)
C=ParagraphStyle('c',parent=B,fontSize=8.5,leading=11,alignment=1)
T=ParagraphStyle('t',parent=ss['Title'],fontSize=18,textColor=colors.HexColor('#1f3a5f'),spaceAfter=2)
def img(f,w):
    im=PI.open(P+f);r=im.height/im.width
    return Image(P+f,width=w,height=w*r)
def grid(items,cols=3,w=2.3*inch,maxh=2.45*inch):
    cells=[];row=[]
    for f,cap in items:
        im=PI.open(P+f);r=im.height/im.width;ww=w;hh=w*r
        if hh>maxh: hh=maxh;ww=hh/r
        row.append([Image(P+f,width=ww,height=hh),Paragraph(cap,C)])
        if len(row)==cols: cells.append(row);row=[]
    if row: row+=['']*(cols-len(row));cells.append(row)
    t=Table(cells,colWidths=[w+0.15*inch]*cols)
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(0,0),(-1,-1),'CENTER'),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return t
def hdr(c,d):
    c.saveState();c.setFont('Helvetica-Bold',10);c.setFillColor(colors.HexColor('#1f3a5f'))
    c.drawString(0.6*inch,10.55*inch,'A MOUNTAIN ROOFING LLC')
    c.setFont('Helvetica',8);c.setFillColor(colors.black)
    c.drawRightString(7.9*inch,10.55*inch,'7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991')
    c.line(0.6*inch,10.48*inch,7.9*inch,10.48*inch)
    c.drawCentredString(4.25*inch,0.45*inch,f'Roof Inspection Report - 5637 Via Estrella - Page {d.page}')
    c.restoreState()
s=[]
s.append(Paragraph('Roof Inspection Report',T))
info=[['Property','5637 Via Estrella, Las Cruces, NM 88011'],
      ['Report date','December 30, 2026'],
      ['Inspected by','Taylor Gibbs, Owner - A Mountain Roofing LLC'],
      ['Roof type','Low-slope single-ply membrane roof with parapet walls'],
      ['Inspection method','Visual roof-top inspection and interior thermal imaging scan']]
t=Table(info,colWidths=[1.6*inch,5.7*inch])
t.setStyle(TableStyle([('FONT',(0,0),(0,-1),'Helvetica-Bold',9.5),('FONT',(1,0),(1,-1),'Helvetica',9.5),
 ('GRID',(0,0),(-1,-1),0.4,colors.grey),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#e8eef5')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
s+= [t,Spacer(1,8)]
s.append(Paragraph('Summary',H))
s.append(Paragraph('The new roof installation is sealing properly. The areas that leaked in the past were confirmed with the thermal scan, and those areas have all been sealed by the new roof installation. The skylights are over 20 years old, and their seals have failed from age and from years of expanding and contracting. The garage and kitchen skylights are showing active leaks on the thermal scan from blown manufacturer seals. The only remaining points where water can still get in are the skylight seals and two small openings in the termination bar sealant. A few small areas with slightly off welds were also noted. They are not a major concern but are noted in this report.',B))
s.append(Paragraph('Findings',H))
f=[['#','Area','Finding','Recommended repair'],
 ['1','Skylights (7)','Skylights are over 20 years old. The seals and caulking have failed with age and from expanding and contracting. Sealant is cracked, separated and open at the frame on all 7 skylights. The garage and kitchen skylights show active leaks on the thermal scan from blown manufacturer seals.','Remove failed caulking and re-seal all 7 skylights.'],
 ['2','Termination bar (2 small areas)','Small openings in the termination bar sealant at two small areas.','Re-seal the termination bar at both areas.'],
 ['3','Welds (few small areas)','A few small areas with slightly off welds. Not causing a major concern at this time.','Noted. Touch up the welds while on the roof for the skylight work.'],
 ['4','Previous leak areas','Thermal scan shows moisture at the freshly patched interior areas, where the previous leaks were.','No roof repair needed - confirmed sealed by the new roof installation. Moisture is from the previous leaks and should dry out.']]
ft=Table([[Paragraph(str(x),ParagraphStyle('x',parent=B,fontSize=8.8,leading=11.5,fontName='Helvetica-Bold' if i==0 else 'Helvetica')) for x in r] for i,r in enumerate(f)],colWidths=[0.3*inch,1.45*inch,2.9*inch,2.65*inch])
ft.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1f3a5f')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('VALIGN',(0,0),(-1,-1),'TOP')]))
ft._argW;s.append(ft)
s.append(Paragraph('Interior thermal scan',H))
s.append(Paragraph('Interior ceilings were scanned with a thermal imaging camera. The cooler (blue and purple) areas line up with the freshly patched ceiling areas where the earlier leaks were. These match the roof areas that have now been sealed by the new roof installation. The garage and kitchen skylights show active leaks on the scan from blown manufacturer seals. All thermal scan photos are included in this report.',B))
s.append(PageBreak())
s.append(Paragraph('Photos - Skylights (one of each of the 7)',H))
s.append(grid([('02.jpg','Skylight 1 - failed caulking at frame'),('03.jpg','Skylight 2 - failed caulking at frame'),
 ('05.jpg','Skylight 3 - failed caulking at frame'),('10.jpg','Skylight 4 - failed caulking at frame'),
 ('27.jpg','Skylight 5 - failed caulking at frame'),('29.jpg','Skylight 6 - failed caulking at frame'),
 ('41.jpg','Skylight 7 - failed caulking at frame'),('11.jpg','Close-up - seal separated from the skylight frame from age and expansion')]))
s.append(PageBreak())
s.append(Paragraph('Photos - Termination bar and welds',H))
s.append(grid([('38.jpg','Small area with slightly off weld - noted'),('42.jpg','Small area with slightly off weld - noted'),
 ('31.jpg','Termination bar - small opening in sealant'),('35.jpg','Termination bar - small opening in sealant'),
 ('13.jpg','Roof overview'),('22.jpg','Roof overview - new roof installation')]))
s.append(PageBreak())
s.append(Paragraph('Photos - Garage skylight (active leak)',H))
s.append(grid([('g48.jpg','Garage skylight - interior'),('g49.jpg','Garage skylight - thermal scan showing active leak at the skylight'),
 ('gr1.jpg','Garage skylight - thermal scan, cold wet areas at the skylight'),('gr4.jpg','Garage skylight - interior, damaged drywall next to the skylight well'),
 ('gr3.jpg','Garage skylight - thermal scan, cooler streak running down from the skylight'),('gr2.jpg','Garage skylight - thermal scan of the ceiling below the skylight')]))
s.append(PageBreak());s.append(Paragraph('Photos - Kitchen skylight (active leak)',H))
s.append(grid([('k0%d.jpg'%i,'Kitchen skylight - thermal scan %d, active leak at the skylight well'%i) for i in range(1,7)]))
s.append(Paragraph('Photos - Interior thermal scan',H))
s.append(Paragraph('Thermal scans 1-13 are the prior leak areas. Each was checked and is sealed by the new roof installation.',B))
s.append(grid([('ir01.jpg','Thermal scan 1 - prior leak area, sealed by new roof'),('ir02.jpg','Thermal scan 2 - prior leak area, sealed by new roof'),('ir03.jpg','Thermal scan 3 - prior leak area, sealed by new roof'),('ir04.jpg','Thermal scan 4 - prior leak area, sealed by new roof'),('ir05.jpg','Thermal scan 5 - prior leak area, sealed by new roof'),('ir06.jpg','Thermal scan 6 - prior leak area, sealed by new roof'),('ir07.jpg','Thermal scan 7 - prior leak area, sealed by new roof'),('ir08.jpg','Thermal scan 8 - prior leak area, sealed by new roof'),('ir09.jpg','Thermal scan 9 - prior leak area, sealed by new roof'),('ir10.jpg','Thermal scan 10 - prior leak area, sealed by new roof'),('ir11.jpg','Thermal scan 11 - prior leak area, sealed by new roof'),('ir12.jpg','Thermal scan 12 - prior leak area, sealed by new roof'),('ir13.jpg','Thermal scan 13 - prior leak area, sealed by new roof'),('g43.jpg','Thermal scan 14 - ceiling near skylight'),('g44.jpg','Thermal scan 15 - ceiling near skylight'),('g45.jpg','Skylight well - interior'),('g46.jpg','Thermal scan 16 - skylight well'),('g47.jpg','Thermal scan 17 - ceiling at skylight')]))
s.append(Spacer(1,10))
s.append(KeepTogether([Paragraph('Conclusion',H),Paragraph('The new roof installation has sealed the previous leak areas. The remaining leaks are at the skylights, which are over 20 years old with seals that have failed from age and expanding and contracting. The garage and kitchen skylights are actively leaking from blown manufacturer seals. To stop all remaining leaks, re-seal all 7 skylights and re-seal the termination bar at the two small areas. The few small areas of slightly off welds are not a major concern and are noted for the record.',B),Spacer(1,16),
 Paragraph('Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner',B)]))
SimpleDocTemplate(OUT,pagesize=letter,topMargin=0.75*inch,bottomMargin=0.7*inch,leftMargin=0.6*inch,rightMargin=0.6*inch).build(s,onFirstPage=hdr,onLaterPages=hdr)
print(OUT)
