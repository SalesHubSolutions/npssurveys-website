import sys; sys.path.insert(0,'/home/claude/ads'); from tpl import *
from tpl import _round,_cover
P='/home/claude/npssurveys-website/'
S=2; W,H=1080*S,1350*S; M=72*S
R=(235,102,101); GR=(150,160,175); T=(38,122,114); LB=(238,242,252)
pages=[]
def base(dark=False,n=None):
    if dark:
        img=bgg(W,H,cx=.6,cy=.5,hx=W*.7,hy=H*.6,hr=W*.4).convert('RGBA'); img.alpha_composite(Image.new('RGBA',(W,H),(0,30,120,150)))
    else:
        img=Image.new('RGBA',(W,H),LB+(255,))
        # abstract depth: soft blue glow + faint Loop rings
        for (bx,col,al) in [((W*.45,-H*.25,W*1.45,H*.55),(150,175,245),170),((-W*.5,H*.62,W*.45,H*1.4),(175,195,250),140)]:
            m=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(m).ellipse(tuple(v/4 for v in bx),fill=al)
            m=m.filter(ImageFilter.GaussianBlur(60)).resize((W,H),Image.BILINEAR)
            lay=Image.new('RGBA',(W,H),col+(0,)); lay.putalpha(m); img.alpha_composite(lay)
        rg=Image.new('RGBA',(W,H),(0,0,0,0)); r=ImageDraw.Draw(rg)
        for k,(cx,cy,rad) in enumerate([(W*1.02,H*.08,W*.42),(W*1.02,H*.08,W*.30),(-W*.05,H*1.0,W*.38)]):
            r.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=(0,47,167,16),width=int(18*S))
        img.alpha_composite(rg)
    logo(img,(M,M),260*S,white=dark)
    d=ImageDraw.Draw(img)
    if n: 
        t=f'{n} / 7'; f=font('Sans-SemiBold',22*S); d.text((W-M-d.textlength(t,font=f),M+20*S),t,font=f,fill=(200,213,255) if dark else MUTED)
    f=font('Sans-SemiBold',22*S); d.text((M,H-M-24*S),'npssurveys.com',font=f,fill='white' if dark else KLEIN)
    if n and n<7:
        t='Swipe  →'; d.text((W-M-d.textlength(t,font=f),H-M-24*S),t,font=f,fill=YEL if dark else MUTED)
    return img,d
def head(d,y,lines,dark=False,size=72):
    f=font('Serif-SemiBold',size*S)
    for l in lines: d.text((M,y),l,font=f,fill='white' if dark else NAVY); y+=int(size*1.16)*S
    return y
def body(d,y,t,dark=False,size=30,w=None):
    return para(d,(M,y),t,font('Sans-Regular',size*S),(214,224,255) if dark else MUTED,w or W-2*M,int(size*1.45)*S)
def kick(img,y,t,dark=False,dot=R):
    pill(img,(M,y),46*S,t,font('Sans-SemiBold',22*S),(255,255,255,235) if dark else (255,255,255,255),KLEIN,24*S,dot=dot,shadow=False)
    return y+46*S+36*S
def scale(img,d,y,colored=True,hi=None):
    bw=(W-2*M-10*10*S)//11
    for i in range(11):
        x=M+i*(bw+10*S); c=(R if i<=6 else GR if i<=8 else T) if colored else (255,255,255)
        if hi is not None and i!=hi: c=tuple(int(v*.35+255*.65) for v in c)
        d.rounded_rectangle((x,y,x+bw,y+bw),16*S,fill=c)
        f=font('Sans-Bold',34*S); t=str(i); d.text((x+(bw-d.textlength(t,font=f))/2,y+bw*.24),t,font=f,fill='white' if colored else NAVY)
    return y+bw
