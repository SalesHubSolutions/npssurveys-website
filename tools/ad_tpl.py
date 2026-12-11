import sys; sys.path.insert(0,'/home/claude/iris')
import os; os.chdir('/home/claude/iris')
from lib import *
import qrcode
def card_dial(img,d,x,y,S,label,delta,deltatxt):
    dial=Image.open('/home/claude/npssurveys-website/brand/dials/dial-nps-2048.png').convert('RGBA'); dw=250*S; dial=dial.resize((dw,int(dial.height*dw/dial.width)),Image.LANCZOS)
    cW=dw+48*S; cH=dial.height+116*S
    _shadow(img,x,y,cW,cH,S); d=ImageDraw.Draw(img); d.rounded_rectangle((x,y,x+cW,y+cH),26*S,fill='white')
    d.text((x+24*S,y+20*S),label,font=font('Sans-Bold',17*S),fill=NAVY)
    img.alpha_composite(dial,(x+24*S,y+54*S)); d=ImageDraw.Draw(img)
    f=font('Sans-Bold',20*S); d.text((x+24*S,y+54*S+dial.height+10*S),delta,font=f,fill=(38,122,114))
    d.text((x+24*S+d.textlength(delta+' ',font=f),y+54*S+dial.height+10*S),deltatxt,font=font('Sans-Regular',20*S),fill=MUTED)
def card_task(img,d,x,y,S,title,rows):
    # rows: list of (color, text)
    cW=430*S; cH=(70+len(rows)*52)*S
    _shadow(img,x,y,cW,cH,S); d=ImageDraw.Draw(img); d.rounded_rectangle((x,y,x+cW,y+cH),26*S,fill='white')
    d.text((x+24*S,y+22*S),title,font=font('Sans-Bold',17*S),fill=NAVY)
    yy=y+64*S
    for c,t in rows:
        d.ellipse((x+24*S,yy+7*S,x+40*S,yy+23*S),fill=c)
        d.text((x+54*S,yy),t,font=font('Sans-SemiBold',21*S),fill=NAVY); yy+=52*S
def _shadow(img,x,y,w,h,S):
    W,H=img.size; sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x,y+16*S,x+w,y+h+16*S),26*S,fill=(0,10,60,110)); img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22*S)))
