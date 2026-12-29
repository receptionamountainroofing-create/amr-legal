from decimal import Decimal as D, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, KeepTogether, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
DIR="/home/user/amr-legal/for_taylor/ikard_majestic/"
NAVY=colors.HexColor("#1F3A5F"); LIGHT=colors.HexColor("#EEF3F8"); TAX=D("0.0839")
r2=lambda v: D(v).quantize(D("0.01"), rounding=ROUND_HALF_UP); m=lambda v:"${:,.2f}".format(v)
ss=getSampleStyleSheet()
n=ParagraphStyle("n",parent=ss["Normal"],fontName="Helvetica",fontSize=9,leading=11.6)
nb=ParagraphStyle("nb",parent=n,fontName="Helvetica-Bold"); nr=ParagraphStyle("nr",parent=n,alignment=2); nbr=ParagraphStyle("nbr",parent=nb,alignment=2)
hb=ParagraphStyle("hb",parent=nb,textColor=NAVY,fontSize=10.5,spaceBefore=7,spaceAfter=3); t1=ParagraphStyle("t1",parent=nb,fontSize=15,leading=18,textColor=NAVY)
def footer(c,d):
    c.saveState(); c.setFont("Helvetica",7.5); c.setFillColor(colors.HexColor("#555555"))
    c.drawCentredString(letter[0]/2,0.4*inch,"A Mountain Roofing LLC | 7690 Eagle Vista St, Las Cruces, NM 88012 | (575) 640-0794 | NM License #419991 | Page %d"%d.page); c.restoreState()
