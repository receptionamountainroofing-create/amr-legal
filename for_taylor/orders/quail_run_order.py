from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import sys
OUT="/home/user/amr-legal/for_taylor/orders/MATERIAL_ORDER_3_Quail_Run_Metal_Roof.pdf"
ss=getSampleStyleSheet(); B=ss["BodyText"]; B.fontSize=10; B.leading=13
H=ParagraphStyle("h",parent=ss["Heading2"],fontSize=12.5,spaceBefore=8,spaceAfter=4,textColor=colors.HexColor("#1f3b5a"))
S=ParagraphStyle("s",parent=B,fontSize=8.5,leading=10.5,textColor=colors.HexColor("#444444"))
RED=colors.HexColor("#c00000")
el=[Paragraph("<b>MATERIAL ORDER - METAL ROOF</b>",ParagraphStyle("t",parent=B,fontSize=15,leading=19)),
Paragraph("<b>Job address: 3 Quail Run Rd, Monticello, NM 87939</b>",ParagraphStyle("a",parent=B,fontSize=12,leading=15)),Paragraph("A Mountain Roofing LLC &nbsp;|&nbsp; (575) 640-0794 &nbsp;|&nbsp; Measurements from State Farm / Hover report 11/5/2026",B),Spacer(1,6)]
def tbl(rows,w,bold_last=False):
    t=Table(rows,colWidths=w)
    st=[("FONT",(0,0),(-1,0),"Helvetica-Bold",10),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1f3b5a")),("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONT",(0,1),(-1,-1),"Helvetica",10),("GRID",(0,0),(-1,-1),0.4,colors.grey),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f2f5f8")]),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]
    t.setStyle(TableStyle(st)); return t
el+=[Paragraph("1. Panels",H)]
el+=[tbl([["Panel","Roof faces","Measured","ORDER (+10%)"],
["Ribbed 29 ga, up to 1\" rib","F2-F5 (main + right wing)","2,423 SF","2,665 SF"],
["Corrugated 29 ga galvanized","F1, F6, F7 (small sections)","577 SF","635 SF"],
["TOTAL","","3,000 SF (30 SQ)","3,300 SF (33 SQ)"]],[1.95*inch,2.55*inch,1.25*inch,1.25*inch])]
el+=[Paragraph("Panel Cut List (estimated - field verify lengths before ordering)",H)]
el+=[tbl([["Face","Panel","Length","Covers","Panels","Order"],
["F2+F3 main house","Ribbed, 36\" coverage","14'4\"","53' each side","18 per side","36 @ 14'6\""],
["F4+F5 right wing","Ribbed, 36\" coverage","13'","35' each side","12 per side","24 @ 13'"],
["F1 front","Corrugated, 24\" coverage","~10'6\"","28'5\"","15","15 @ 10'6\""],
["F6 right front","Corrugated, 24\" coverage","~12'","16'6\"","9","9 @ 12'"],
["F7 back","Corrugated, 24\" coverage","~7'","11'9\"","6","6 @ 7'"]],[1.35*inch,1.75*inch,0.75*inch,1.05*inch,0.95*inch,1.15*inch])]
el+=[Paragraph("Lengths come from the State Farm sketch and areas (they add up to State Farm's 2,423 SF ribbed and 577 SF corrugated). Add 1-2 spare panels of each length. Confirm coverage width with the supplier.",S)]
el+=[Paragraph("2. Trim and Accessories",H)]
el+=[tbl([["Item","Measured","ORDER","Notes"],
["Ridge cap (metal)","87 LF","96 LF","Main ridge 53' + right wing ridge 34'3\""],
["Drip edge (eaves)","204 LF","225 LF",""],
["Rake / gable trim","149 LF","165 LF","Perimeter 353 LF minus eaves 204 LF"],
["L-flashing, color finish (roof-to-wall)","57 LF","65 LF","Orange lines on sketch"],
["Closure strips (inside + outside)","349 LF","385 LF",""],
["Underlayment - 15 lb felt","30 SQ","33 SQ","Upgrade to 30 lb if wanted"],
["Pipe jacks","2","2",""],
["Turtle vents (metal)","4","4",""],
["Flue caps","2","2","Check size on site"],
["Skylight reglaze (10-15 SF each)","2","2",""],
["Skylight cladding (preformed aluminum)","2 LF","2 LF",""],
["Panel screws / pancake screws","","by supplier","~80 screws per square (33 SQ)"],
["Butyl tape / sealant","","by supplier","Laps, flashing, pipe jacks"]],[2.75*inch,0.85*inch,0.9*inch,2.5*inch])]
el+=[Paragraph("3. Dimensions From Sketch",H)]
el+=[tbl([["Section","Length","Notes"],
["Main house (F2 / F3)","53'","Ridge 53'. One face each side of the ridge"],
["Right wing (F4 / F5)","35' (ridge 34'3\")","About 13' ridge to eave each side"],
["F1 (front section)","28'5\" wide",""],
["F6 (right front section)","16'6\" at eave",""],
["F7 (back section)","11'9\" wide",""],
["Other marks on sketch","15'2\", 13'7\", 5'10\"","Not labeled - verify on site"]],[2.0*inch,1.7*inch,3.3*inch])]
el+=[Spacer(1,6),Image(sys.argv[1],width=3.4*inch,height=2.3*inch)]
el+=[Spacer(1,6),Paragraph("<font color='#c00000'><b>VERIFY ON SITE BEFORE ORDERING PANELS:</b></font> the report does not give panel cut lengths for each face. Measure eave to ridge on every face (F1-F7) and confirm the panel coverage width with the supplier. Our own field numbers were different (ridge 120 LF, eave 230 LF, rake 70 LF).",B)]
from reportlab.platypus import PageBreak
import os
PH=sys.argv[2]
pics=[("61","Front of house"),("48","Main roof - ribbed panels"),("43","Main roof - ribbed panels"),("24","Ridge"),("32","Corrugated section"),("28","Corrugated section"),("22","Roof-to-wall flashing"),("31","Trim / rake"),("15","Flue cap"),("12","Roof vent"),("57","Skylight"),("41","Skylight")]
cells=[];row=[]
for n,c in pics:
    f=os.path.join(PH,n+".jpg")
    from PIL import Image as PI
    w,h=PI.open(f).size; k=min(2.25*inch/w,1.75*inch/h)
    row.append([Image(f,w*k,h*k),Paragraph(c,S)])
    if len(row)==3: cells.append(row); row=[]
pt=Table(cells,colWidths=[2.33*inch]*3); pt.setStyle(TableStyle([("ALIGN",(0,0),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"TOP"),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
el+=[PageBreak(),Paragraph("4. Photos - 3 Quail Run Rd, Monticello, NM 87939",H),pt]
SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.75*inch,rightMargin=0.75*inch,topMargin=0.55*inch,bottomMargin=0.55*inch).build(el)