def build(out,kicker,head,body,card,cta_url_text,qr_url,qr_label,kdot=(235,102,101),hsize=62):
    S=2; W,H=1080*S,1350*S
    img=klein_bg(W,H)
    d=ImageDraw.Draw(img); M=64*S
    logo(img,(M,M),300*S,white=True)
    b=Image.open('/home/claude/npssurveys-website/brand/partners/badges/agentexchange-h-960.png').convert('RGBA')
    bh=64*S; b=b.resize((int(b.width*bh/b.height),bh),Image.LANCZOS)
    cw,chh=b.width+36*S,bh+28*S; cx=W-M-cw; cy=M-4*S
    d.rounded_rectangle((cx,cy,cx+cw,cy+chh),18*S,fill='white'); img.alpha_composite(b,(cx+18*S,cy+14*S))
    y=M+150*S
    pill(img,(M,y),46*S,kicker,font('Sans-SemiBold',22*S),(255,255,255,235),KLEIN,24*S,dot=kdot,shadow=False)
    d=ImageDraw.Draw(img); y+=46*S+34*S
    while True:
        hf=font('Serif-SemiBold',hsize*S)
        if max(d.textlength(l,font=hf) for l in head)<=540*S or hsize<=44: break
        hsize-=2
    for l in head:
        d.text((M,y),l,font=hf,fill='white'); y+=int(hsize*1.19)*S
    y+=14*S
    y=para(d,(M,y),body,font('Sans-Regular',26*S),(214,224,255),500*S,38*S)
    place_iris(img,800*S,W*.80,H-230*S)
    d=ImageDraw.Draw(img)
    card[0](img,d,M,y+34*S,S,*card[1:])
    d=ImageDraw.Draw(img)
    bandH=230*S; d.rectangle((0,H-bandH,W,H),fill=(0,34,125,255))
    cf=font('Sans-SemiBold',30*S); t='Start your free 15-day trial'; tw=d.textlength(t,font=cf); byy=H-bandH+48*S
    d.rounded_rectangle((M,byy,M+tw+70*S,byy+76*S),38*S,fill=YEL); d.text((M+35*S,byy+19*S),t,font=cf,fill=NAVY)
    d.text((M,byy+100*S),cta_url_text,font=font('Sans-SemiBold',28*S),fill='white')
    d.text((M,byy+138*S),'On Salesforce AgentExchange  ·  support@saleshub.info',font=font('Sans-Regular',20*S),fill=(200,213,255))
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=0,box_size=20); q.add_data(qr_url); q.make()
    qp=150*S; qi=q.make_image(fill_color=KLEIN,back_color='white').convert('RGB').resize((qp,qp),Image.NEAREST)
    s=int(qp*.22); pad=Image.new('RGB',(s,s),'white'); m=Image.open('mark-klein.png').convert('RGBA').resize((int(s*.78),)*2,Image.LANCZOS); pad.paste(m,((s-m.width)//2,(s-m.height)//2),m); qi.paste(pad,((qp-s)//2,(qp-s)//2))
    qx=W-M-qp-28*S; qy=H-bandH+(bandH-qp-28*S-34*S)//2
    d.rounded_rectangle((qx,qy,qx+qp+28*S,qy+qp+28*S+34*S),18*S,fill='white'); img.paste(qi,(qx+14*S,qy+14*S)); d=ImageDraw.Draw(img)
    lf=font('Sans-SemiBold',13*S); d.text((qx+14*S+(qp-d.textlength(qr_label,font=lf))/2,qy+qp+20*S),qr_label,font=lf,fill=NAVY)
    o=img.convert('RGB'); o.resize((1080,1350),Image.LANCZOS).save(out,quality=92,subsampling=0)

def _round(im,r):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width,im.height),r,fill=255); im=im.convert('RGBA'); im.putalpha(m); return im
def _cover(im,w,h,fx=.5,fy=.35):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=int((im.width-w)*fx); y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def build_human(out,kicker,head,body,photo,screen,crop,cta_url_text,qr_url,qr_label,kdot=(235,102,101),hsize=58,pfx=.5,pfy=.3):
    # 1x canvas (photos are 800px wide; keep them at native size, no upscaling)
    S=2; W,H=1080*S,1350*S
    img=klein_bg(W,H)
    d=ImageDraw.Draw(img); M=64*S
    logo(img,(M,M),300*S,white=True)
    b=Image.open('/home/claude/npssurveys-website/brand/partners/badges/agentexchange-h-960.png').convert('RGBA')
    bh=64*S; b=b.resize((int(b.width*bh/b.height),bh),Image.LANCZOS)
    cw,chh=b.width+36*S,bh+28*S; cx=W-M-cw; cy=M-4*S
    d.rounded_rectangle((cx,cy,cx+cw,cy+chh),18*S,fill='white'); img.alpha_composite(b,(cx+18*S,cy+14*S))
    y=M+150*S
    pill(img,(M,y),46*S,kicker,font('Sans-SemiBold',22*S),(255,255,255,235),KLEIN,24*S,dot=kdot,shadow=False)
    d=ImageDraw.Draw(img); y+=46*S+30*S
    while True:
        hf=font('Serif-SemiBold',hsize*S)
        if max(d.textlength(l,font=hf) for l in head)<=W-2*M or hsize<=44: break
        hsize-=2
    for l in head: d.text((M,y),l,font=hf,fill='white'); y+=int(hsize*1.17)*S
    y+=22*S
    y=para(d,(M,y),body,font('Sans-Regular',25*S),(214,224,255),W-2*M,36*S)
    # photo right
    bandH=230*S; top=y+30*S; bot=H-bandH-40*S
    pw=470*S; ph=bot-top
    ph_im=_cover(Image.open(photo).convert('RGB'),pw,ph,pfx,pfy)
    px=W-M-pw
    _shadow(img,px,top,pw,ph,S); img.alpha_composite(_round(ph_im,28*S),(px,top))
    # product screen card overlapping left
    sc=Image.open(screen).convert('RGB'); x0,y0,x1,y1=crop; sc=sc.crop((int(x0*sc.width),int(y0*sc.height),int(x1*sc.width),int(y1*sc.height)))
    sw=600*S; sh_=int(sc.height*sw/sc.width); maxh=ph-80*S
    if sh_>maxh: sh_=maxh; sw=int(sc.width*sh_/sc.height)
    sc=sc.resize((sw,sh_),Image.LANCZOS)
    sx=M; sy=top+(ph-sh_)//2+30*S
    fr=Image.new('RGBA',(sw+16*S,sh_+16*S),(255,255,255,255)); fr.paste(sc,(8*S,8*S)); fr=_round(fr,20*S)
    _shadow(img,sx,sy,fr.width,fr.height,S); img.alpha_composite(fr,(sx,sy))
    d=ImageDraw.Draw(img)
    d.rectangle((0,H-bandH,W,H),fill=(0,34,125,255))
    cf=font('Sans-SemiBold',30*S); t='Start your free 15-day trial'; tw=d.textlength(t,font=cf); byy=H-bandH+48*S
    d.rounded_rectangle((M,byy,M+tw+70*S,byy+76*S),38*S,fill=YEL); d.text((M+35*S,byy+19*S),t,font=cf,fill=NAVY)
    d.text((M,byy+100*S),cta_url_text,font=font('Sans-SemiBold',28*S),fill='white')
    d.text((M,byy+138*S),'On Salesforce AgentExchange  ·  support@saleshub.info',font=font('Sans-Regular',20*S),fill=(200,213,255))
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=0,box_size=20); q.add_data(qr_url); q.make()
    qp=150*S; qi=q.make_image(fill_color=KLEIN,back_color='white').convert('RGB').resize((qp,qp),Image.NEAREST)
    s=int(qp*.22); pad=Image.new('RGB',(s,s),'white'); m=Image.open('mark-klein.png').convert('RGBA').resize((int(s*.78),)*2,Image.LANCZOS); pad.paste(m,((s-m.width)//2,(s-m.height)//2),m); qi.paste(pad,((qp-s)//2,(qp-s)//2))
    qx=W-M-qp-28*S; qy=H-bandH+(bandH-qp-28*S-34*S)//2
    d.rounded_rectangle((qx,qy,qx+qp+28*S,qy+qp+28*S+34*S),18*S,fill='white'); img.paste(qi,(qx+14*S,qy+14*S)); d=ImageDraw.Draw(img)
    lf=font('Sans-SemiBold',13*S); d.text((qx+14*S+(qp-d.textlength(qr_label,font=lf))/2,qy+qp+20*S),qr_label,font=lf,fill=NAVY)
    img.convert('RGB').resize((1080,1350),Image.LANCZOS).save(out,quality=92,subsampling=0)

def klein_bg(W,H,glow=(.18,.08),deep=(.95,.95)):
    import numpy as np
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    base=np.array([0,47,167],np.float32)       # Klein Blue
    hi=np.array([38,88,222],np.float32)        # lit Klein
    lo=np.array([4,26,118],np.float32)         # deep Klein
    d1=np.sqrt(((x/W-glow[0])*1.0)**2+((y/H-glow[1])*1.2)**2); a=np.clip(1-d1/0.85,0,1)**1.6
    d2=np.sqrt(((x/W-deep[0]))**2+((y/H-deep[1]))**2); b=np.clip(1-d2/0.9,0,1)**1.4
    c=base[None,None,:]*(1-a[...,None])+hi[None,None,:]*a[...,None]
    c=c*(1-b[...,None]*.8)+lo[None,None,:]*(b[...,None]*.8)
    img=Image.fromarray(np.clip(c,0,255).astype('uint8'),'RGB').convert('RGBA')
    # faint Loop arcs for depth
    rg=Image.new('RGBA',(W,H),(0,0,0,0)); r=ImageDraw.Draw(rg); s=W/1080
    for cx,cy,rad,w,al in [(W*1.05,H*.62,W*.55,int(34*s),20),(W*1.05,H*.62,W*.40,int(20*s),14),(-W*.1,H*.05,W*.32,int(24*s),14)]:
        r.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=(255,255,255,al),width=w)
    img.alpha_composite(rg)
    return img
