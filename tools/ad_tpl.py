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
    img=bgg(W,H,cx=.62,cy=.55,hx=W*.70,hy=H*.60,hr=W*.36).convert('RGBA')
    img.alpha_composite(Image.new('RGBA',(W,H),(0,30,120,150)))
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
