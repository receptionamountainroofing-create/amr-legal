from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from PIL import Image, ImageOps
import glob, os, sys
SRC=sys.argv[1]; TMP=sys.argv[2]
OUT="/home/user/amr-legal/for_taylor/orders/PHOTOS_3_Quail_Run_Metal_Roof.pdf"
fs=sorted(glob.glob(os.path.join(SRC,"*.jpg")))
c=canvas.Canvas(OUT,pagesize=letter); W,H=letter
cols,rows=2,3; mx=0.5*inch; top=0.9*inch; cw=(W-2*mx)/cols; ch=(H-top-0.6*inch)/rows
per=cols*rows; pages=(len(fs)+per-1)//per
for p in range(pages):
    c.setFont("Helvetica-Bold",12); c.drawString(mx,H-0.55*inch,"3 Quail Run Rd, Monticello, NM 87939")
    c.setFont("Helvetica",9); c.drawRightString(W-mx,H-0.55*inch,"Roof photos | A Mountain Roofing LLC | Page %d of %d"%(p+1,pages))
    for k,f in enumerate(fs[p*per:(p+1)*per]):
        im=ImageOps.exif_transpose(Image.open(f)).convert("RGB"); im.thumbnail((1100,1100))
        t=os.path.join(TMP,"pp_"+os.path.basename(f)); im.save(t,quality=78)
        w,h=im.size; s=min((cw-10)/w,(ch-22)/h)
        x=mx+(k%cols)*cw+(cw-w*s)/2; y=H-top-(k//cols+1)*ch+18
        c.drawImage(t,x,y,w*s,h*s)
        c.setFont("Helvetica",8); c.drawCentredString(mx+(k%cols)*cw+cw/2,y-11,"Photo %d"%(p*per+k+1))
    c.showPage()
c.save(); print(len(fs),pages)
