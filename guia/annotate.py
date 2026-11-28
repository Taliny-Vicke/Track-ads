import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json
from PIL import Image,ImageDraw,ImageFont
S=os.path.join(HERE, 'shots') + '/';O=os.path.join(HERE, 'ann') + '/'
os.makedirs(O, exist_ok=True)
meta=json.load(open(S+'meta.json'))
F=ImageFont.truetype(os.path.join(os.environ.get('FONTS_DIR','/usr/share/fonts/truetype/google-fonts/ofl/'),'firasans/FiraSans-ExtraBold.ttf'),30)
MK=(255,77,0)
MAN={'style_vibrante':(0,0,1440,520),'style_suave':(0,0,1440,520),'style_branco':(0,0,1440,520),'home_user':(0,0,1440,560),'kpis_simple':(230,0,1440,430),'chart':(230,0,1440,560),'where':(230,0,1440,430),'camps':(230,0,1440,560),'sales':(230,0,1440,520),'prods':(230,0,1440,330),
 'rules':(230,0,1440,560),'links':(230,0,1440,800),'integ':(230,0,1440,620),'addplat':(230,0,1440,430),'ajustes':(230,0,1440,800),'home_adv':(0,0,1440,800),'home_simple':(0,0,1440,800),'dark_vinho':(0,0,1440,800)}
SKIP={'term_pop':[]}
for n,m in meta.items():
    im=Image.open(S+n+'.png').convert('RGB');d=m['dsf'];dr=ImageDraw.Draw(im)
    for i,b in enumerate(m['boxes']):
        if not b:continue
        x,y,w,h=[v*d for v in b]
        if w<=0 or h<=0:continue
        dr.rounded_rectangle([x-5,y-5,x+w+5,y+h+5],radius=10,outline=MK,width=int(3*d))
        r=int(17*d)
        if w>260*d and x-2*r-10>0 and h<80*d: cx=x-r-10;cy=y+h/2
        else: cx=min(im.width-r-2,x+w+4);cy=max(r+2,y-4)
        dr.ellipse([cx-r,cy-r,cx+r,cy+r],fill=MK,outline=(255,255,255),width=int(2*d))
        t=str(i+1);tw=dr.textlength(t,font=F);dr.text((cx-tw/2,cy-21),t,fill='white',font=F)
    c=m.get('crop')
    if n=='term_pop' and m['boxes'][0]:
        x,y,w,h=m['boxes'][0];c=[max(0,x-300),max(0,y-160),min(1440,x+w+300)-max(0,x-300),min(860,y+h+120)-max(0,y-160)]
    if c: box=(int((c[0]-14)*d),int((c[1]-14)*d),int((c[0]+c[2]+14)*d),int((c[1]+c[3]+14)*d))
    elif n in MAN: box=tuple(int(v*d) for v in MAN[n])
    else: box=(0,0,im.width,im.height)
    box=(max(0,box[0]),max(0,box[1]),min(im.width,box[2]),min(im.height,box[3]))
    im=im.crop(box)
    if im.width>1500: im=im.resize((1500,int(im.height*1500/im.width)),Image.LANCZOS)
    im.save(O+n+'.jpg',quality=78)
    if n=='home_simple':
        raw=Image.open(S+n+'.png').convert('RGB');raw=raw.resize((1500,int(raw.height*1500/raw.width)));raw.save(S+'cover.jpg',quality=80)
    print(n,im.size)
