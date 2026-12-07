from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920

import re
LAT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def runs(t):
    out=[];cur='';dev=None
    for ch in t:
        isdev = '\u0900'<=ch<='\u097F' or ch in '\u200c\u200d'
        if ch==' ' : cur+=ch; continue
        if dev is None: dev=isdev
        if isdev!=dev: out.append((cur,dev)); cur=''; dev=isdev
        cur+=ch
    if cur: out.append((cur,dev if dev is not None else True))
    return out
def fonts(sz):
    return ImageFont.truetype('assets/NotoSansDevanagari-Bold.ttf',sz,layout_engine=ImageFont.Layout.RAQM), ImageFont.truetype(LAT,int(sz*0.86))
def mw(t,sz):
    fd,fl=fonts(sz); return sum((fd if dv else fl).getlength(r) for r,dv in runs(t))
def mtext(d,x,y,t,sz,fill):
    fd,fl=fonts(sz)
    for r,dv in runs(t):
        f=fd if dv else fl
        d.text((x,y+(0 if dv else int(sz*0.06))),r,font=f,fill=fill); x+=f.getlength(r)
F=lambda s: ImageFont.truetype('assets/NotoSansDevanagari-Bold.ttf', s, layout_engine=ImageFont.Layout.RAQM)
def rr(d,box,r,fill): d.rounded_rectangle(box,r,fill=fill)
# persistent overlay: logo card, CTA band w/ QR
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
logo=Image.open('assets/logo.jpg').convert('RGB').crop((170,30,1130,810))
lw=300; lh=int(logo.height*lw/logo.width); logo=logo.resize((lw,lh),Image.LANCZOS)
rr(d,(40,150,40+lw+24,150+lh+24),28,(255,255,255,245)); ov.paste(logo,(52,162))
# CTA band
bx0,by0,bx1,by1=36,1380,1044,1672
rr(d,(bx0,by0,bx1,by1),40,(8,70,42,242))
qr=Image.open('assets/qr.png').convert('RGB').resize((250,250),Image.LANCZOS)
rr(d,(bx0+22,by0+21,bx0+22+250+0,by0+21+250),0,(255,255,255,255))
ov.paste(qr,(bx0+22,by0+21))
tx=bx0+22+250+30
mtext(d,tx,by0+14,'व्हाट्सऐप पर जुड़ें',70,(255,255,255,255))
mtext(d,tx,by0+120,'Join Us on WhatsApp',50,(255,214,64,255))
mtext(d,tx,by0+192,'+91 74550 37397',56,(255,255,255,255))
ov.save('assets/overlay.png')
caps=[l.rstrip('\n').replace('\\n','\n') for l in open('caps.txt',encoding='utf-8') if l.strip()]
for i,t in enumerate(caps,1):
    c=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(c)
    lines=t.split('\n'); sz=54 if len(lines)>1 else 62
    lh=int(sz*1.55); th=lh*len(lines)+44; y0=1340-th-10
    tw=int(max(mw(l,sz) for l in lines))+90
    tw=min(tw,1000)
    d.rounded_rectangle(((W-tw)//2,y0,(W+tw)//2,y0+th),36,fill=(0,0,0,170))
    for k,l in enumerate(lines):
        mtext(d,(W-mw(l,sz))/2,y0+22+k*lh,l,sz,(255,255,255,255))
    c.save(f'assets/cap{i}.png')
