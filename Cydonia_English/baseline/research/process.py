from PIL import Image,ImageFilter,ImageOps,ImageDraw,ImageFont
import numpy as np
im=Image.open('original.png').convert('L').crop((330,205,865,480))
a=np.asarray(im,dtype=float)
blur=lambda r: np.asarray(im.filter(ImageFilter.GaussianBlur(r)),dtype=float)
out=lambda x: Image.fromarray(np.uint8(np.clip(x,0,255)))
panels=[('1. ASU: original',im),('2. Contraste global',ImageOps.autocontrast(im,cutoff=1)),('3. Mascara de enfoque',out(a+1.8*(a-blur(2)))),('4. Paso alto (radio 8 px)',out(85+2.5*(a-blur(8)))),('5. Contraste local (radio 12 px)',out(110+3*(a-blur(12)))),('6. Deteccion de bordes',im.filter(ImageFilter.FIND_EDGES))]
w,h=im.size
canvas=Image.new('RGB',(w*2,h*3+3*38+55),'#151515')
d=ImageDraw.Draw(canvas); font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
d.text((12,12),'THEMIS V54642014 | ASU / Mars Odyssey | Recorte sin IA generativa',font=font,fill='white')
for i,(name,p) in enumerate(panels):
 x=i%2*w;y=50+i//2*(h+38)
 d.text((x+10,y+5),name,font=font,fill='white')
 canvas.paste(p.convert('RGB'),(x,y+32))
canvas.save('Comparacion_Cydonia.png')
print('saturated',np.mean(a==255), 'shape',a.shape)