# 1 cover
img,d=base(True)
y=kick(img,M+170*S,'Explained in 60 seconds',True,T)
y=head(d,y,['What is NPS,','and what do','you do with it?'],True,70)
y=body(d,y+20*S,'The one customer question every CX team asks, the simple math behind it, and the part most teams skip.',True,30,560*S)
place_iris(img,960*S,W*.80,H)
d=ImageDraw.Draw(img); f=font('Sans-SemiBold',26*S); d.text((M,H-M-80*S),'Swipe  →',font=f,fill=YEL)
pages.append(img)
# 2 the question
img,d=base(True,2)
y=kick(img,M+170*S,'Step 1  ·  Ask one question',True)
y=head(d,y,['"How likely are you','to recommend us to','a friend or colleague?"'],True,62)
y=body(d,y+20*S,'Customers answer on a scale from 0 (not at all likely) to 10 (extremely likely).',True)
y=scale(img,d,y+60*S)
ph=Image.open(P+'brand/photos/team-meeting.jpg').convert('RGB'); pw=W-2*M; phh=H-M-90*S-(y+90*S)
img.alpha_composite(_round(_cover(ph,pw,phh,.5,.5),28*S),(M,y+80*S)); d=ImageDraw.Draw(img)
d.text((M,y+20*S),'Not at all likely',font=font('Sans-Regular',22*S),fill=(200,213,255)); t='Extremely likely'; f=font('Sans-Regular',22*S); d.text((W-M-d.textlength(t,font=f),y+20*S),t,font=f,fill=(200,213,255))
pages.append(img)
# 3 three groups
img,d=base(True,3)
y=kick(img,M+170*S,'Step 2  ·  Sort the answers',True)
y=head(d,y,['Three groups,','three stories.'],True,72)
y=scale(img,d,y+40*S)+40*S
for c,n,r,t in [(R,'Detractors','0 to 6','Unhappy. Likely to leave, and to tell others.'),(GR,'Passives','7 to 8','Satisfied, not loyal. Easy to lose to a competitor.'),(T,'Promoters','9 to 10','Loyal fans. They renew, buy more and refer.')]:
    d.rounded_rectangle((M,y,W-M,y+150*S),24*S,fill='white'); d.rounded_rectangle((M,y,M+14*S,y+150*S),7*S,fill=c)
    d.text((M+44*S,y+26*S),n,font=font('Sans-Bold',34*S),fill=NAVY); fx=font('Sans-SemiBold',26*S); d.text((W-M-30*S-d.textlength(r,font=fx),y+32*S),r,font=fx,fill=c)
    d.text((M+44*S,y+84*S),t,font=font('Sans-Regular',25*S),fill=MUTED); y+=172*S
pages.append(img)
# 4 math
img,d=base(True,4)
y=kick(img,M+170*S,'Step 3  ·  Do the math',True)
y=head(d,y,['% Promoters','minus % Detractors.'],True,72)
y=body(d,y+16*S,'Passives count in the total, but not in the score. The result runs from -100 to +100.',True)
y+=50*S; d.rounded_rectangle((M,y,W-M,y+520*S),30*S,fill='white')
dial=Image.open(P+'brand/dials/dial-nps-2048.png').convert('RGBA'); dw=420*S; dial=dial.resize((dw,int(dial.height*dw/dial.width)),Image.LANCZOS)
img.alpha_composite(dial,(M+50*S,y+60*S)); d=ImageDraw.Draw(img)
xx=M+540*S; yy=y+80*S
for lab,val,c in [('Promoters','57%',T),('Passives','28%',GR),('Detractors','15%',R)]:
    d.text((xx,yy),lab,font=font('Sans-Regular',28*S),fill=MUTED); fv=font('Sans-Bold',34*S); d.text((W-M-50*S-d.textlength(val,font=fv),yy-4*S),val,font=fv,fill=c); yy+=70*S
d.line((xx,yy+6*S,W-M-50*S,yy+6*S),fill=(220,226,240),width=3*S)
d.text((xx,yy+30*S),'57 - 15 =',font=font('Sans-Regular',30*S),fill=NAVY); fv=font('Serif-SemiBold',64*S); d.text((W-M-50*S-d.textlength('+42',font=fv),yy+14*S),'+42',font=fv,fill=T)
pages.append(img)
# 5 good score
img,d=base(True,5)
y=kick(img,M+170*S,'Step 4  ·  Read the score',True)
y=head(d,y,['Is my score good?'],True,72)
y=body(d,y+16*S,'A rough guide. Your best benchmark is your own trend, and peers in your industry.',True)
y+=50*S
for rng,lab,c in [('Below 0','More detractors than promoters. Fix this first.',R),('0 to 30','Healthy, with room to grow.',GR),('30 to 50','Strong. Customers are actively recommending you.',T),('Above 50','Excellent. Protect it.',T)]:
    d.rounded_rectangle((M,y,W-M,y+130*S),24*S,fill='white'); fr=font('Serif-SemiBold',40*S); d.text((M+36*S,y+36*S),rng,font=fr,fill=c)
    para(d,(M+330*S,y+30*S),lab,font('Sans-Regular',26*S),NAVY,W-2*M-370*S,36*S); y+=150*S