W=letter[0]-1.2*inch
UNIT=[("Interior paint and texture - walls and ceilings, 2,514 SF @ $3.50",D("8799")),
("Interior doors - remove old, hang and trim new doors",D("880")),
("Exterior doors - remove old, install new exterior doors and security doors",D("800")),
("Trim / molding - 100 LF",D("300")),
("Drywall holes and damaged areas - patch, tape, mud and texture",D("300")),
("Toilet and sink - remove and install",D("400")),
("Water plumbing - supply lines, shut-off valves and repairs",D("1800")),
("Tile",D("900")),
("Kitchen and bath cabinets - refacing",D("900")),
("Ceiling fans - 3, brushed bronze",D("600")),
("Bathroom exhaust fan - 1",D("150")),
("Light fixtures - replaced, brushed bronze",D("200")),
("Interior outlets - replaced",D("400")),
("Light switches - replaced",D("450")),
("GFCI outlets - kitchen and bath",D("200")),
("Front posts - sand, prime and paint",D("700")),
("Steps - repair",D("800")),
("Carpet - demo / clean-up and final clean",D("500"))]
assert sum(v for _,v in UNIT)==D("19079")
EXT=[("Front stucco wall - re-stucco with fiberglass mesh, 70 SY @ $32.14",D("2250")),
("Stone wall - repoint / re-grout stone, 1,491 SF @ $2.50",D("3727"))]
MAT=[("Materials - plumbing, water valves, fixtures, toilets, sinks, paint, texture, tile, electrical and supplies (crew purchase receipts)",D("13984"),""),
("Materials - additional supply receipts paid by A Mountain Roofing",D("2588"),""),
("Security screen doors - 8 (Sunset steel, almond/white), Lowe's 10/31 and 11/19",D("3304.55"),""),
("Exterior door - 32 in. (Lowe's 10/31)",D("355.06"),""),
("Door package Unit B - fiberglass 6-panel exterior door, 8 interior doors, 2 bifolds (Foxworth-Galbraith SO 20261950)",D("1324.71"),""),
("Door package Unit C - fiberglass 6-panel exterior door, 8 interior doors, 2 bifolds (Foxworth-Galbraith 10/16)",D("1324.72"),""),
("Exterior doors - fiberglass entry/back doors (Foxworth-Galbraith 11/19)",D("1873.68"),""),
("Doors and hardware (Lowe's Las Cruces 12/5)",D("771.65"),""),
("Materials - final items for punch-out (Home Depot Las Cruces 12/2)",D("1205.35"),""),
("Stucco materials - base, Foam Kote, fiberglass/EIFS mesh (ABC Supply 10/2, 10/29)",D("386.97"),"")]
labor=2*D("19079")+sum(v for _,v in EXT); mats=sum(v for _,v,_ in MAT); sub=labor+mats
def build_invoice():
    OUT=DIR+"INVOICE_Ikard_2927_Majestic_Ridge_Units_B_C_Remodel.pdf"
    doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.6*inch,rightMargin=0.6*inch,topMargin=0.5*inch,bottomMargin=0.7*inch,title="Invoice - Apartment Remodel - 2927 Majestic Ridge",author="A Mountain Roofing LLC")
    s=[]
    hdr=Table([[Paragraph("A Mountain Roofing LLC",t1),Paragraph("<b>INVOICE</b>",ParagraphStyle("r",parent=t1,fontSize=14,alignment=2))],
     [Paragraph("NM Contractor License #419991 | Licensed - Bonded - Insured<br/>7690 Eagle Vista St, Las Cruces, NM 88012<br/>(575) 640-0794 | reception.amountainroofing@gmail.com",n),
      Paragraph("<b>INV-2026-IKARD-REMODEL-001</b><br/>Date: December 26, 2026<br/>Terms: Due on receipt",nr)]],colWidths=[W*0.6,W*0.4])
    hdr.setStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,1),1.4,NAVY),("BOTTOMPADDING",(0,1),(-1,1),6)])
    s+=[hdr,Spacer(1,8)]
    info=Table([[Paragraph("<font color='#1F3A5F'><b>Bill To</b></font><br/>Paul H. Ikard<br/>Desert Oasis Leasing<br/>P.O. Box 13088<br/>Las Cruces, NM 88013-3088",n),
     Paragraph("<font color='#1F3A5F'><b>Project</b></font><br/>2927 Majestic Ridge, Las Cruces, NM<br/>Full interior remodel - Unit B and Unit C<br/>Exterior stucco wall and stone wall<br/>Fixtures and hardware in brushed bronze to match your standard units<br/><b>Status: ALL WORK COMPLETED</b>",n)]],colWidths=[W*0.42,W*0.58])
    info.setStyle([("BACKGROUND",(0,0),(-1,-1),LIGHT),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)])
    s+=[info]
    def tbl(title,items):
        rows=[[Paragraph("Description",nb),Paragraph("Amount",nbr)]]+[[Paragraph(a,n),Paragraph(m(v),nr)] for a,v in items]
        tot=sum(v for _,v in items); rows.append([Paragraph("<b>%s total</b>"%title,nr),Paragraph("<b>%s</b>"%m(tot),nbr)])
        t=Table(rows,colWidths=[W-1.3*inch,1.3*inch]); k=len(rows)
        t.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,0),0.6,NAVY),("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,1),(-1,k-2),0.25,colors.HexColor("#DDDDDD")),("LINEABOVE",(0,k-1),(-1,k-1),0.8,NAVY)])
        return [Paragraph(title.upper(),hb),t]
    s+=tbl("Unit B - labor",UNIT)
    s+=tbl("Unit C - labor",UNIT)
    s+=tbl("Exterior - labor",EXT)
    s+=tbl("Materials",[(a,v) for a,v,_ in MAT])
    tax=r2(sub*TAX); tot=sub+tax
    rows=[[Paragraph("Labor - Unit B",nr),Paragraph(m(D("19079")),nr)],[Paragraph("Labor - Unit C",nr),Paragraph(m(D("19079")),nr)],
     [Paragraph("Labor - Exterior walls",nr),Paragraph(m(sum(v for _,v in EXT)),nr)],[Paragraph("Materials",nr),Paragraph(m(mats),nr)],
     [Paragraph("<b>Subtotal</b>",nbr),Paragraph("<b>%s</b>"%m(sub),nbr)],[Paragraph("NM GRT - Las Cruces (8.39%)",nr),Paragraph(m(tax),nr)],
     [Paragraph("<b>Total</b>",nbr),Paragraph("<b>%s</b>"%m(tot),nbr)],[Paragraph("Payments received",nr),Paragraph("$0.00",nr)],
     [Paragraph("<b>BALANCE DUE</b>",nbr),Paragraph("<b>%s</b>"%m(tot),nbr)]]
    t=Table(rows,colWidths=[W-1.3*inch,1.3*inch])
    t.setStyle([("LINEABOVE",(0,4),(-1,4),0.8,NAVY),("LINEABOVE",(0,6),(-1,6),1,NAVY),("LINEABOVE",(0,8),(-1,8),1.2,NAVY),("BACKGROUND",(0,8),(-1,8),LIGHT)])
    s+=[KeepTogether([Paragraph("SUMMARY",hb),t])]
    s.append(KeepTogether([Spacer(1,8),Paragraph("All work listed above is complete.",nb),Paragraph("Warranty",hb),Paragraph("1-Year Workmanship Warranty from A Mountain Roofing LLC on all labor listed above, effective from the completion date. Manufacturer warranties on doors, fixtures and materials apply under their own terms. Does not cover tenant damage, abuse, or alterations or repairs made by others.",n),
     Spacer(1,10),Paragraph("Payment: check payable to A Mountain Roofing LLC, or card (3% card fee).",n),Spacer(1,10),Paragraph("Authorized by: A Mountain Roofing LLC, Taylor Gibbs, Owner",n)]))
    doc.build(s,onFirstPage=footer,onLaterPages=footer); return tot,tax
def build_internal(tot0,tax0):
    OUT=DIR+"INTERNAL_Cost_and_Pricing_Ikard_Majestic_FOR_TAYLOR_ONLY.pdf"
    doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.6*inch,rightMargin=0.6*inch,topMargin=0.5*inch,bottomMargin=0.7*inch,title="Internal - Ikard job cost and pricing")
    s=[Paragraph("INTERNAL - FOR TAYLOR ONLY - DO NOT SEND",t1),Paragraph("Ikard / Desert Oasis - 2927 Majestic Ridge - Units B and C remodel - job cost and what you can charge",nb),Spacer(1,6)]
    cost=[["Cost item","Source","Amount"],
     ["Pete labor - Unit B","Pete's notes ($19,079 per unit)",m(D("19079"))],["Pete labor - Unit C","Pete's notes",m(D("19079"))],
     ["Stucco wall (70 yd x $32)","Pete's notes",m(D("2250"))],["Stone wall repoint (1,491 x $2.50)","Pete's notes",m(D("3727"))]]
    for a,v,_ in MAT: cost.append([Paragraph(a,n),"receipts / notes / quote",m(v)])
    cost.append([Paragraph("<b>TOTAL JOB COST (labor + materials found)</b>",nb),"",Paragraph("<b>%s</b>"%m(sub),nbr)])
    t=Table([[c if not isinstance(c,str) else Paragraph(c,n) for c in r] for r in cost],colWidths=[W*0.52,W*0.28,W*0.2])
    t.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("VALIGN",(0,0),(-1,-1),"TOP"),("LINEBELOW",(0,0),(-1,-1),0.25,colors.HexColor("#CCCCCC")),("LINEABOVE",(0,-1),(-1,-1),1,NAVY)])
    s+=[t,Spacer(1,8),Paragraph("WHAT YOU CAN CHARGE ON TOP (markup on total cost, then GRT 8.39%)",hb)]
    rows=[["Markup","Your profit","Price before tax","GRT","Total to Paul"]]
    for p in ["0","0.10","0.15","0.20","0.25","0.30"]:
        pr=r2(sub*D(p)); pre=sub+pr; tx=r2(pre*TAX)
        rows.append([("%d%%"%int(D(p)*100)) + (" (at cost)" if p=="0" else " (10/10 O&P = 21%)" if False else ""),m(pr),m(pre),m(tx),m(pre+tx)])
    pr=r2(sub*D("0.21")); pre=sub+pr; tx=r2(pre*TAX); rows.insert(5,["21% (standard 10% OH + 10% profit)",m(pr),m(pre),m(tx),m(pre+tx)])
    t=Table([[Paragraph(c,n) for c in r] for r in rows],colWidths=[W*0.3,W*0.16,W*0.19,W*0.15,W*0.2])
    t.setStyle([("BACKGROUND",(0,0),(-1,0),LIGHT),("LINEBELOW",(0,0),(-1,-1),0.25,colors.HexColor("#CCCCCC")),("BACKGROUND",(0,5),(-1,5),colors.HexColor("#FFF4D6"))])
    s+=[t,Spacer(1,6)]
    notes=["The invoice drafted for Paul is AT COST (0%% markup): %s plus %s GRT = %s. Tell me the markup and I rebuild it with your price spread across the lines."%(m(sub),m(tax0),m(tot0)),
     "Recommended: 20-25%. Normal general contractor overhead and profit on a full remodel is 10% + 10% (21%). Pete's per-unit price of $19,079 is labor only, and you ran the job, bought and hauled material, and carried the cost since September with $0 paid.",
     "Paul has paid $0 on this remodel. The earlier stucco/fascia invoice INV-2026-IKARD-001 ($14,297.25, sent 9/14) is a separate job and shows no payment found either - make sure it is collected too.",
     "STILL MISSING / CONFIRM before sending:",
     "1) Dario's last orders - not in email; your paper receipts at home and the texts are needed. Home Depot Pro Xtra history shows about $1,175 spent 11/30-12/3 and about $1,800 in October with no emailed receipt - pull Home Depot and MyLowe's purchase history.",
     "2) Pete's receipt lines add to $13,484 but his written total is $13,984 ($500 difference - one line, probably the $465, may be $965). I used his $13,984.",
     "3) NEW from your Amex: Unit C door package paid 10/16 $1,324.72 (confirmed); Foxworth 11/19 $1,873.68 (exterior doors you asked for 10/11); Lowe's 12/5 $771.65 (likely the doors you paid at Lowe's); Home Depot 12/2 $1,205.35 (in-store, no receipt). All added - pull the Lowe's and Home Depot receipts to confirm.",
     "4) Not added (no job name, other jobs running at the same time): McCoy's $23,459, ABC $17,208, Sherwin-Williams, Walmart.com, unknown merchants. Lowe's trips with no receipt in email: 9/14, 10/9, 10/23, 10/29, 10/31 (Far East El Paso), 11/11, 11/25, 12/1, 12/18 - pull MyLowe's history. Cash App to Pedro $778 on 10/31 = reimbursing the $778 Lowe's security doors (counted once).",
     "5) Doors for the neighbors ('falta cobrar por las puertas de los vecinos') - not in this invoice; tell me the amount and which units.",
     "6) Units: Foxworth calls them A and B; your notes say B and C. Invoice uses B and C.",
     "7) Pete's crew-pay page (Patas, Gordo, Juanito, Leivor = $2,220; $2,200; $2,025) is NOT added - it looks like Pete paying his crew out of his per-unit price. If you paid those separately, tell me and I add them.",
     "8) Cash App payments to Pedro found in alerts: $1,530 (11/14), $250 (11/18), $850 (11/22), $800 + $350 (12/21) - these are payments against his labor, not extra cost."]
    for x in notes: s.append(Paragraph(x,nb if x.endswith("sending:") else n)); s.append(Spacer(1,2))
    doc.build(s,onFirstPage=footer,onLaterPages=footer)
tot,tax=build_invoice(); build_internal(tot,tax)
print("labor",labor,"mats",mats,"sub",sub,"tax",tax,"total",tot)