pages.append(img)
# 6 follow up
img,d=base(True,6)
y=kick(img,M+170*S,'The part most teams skip',True)
y=head(d,y,['The score is','not the point.','The follow-up is.'],True,72)
y=body(d,y+16*S,'Every detractor should get a call within two business days. Iris, our AI customer success agent, makes sure that happens: owner, due date, and a check that it worked.',True,28,560*S)
place_iris(img,880*S,W*.82,H)
d=ImageDraw.Draw(img)
x=M; yy=y+50*S; cW=470*S
d.rounded_rectangle((x,yy,x+cW,yy+270*S),26*S,fill='white'); d.text((x+26*S,yy+24*S),'LOW SCORE  ·  FOLLOW-UP',font=font('Sans-Bold',18*S),fill=NAVY)
r=yy+74*S
for c,t in [(R,'Score 3 received'),(KLEIN,'Owner assigned, due in 2 days'),(T,'Called, fixed, re-survey: 9')]:
    d.ellipse((x+26*S,r+7*S,x+44*S,r+25*S),fill=c); d.text((x+60*S,r),t,font=font('Sans-SemiBold',24*S),fill=NAVY); r+=60*S
pages.append(img)
# 7 CTA
img,d=base(True,7)
y=kick(img,M+170*S,'Run NPS inside Salesforce',True,T)
y=head(d,y,['Ask. Score.','Follow up.','All in one place.'],True,76)
y=body(d,y+16*S,'NPS Survey CX OS sends NPS, CSAT and CES surveys from Salesforce, and Iris follows up on every unhappy customer.',True,28,600*S)
y+=50*S; cf=font('Sans-SemiBold',34*S); t='Start your free 15-day trial'; tw=d.textlength(t,font=cf)
d.rounded_rectangle((M,y,M+tw+80*S,y+90*S),45*S,fill=YEL); d.text((M+40*S,y+22*S),t,font=cf,fill=NAVY)
d.text((M,y+120*S),'npssurveys.com  ·  On Salesforce AgentExchange',font=font('Sans-SemiBold',26*S),fill='white')
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=0,box_size=20); q.add_data('https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=pdf&utm_campaign=nps_explained'); q.make()
qp=260*S; qi=q.make_image(fill_color=KLEIN,back_color='white').convert('RGB').resize((qp,qp),Image.NEAREST)
qx=M; qy=y+190*S; d.rounded_rectangle((qx,qy,qx+qp+40*S,qy+qp+90*S),24*S,fill='white'); img.paste(qi,(qx+20*S,qy+20*S)); d=ImageDraw.Draw(img)
d.text((qx+20*S,qy+qp+38*S),'Scan for a free trial',font=font('Sans-SemiBold',22*S),fill=NAVY)
b=Image.open(P+'brand/partners/badges/agentexchange-h-960.png').convert('RGBA'); bh=90*S; b=b.resize((int(b.width*bh/b.height),bh),Image.LANCZOS)
bx=qx+qp+90*S; by=qy+20*S; d.rounded_rectangle((bx,by,bx+b.width+40*S,by+bh+40*S),20*S,fill='white'); img.alpha_composite(b,(bx+20*S,by+20*S))
pages.append(img)
out=[p.convert('RGB').resize((1080,1350),Image.LANCZOS) for p in pages]
dst=P+'brand/social-kit/nps-explained-carousel.pdf'
out[0].save(dst,save_all=True,append_images=out[1:],resolution=150)
for i,o in enumerate(out): o.save(f'/tmp/npsx{i+1}.jpg',quality=85)
c=Image.new('RGB',(432*7,540),'white')
for i,o in enumerate(out): c.paste(o.resize((432,540)),(i*432,0))
c.save('/tmp/npsx_sheet.jpg',quality=85); print('ok')
