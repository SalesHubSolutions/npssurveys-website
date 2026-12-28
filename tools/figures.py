"""Brand SVG figures for Insights posts. Run: python3 tools/figures.py  (writes content/figures/*.svg)
Embed in a post with {{FIG:name|Caption text}}."""
import os, math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(ROOT,"content/figures"); os.makedirs(OUT,exist_ok=True)
NAVY="#0F1A3D"; BLUE="#002FA7"; DEEP="#002FA7"; SKY="#DCE7FF"; TINT="#F4F7FF"; LINE="#DCE4F7"; MUTE="#5E6B98"; SOFT="#3B4877"
RED="#EB5757"; AMB="#E9A52B"; GRN="#23A96A"; YEL="#C9D5F2"; W="#FFFFFF"
F='font-family="IBM Plex Sans, Arial, sans-serif"'
SERIF='font-family="IBM Plex Serif, Georgia, serif"'
def t(x,y,s,size=16,fill=NAVY,w=600,a="start"):
    if size==22 and w==800 and x==40: return f'<text x="{x}" y="{y+2}" font-size="27" font-weight="600" fill="{NAVY}" text-anchor="{a}" {SERIF} letter-spacing="-0.3">{s}</text>'
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" {F}>{s}</text>'
def r(x,y,w,h,rx=12,fill=W,stroke=LINE,sw=1.5):
    big=w>=60 and h>=50 and fill in (W,"#EAF1FF")
    f2="url(#fxHi)" if fill=="#EAF1FF" else fill
    sh=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{W}" filter="url(#fxSh)"/>' if big else ""
    return sh+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f2}" stroke="{stroke}" stroke-width="{sw}"/>'
def arrow(x1,y1,x2,y2,c=BLUE,dash=False,small=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{2.5 if small else 3}" marker-end="url(#{'ahs' if small else MK.get(c,'ah')})"{" stroke-dasharray=\"7 7\"" if dash else ""}/>'
DEFS=f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker><marker id="ahs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker><marker id="aha" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{AMB}"/></marker>'+''.join(f'<marker id="ah{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{v}"/></marker>' for k,v in (("r",RED),("g",GRN)))+'<linearGradient id="fxBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8FAFF"/><stop offset="1" stop-color="#E4ECFF"/></linearGradient>'+'<radialGradient id="fxOrb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#6F8FFF" stop-opacity=".22"/><stop offset="1" stop-color="#6F8FFF" stop-opacity="0"/></radialGradient>'+'<linearGradient id="fxHi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3F7FF"/><stop offset="1" stop-color="#DFE8FF"/></linearGradient>'+'<linearGradient id="fxTile" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B57F0"/><stop offset="1" stop-color="#002FA7"/></linearGradient>'+'<filter id="fxSh" x="-15%" y="-20%" width="130%" height="160%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0C184A" flood-opacity=".12"/></filter>'+'<filter id="fxGlow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>'+'</defs>'
MK={AMB:"aha",RED:"ahr",GRN:"ahg"}
IC={"calc":'<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8 7.5h8"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/>',
 "risk":'<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17h.01"/>',
 "trend":'<path d="M4 19.5h16"/><path d="M5 15l4-4 3 3 6-7"/><path d="M14 7h4v4"/>',
 "send":'<path d="M21 3L10 14"/><path d="M21 3l-7 18-4-7-7-4z"/>',
 "case":'<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M9 7V5h6v2"/><path d="M9 13.5l2 2 4-4"/>',
 "star":'<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.8l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>',
 "db":'<ellipse cx="12" cy="6" rx="7" ry="2.8"/><path d="M5 6v12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8V6"/><path d="M5 12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8"/>',
 "user":'<circle cx="12" cy="8" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>',
 "inbox":'<path d="M3 13h5l1.5 3h5L16 13h5"/><path d="M5.5 5h13L21 13v6H3v-6z"/>',
 "eye":'<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
 "phone":'<path d="M5 4h3.5l1.5 4-2 1.5a11 11 0 0 0 6.5 6.5L16 14l4 1.5V19a1.5 1.5 0 0 1-1.6 1.5A16 16 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z"/>',
 "fix":'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
 "done":'<circle cx="12" cy="12" r="8.5"/><path d="M8.5 12.2l2.4 2.4 4.6-4.8"/>',
 "trophy":'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4"/><path d="M12 13v4M8.5 20.5h7M10 17h4"/>',
 "rocket":'<path d="M12 15l-3-3c1.5-4.5 5-7.5 10-8-.5 5-3.5 8.5-8 10z"/><path d="M9 12H5l2-4h4M12 15v4l4-2v-4"/>',
 "form":'<rect x="4" y="3.5" width="16" height="17" rx="2.5"/><path d="M8 8.5h8M8 12.5h8M8 16.5h5"/>',
 "cal":'<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "search":'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
 "export":'<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5"/><path d="M4 17v3h16v-3"/>',
 "layers":'<path d="M12 3.5l8.5 4.5L12 12.5 3.5 8z"/><path d="M3.5 12L12 16.5 20.5 12"/><path d="M3.5 16L12 20.5 20.5 16"/>',
 "swap":'<path d="M4 8h14l-3.5-3.5M20 16H6l3.5 3.5"/>',
 "team":'<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19.5a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9.5" r="2.5"/><path d="M15.8 14.2A4.5 4.5 0 0 1 21 18.5"/>',
 "info":'<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5M12 8h.01"/>',
 "bell":'<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.6 2H4.4z"/><path d="M10 21a2.2 2.2 0 0 0 4 0"/>',
 "filter":'<path d="M4 5h16l-6 7.5V19l-4-2v-4.5z"/>',
 "bars":'<path d="M5 20v-8M10 20V6M15 20v-9M20 20V9"/>',
 "gauge":'<path d="M4 16.5a8 8 0 0 1 16 0"/><path d="M12 16.5l3.5-4.5"/><circle cx="12" cy="16.5" r="1.3"/>',
 "bolt":'<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
 "window":'<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M3.5 9h17M7 6.8h.01M9.5 6.8h.01"/>',
 "ai":'<path d="M11 3.5l1.7 4.4 4.4 1.7-4.4 1.7L11 15.7l-1.7-4.4-4.4-1.7 4.4-1.7z"/><path d="M18 14.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
 "chat":'<path d="M4 5.5h16v10H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
 "settings":'<circle cx="12" cy="12" r="3"/><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8"/>'}
STEP_IC={"Enter 4 inputs":"calc","See the risk":"risk","See payback":"trend","Send to your CFO":"send","Case closes":"case","Survey sends":"send","They rate it":"star","Answer saved":"db","Owner acts":"user",
 "Pick it up":"inbox","Read first":"eye","Reach out":"phone","Fix it":"fix","Close loop":"done","Deal won":"trophy","Onboarded":"rocket","Case closed":"case","Portal task":"form","Twice a year":"cal",
 "They answer":"chat","Saved":"db","Follow-up":"bell","Discover":"search","Export":"export","Rebuild":"layers","Cut over":"swap","Hand over":"team","Basic info":"info","Survey setup":"settings","Reminders":"bell",
 "Conditions":"filter","Review":"done","Answer":"chat","Save":"db","Roll up":"bars","Band":"gauge","Act":"bolt","Open":"window","Check":"gauge","Read":"ai","Deal closes":"trophy","Buyer answers":"chat","Saved on deal":"db","Team acts":"team","Shortlist":"search","Test the loop":"bolt","Decide":"done",
 "Score 0 to 6":"chat","High case":"case","Team alert":"bell","Recovery email":"send","Tagged":"user","Score 9 or 10":"star","Advocate":"trophy","Thank-you":"send","Wait 7 days":"cal","Referral ask":"team",
 "Set filters":"filter","Read the score":"gauge","Response rate":"bars","Comments":"chat","Loop status":"done"}
def tile(x,y,key,num=None,size=46):
    k=size/24*0.78; o=(size-24*k)/2
    g=f'<rect x="{x}" y="{y+4}" width="{size}" height="{size}" rx="13" fill="#2450E6" opacity=".28" filter="url(#fxGlow)"/>'
    g+=f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="13" fill="url(#fxTile)"/><rect x="{x+1}" y="{y+1}" width="{size-2}" height="{size/2-2}" rx="12" fill="#FFFFFF" opacity=".12"/>'
    g+=f'<g transform="translate({x+o:.1f} {y+o:.1f}) scale({k:.3f})" fill="none" stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{IC[key]}</g>'
    if num is not None: g+=f'<circle cx="{x+size-2}" cy="{y+2}" r="10" fill="{NAVY}" stroke="#FFFFFF" stroke-width="2"/>'+t(x+size-2,y+6,str(num),11,W,700,"middle")
    return g

def svg(w,h,body,label): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{DEFS}<rect width="{w}" height="{h}" rx="18" fill="url(#fxBg)"/><circle cx="{w-60}" cy="30" r="{h*0.7:.0f}" fill="url(#fxOrb)"/><circle cx="40" cy="{h}" r="{h*0.55:.0f}" fill="url(#fxOrb)"/><rect x="40" y="0" width="56" height="5" rx="2.5" fill="{BLUE}"/>{body}</svg>'

def timeline():
    W_,H=1000,300; b=t(40,50,"Your last 30 days before December 31, 2026",22,NAVY,800)
    ms=[("Dec 3","Export done","inventory taken"),("Dec 7","Tool chosen","installed in sandbox"),("Dec 12","Top 3 surveys","rebuilt and tested"),("Dec 15","First survey","live in production"),("Dec 19","All surveys live","old tool read-only"),("Dec 22","Final export","old tool retired")]
    x0,x1,y=70,880,150; b+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{SKY}" stroke-width="10" stroke-linecap="round"/>'
    for i,(d,a,c) in enumerate(ms):
        x=x0+i*(x1-x0-40)/(len(ms)-1)
        b+=f'<circle cx="{x}" cy="{y}" r="15" fill="{BLUE}" stroke="{W}" stroke-width="4"/>'+t(x,y+5,str(i+1),13,W,800,"middle")
        b+=t(x,y-32,d,16,BLUE,800,"middle")+t(x,y+46,a,15,NAVY,700,"middle")+t(x,y+68,c,13,MUTE,500,"middle")
    xe=950; b+=f'<circle cx="{xe}" cy="{y}" r="20" fill="{RED}"/>'+t(xe,y+6,"!",20,W,800,"middle")+t(xe,y-36,"Dec 31",16,RED,800,"middle")+t(xe,y+108,"GetFeedback",13,RED,700,"middle")+t(xe,y+126,"Direct sunsets",13,RED,700,"middle")
    return svg(W_+20,H,b,"Timeline: six milestones from December 3 to December 22, before GetFeedback Direct sunsets on December 31, 2026")

def architecture():
    Wd,H=1000,420; b=t(40,50,"Bolt-on survey tool vs. native app",22,NAVY,800)
    # left
    b+=r(40,80,450,310,16,W)+t(64,114,"BOLT-ON",13,RED,800)+t(64,138,"Data lives in two places",16,NAVY,700)
    b+=r(70,170,170,80,12,TINT)+t(155,205,"Salesforce",16,NAVY,800,"middle")+t(155,228,"records",13,MUTE,500,"middle")
    b+=r(300,170,160,80,12,"#FFF4DB",AMB)+t(380,205,"Vendor cloud",16,NAVY,800,"middle")+t(380,228,"responses",13,MUTE,500,"middle")
    b+=arrow(244,195,296,195,AMB,True)+arrow(296,225,244,225,AMB,True)+t(270,272,"connector + field mapping",13,AMB,700,"middle")
    for i,s in enumerate(["New vendor security review","Sync errors and duplicates","Low scores noticed late"]): b+=t(74,316+i*24,"✕  "+s,14,SOFT,600)
    # right
    b+=r(510,80,450,310,16,W,BLUE,2.5)+t(534,114,"NATIVE (NPS SURVEY CX OS)",13,BLUE,800)+t(534,138,"Everything on the record",16,NAVY,700)
    b+=r(524,160,422,120,14,"#EAF1FF",BLUE)+t(540,182,"Inside your Salesforce org",12,BLUE,800)
    steps=[("Event","sends survey"),("Answer","on record"),("Low score","opens case"),("Dashboard","CX360")]
    for i,(a,c) in enumerate(steps):
        x=536+i*108; b+=r(x,196,78,68,10,W,LINE)+t(x+39,224,a,12.5,NAVY,800,"middle")+t(x+39,244,c,11,MUTE,600,"middle")
        if i<3: b+=arrow(x+82,230,x+104,230,small=True)
    for i,s in enumerate(["Data never leaves Salesforce","No connector to maintain","Every detractor gets an owner"]): b+=t(544,316+i*24,"✓  "+s,14,GRN,700)
    return svg(Wd,H,b,"Comparison: a bolt-on survey tool keeps responses in a vendor cloud synced by a connector; a native app keeps the whole loop inside Salesforce")

def loop():
    Wd,H=1000,580; cx,cy,R=500,322,168
    SER='font-family="IBM Plex Serif, Georgia, serif"'
    def T(x,y,s,size,fill,w=600,a="start",f=F,extra=""): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" {f}{extra}>{s}</text>'
    ICON={
     "svc":'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M4 14h3v5H5.5A1.5 1.5 0 0 1 4 17.5z"/><path d="M20 14h-3v5h1.5a1.5 1.5 0 0 0 1.5-1.5z"/><path d="M17 19c0 1.6-2 2.5-4.5 2.5"/>',
     "srv":'<rect x="5" y="4.5" width="14" height="17" rx="2.5"/><path d="M9.5 3h5v3h-5z"/><path d="M8.8 13.2l2.2 2.2 4.2-4.4"/>',
     "rec":'<ellipse cx="12" cy="6" rx="7" ry="2.8"/><path d="M5 6v12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8V6"/><path d="M5 12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8"/>',
     "low":'<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.6 2H4.4z"/><path d="M10 21a2.2 2.2 0 0 0 4 0"/><path d="M12 8.5v3.5"/><path d="M12 14.6v.1"/>',
     "ai":'<path d="M11 3.5l1.7 4.4 4.4 1.7-4.4 1.7L11 15.7l-1.7-4.4-4.4-1.7 4.4-1.7z"/><path d="M18 14.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
     "re":'<path d="M19.5 10.5A7.8 7.8 0 0 0 5.3 7.6"/><path d="M4.5 3.8v4.4h4.4"/><path d="M4.5 13.5a7.8 7.8 0 0 0 14.2 2.9"/><path d="M19.5 20.2v-4.4h-4.4"/>'}
    nodes=[("svc","Service happens","application, call or visit",0),("srv","Short survey","CSAT or effort, 1 to 3 questions",0),("rec","Answer on the record","case and contact in Salesforce",0),
           ("low","Low score routed","owner and due date, same day",1),("ai","Monthly review","AI groups comments by cause",0),("re","Redesign","then measure again",0)]
    d=('<defs>'
       '<linearGradient id="slBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1640"/><stop offset=".55" stop-color="#0F1F63"/><stop offset="1" stop-color="#002FA7"/></linearGradient>'
       '<radialGradient id="slHalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#3D6BFF" stop-opacity=".55"/><stop offset=".55" stop-color="#2450E6" stop-opacity=".18"/><stop offset="1" stop-color="#002FA7" stop-opacity="0"/></radialGradient>'
       '<radialGradient id="slCore" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#2B57F0"/><stop offset=".6" stop-color="#002FA7"/><stop offset="1" stop-color="#0A1B5C"/></radialGradient>'
       '<radialGradient id="slOrb1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#5B82FF" stop-opacity=".35"/><stop offset="1" stop-color="#5B82FF" stop-opacity="0"/></radialGradient>'
       '<linearGradient id="slRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9FB6FF"/><stop offset=".5" stop-color="#4C74FF"/><stop offset="1" stop-color="#C9D5F2"/></linearGradient>'
       '<linearGradient id="slTile" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B57F0"/><stop offset="1" stop-color="#002FA7"/></linearGradient>'
       '<linearGradient id="slTileR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F58483"/><stop offset="1" stop-color="#D94F4E"/></linearGradient>'
       '<filter id="slGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
       '<filter id="slSoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>'
       '<filter id="slShadow" x="-20%" y="-30%" width="140%" height="180%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#020A2E" flood-opacity=".45"/></filter>'
       '<marker id="slAh" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#C9D5F2"/></marker>'
       '<style>.slMover{}@media (prefers-reduced-motion:reduce){.slMover{display:none}}</style>'
       '</defs>')
    b=f'<rect width="{Wd}" height="{H}" rx="22" fill="url(#slBg)"/>'
    b+=f'<circle cx="880" cy="70" r="220" fill="url(#slOrb1)"/><circle cx="90" cy="540" r="200" fill="url(#slOrb1)"/>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="{R+18}" fill="none" stroke="#FFFFFF" stroke-opacity=".05" stroke-width="1"/><circle cx="{cx}" cy="{cy}" r="{R-34}" fill="none" stroke="#FFFFFF" stroke-opacity=".06" stroke-width="1" stroke-dasharray="2 7"/>'
    b+=T(44,58,"The service measurement loop",28,"#FFFFFF",600,f=SER)+T(44,88,"Ask at the moment of service, route low scores, find the themes, redesign, then measure again.",15,"#C9D5F2",500)
    b+=f'<circle cx="{cx}" cy="{cy}" r="150" fill="url(#slHalo)"/>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#FFFFFF" stroke-opacity=".10" stroke-width="16"/>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="url(#slRing)" stroke-width="4" filter="url(#slGlow)" opacity=".9"/>'
    for i in range(6):
        a=math.radians(-90+i*60+27); a2=math.radians(-90+i*60+33)
        b+=f'<path d="M{cx+R*math.cos(a):.1f} {cy+R*math.sin(a):.1f} A{R} {R} 0 0 1 {cx+R*math.cos(a2):.1f} {cy+R*math.sin(a2):.1f}" fill="none" stroke="#C9D5F2" stroke-width="2" marker-end="url(#slAh)"/>'
    b+=(f'<g class="slMover"><circle r="9" fill="#9FB6FF" filter="url(#slSoft)" opacity=".9"/><circle r="4" fill="#FFFFFF"/>'
        f'<animateMotion dur="9s" repeatCount="indefinite" path="M{cx} {cy-R} A{R} {R} 0 1 1 {cx-0.01} {cy-R}"/></g>')
    for i,(ic,a,c,hot) in enumerate(nodes):
        ang=math.radians(-90+i*60); x=cx+R*math.cos(ang); y=cy+R*math.sin(ang)
        bw,bh=262,76; bx=x-bw/2+(78 if math.cos(ang)>0.3 else -78 if math.cos(ang)<-0.3 else 0); by=y-bh/2
        b+=f'<g filter="url(#slShadow)"><rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="16" fill="#FFFFFF"/></g>'
        b+=f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="16" fill="none" stroke="{"#EB6665" if hot else "#DCE7FF"}" stroke-width="{2 if hot else 1}"/>'
        tx,ty=bx+14,by+14
        if hot: b+=f'<rect x="{tx-3:.1f}" y="{ty-3:.1f}" width="54" height="54" rx="15" fill="#EB6665" opacity=".25" filter="url(#slSoft)"/>'
        b+=f'<rect x="{tx:.1f}" y="{ty:.1f}" width="48" height="48" rx="13" fill="url(#{"slTileR" if hot else "slTile"})"/>'
        b+=f'<rect x="{tx+1:.1f}" y="{ty+1:.1f}" width="46" height="22" rx="12" fill="#FFFFFF" opacity=".12"/>'
        b+=f'<g transform="translate({tx+10:.1f} {ty+10:.1f}) scale(1.17)" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</g>'
        b+=f'<circle cx="{tx+46:.1f}" cy="{ty+2:.1f}" r="10" fill="#0F1A3D" stroke="#FFFFFF" stroke-width="2"/>'+T(f"{tx+46:.1f}",f"{ty+6:.1f}",str(i+1),11,"#FFFFFF",700,"middle")
        b+=T(f"{bx+76:.1f}",f"{by+34:.1f}",a,15.5,"#0F1A3D",700)+T(f"{bx+76:.1f}",f"{by+55:.1f}",c,12.5,"#5A6787",500)
    b+=f'<circle cx="{cx}" cy="{cy}" r="104" fill="#2450E6" opacity=".35" filter="url(#slGlow)"/>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="96" fill="url(#slCore)" stroke="#FFFFFF" stroke-opacity=".35" stroke-width="1.5"/>'
    b+=f'<ellipse cx="{cx-18}" cy="{cy-48}" rx="58" ry="26" fill="#FFFFFF" opacity=".08"/>'
    b+=f'<g transform="translate({cx-11} {cy-62}) scale(.92)" fill="none" stroke="#C9D5F2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON["ai"]}</g>'
    b+=T(cx,cy-12,"Did it work",19,"#FFFFFF",600,"middle",SER)+T(cx,cy+12,"for the people",19,"#FFFFFF",600,"middle",SER)+T(cx,cy+36,"we serve?",19,"#FFFFFF",600,"middle",SER)
    lab="A six-step loop: service happens, a short survey, the answer on the record, low scores routed to an owner, a monthly review where AI groups comments by cause, then redesign and measure again"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wd} {H}" role="img" aria-label="{lab}">{d}{b}</svg>'

def routing():
    Wd,H=1000,380; b=t(40,50,"How every score is routed in Salesforce",22,NAVY,800)
    x0,y0,cw=80,90,76
    for n in range(11):
        c=RED if n<=6 else AMB if n<=8 else GRN; b+=r(x0+n*cw,y0,cw-8,56,10,c,c)+t(x0+n*cw+(cw-8)/2,y0+36,str(n),20,W,800,"middle")
    groups=[(0,6,RED,"Detractor (0-6)","P1 case opens","Owner + due date, same-day call"),(7,8,AMB,"Passive (7-8)","30-day nurture","Check-in task or helpful email"),(9,10,GRN,"Promoter (9-10)","Thank-you + ask","Review, referral or case study")]
    for i,(a,z,c,h,act,d) in enumerate(groups):
        mid=x0+((a+z+1)/2)*cw-4; bx=60+i*300; by=220
        b+=arrow(mid,y0+62,bx+130,by-6,c)
        b+=r(bx,by,260,120,14,W,c,2.5)+t(bx+20,by+32,h,14,c,800)+t(bx+20,by+64,act,20,NAVY,800)+t(bx+20,by+92,d,13,MUTE,500)
    return svg(Wd,H,b,"Score routing: 0 to 6 opens a P1 case with an owner, 7 to 8 starts a 30-day nurture, 9 to 10 gets a thank-you and a review request")

def dashboard():
    Wd,H=1000,500; b=t(40,50,"What a closed-loop dashboard should show",22,NAVY,800)
    kp=[("NPS","+42","▲ 9 this quarter",GRN),("Detractors contacted","96%","target 95%",BLUE),("Median time to contact","1.4 days","target 2 days",NAVY),("Responses","4,812","31% response rate",NAVY)]
    for i,(a,v,c,col) in enumerate(kp):
        x=40+i*232; b+=r(x,80,216,104,14,W)+t(x+18,108,a,13,MUTE,700)+t(x+18,148,v,30,col,800)+t(x+18,172,c,12,MUTE,500)
    b+=r(40,200,440,270,14,W)+t(58,228,"NPS trend, last 8 weeks",14,NAVY,800)
    pts=[38,36,40,39,44,43,47,50]; xs=[70+i*55 for i in range(8)]; ys=[430-(p-30)*8 for p in pts]
    b+=f'<polyline points="{" ".join(f"{x},{y}" for x,y in zip(xs,ys))}" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linejoin="round"/>'
    for x,y in zip(xs,ys): b+=f'<circle cx="{x}" cy="{y}" r="5" fill="{W}" stroke="{BLUE}" stroke-width="3"/>'
    b+=f'<line x1="60" y1="440" x2="460" y2="440" stroke="{LINE}" stroke-width="2"/>'
    b+=r(500,200,460,270,14,W)+t(518,228,"Open detractor cases",14,NAVY,800)
    rows=[("Acme Corp","3","A. Rivera","Today",RED),("Northwind","5","J. Chen","Tomorrow",AMB),("Harbor Health","4","M. Patel","Tomorrow",AMB),("Summit Freight","6","K. Osei","In 2 days",NAVY)]
    b+=t(518,258,"Account",12,MUTE,700)+t(690,258,"Score",12,MUTE,700)+t(760,258,"Owner",12,MUTE,700)+t(880,258,"Due",12,MUTE,700)
    for i,(a,s,o,d,c) in enumerate(rows):
        y=292+i*42; b+=f'<line x1="518" y1="{y-24}" x2="942" y2="{y-24}" stroke="{LINE}"/>'+t(518,y,a,14,NAVY,700)+r(690,y-17,30,24,6,RED,RED)+t(705,y,s,13,W,800,"middle")+t(760,y,o,14,SOFT,600)+t(880,y,d,14,c,700)
    return svg(Wd,H,b,"Dashboard with NPS, share of detractors contacted, median time to contact, responses, an 8-week NPS trend and open detractor cases with owners and due dates")

def flow(title,sub,steps,label,accent_last=True):
    Wd,H=1000,330; b=t(40,50,title,22,NAVY,800)+(t(40,78,sub,15,MUTE,500) if sub else "")
    n=len(steps); gap=40; bw=(920-gap*(n-1))/n
    for i,(a,c,d) in enumerate(steps):
        x=40+i*(bw+gap); last=accent_last and i==n-1
        b+=r(x,110,bw,180,16,"#EAF1FF" if last else W,BLUE if last else LINE,2.5 if last else 1.5)
        b+=tile(x+20,128,STEP_IC[a],i+1)
        b+=t(x+20,196,a,18,NAVY,800)
        for j,line in enumerate(c.split("|")): b+=t(x+20,224+j*21,line,13.5,MUTE,500)
        if d: b+=t(x+bw-18,147,d,14,BLUE,800,"end")
        if i<n-1: b+=arrow(x+bw+6,200,x+bw+gap-4,200,small=True)
    return svg(Wd,H,b,label)

def business_case():
    return flow("From four numbers to a CFO-ready business case","The free ROI calculator at npssurveys.com/roi",
        [("Enter 4 inputs","Accounts, revenue per|account, churn rate,|hours of manual work",""),("See the risk","Revenue at risk each|year and hours spent|on manual follow-up",""),("See payback","How many saved|accounts cover the|plan you pick",""),("Send to your CFO","A one-page business|case, ready to print|or save as PDF","~60 seconds")],
        "Four steps: enter four inputs, see revenue at risk, see payback by plan, send a one-page business case to your CFO")

def partner_tracks():
    Wd,H=1000,416; b=t(40,50,"SalesHub partner program for Salesforce SIs",22,NAVY,800)
    rows=[("REFERRAL PARTNER",[("Register","the opportunity"),("We sell","demo, close, onboard"),("You earn","20% of first year")],LINE,1.5),
          ("IMPLEMENTATION PARTNER",[("Register","deal registration"),("You deliver","keep 100% of services"),("You earn","25% yr 1 + 10% renewals")],BLUE,2.5)]
    for k,(h,st,sc,sw) in enumerate(rows):
        y=80+k*150; b+=r(40,y,920,130,16,"#EAF1FF" if k else W,sc,sw)+t(64,y+30,h,13,BLUE if k else MUTE,800)
        for i,(a,c) in enumerate(st):
            x=64+i*300; last=i==2
            b+=r(x,y+46,250,66,12,BLUE if last else W,BLUE if last else LINE)+t(x+18,y+74,a,16,W if last else NAVY,800)+t(x+18,y+97,c,13.5,"#DCE7FF" if last else MUTE,600)
            if i<2: b+=arrow(x+256,y+79,x+294,y+79,small=True)
    b+=t(40,392,"Example on CX Pro ($8,500/yr): referral $1,700 · implementation $2,125 in year one + $850 per renewal",14,SOFT,600)
    return svg(Wd,H,b,"Partner tracks: referral partners register, SalesHub sells, partner earns 20% of first year; implementation partners register, deliver and keep services revenue, and earn 25% of first year plus 10% of renewals")


def case_close_flow():
    return flow("CSAT on case close: the whole loop in Salesforce","One trigger, one survey per case, every answer on the record",
        [("Case closes","Status moves to a|closed value you|chose",""),("Survey sends","Once, to the case|contact, after a|short delay",""),("They rate it","One CSAT question|and one optional|\"why\" question",""),("Answer saved","On the Case and|Contact, ready for|reports",""),("Owner acts","A low score goes|to an owner who|follows up","")],
        "Five steps: a case closes, the survey sends once to the case contact, the customer rates the interaction, the answer is saved on the Case and Contact, and a low score goes to an owner for follow-up")

def case_close_checklist():
    Wd,H=1000,470; b=t(40,50,"Go-live checklist: CSAT on case close",22,NAVY,800)+t(40,78,"Run it in a sandbox first, then repeat in production",15,MUTE,500)
    cols=[("BEFORE YOU BUILD",["List every status that means closed","Pick the record types and queues in scope","Exclude spam, duplicates and internal cases","Agree who owns a low score, and how fast"]),
          ("TEST IN A SANDBOX",["Close a test case: one survey arrives","Edit the closed case: no second survey","Answer it: the score shows on the Case","Give a low score: the owner is notified"])]
    for k,(h,items) in enumerate(cols):
        x=40+k*470; b+=r(x,104,450,330,16,"#EAF1FF" if k else W,BLUE if k else LINE,2.5 if k else 1.5)+t(x+24,140,h,13,BLUE if k else MUTE,800)
        for i,it in enumerate(items):
            y=176+i*64; b+=r(x+24,y,30,30,7,W,BLUE,2.5)+f'<path d="M{x+31} {y+15} l7 7 l12 -14" fill="none" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'+t(x+70,y+21,it,15.5,NAVY,600)
    return svg(Wd,H,b,"Go-live checklist. Before you build: list closed statuses, pick record types and queues, exclude spam and internal cases, agree who owns a low score. Test in a sandbox: one survey per closed case, no second survey on edit, score shows on the Case, low score notifies the owner")


def detractor_case():
    return flow("Working a detractor (P1) case","The daily routine for service managers and case owners",
        [("Pick it up","Open the P1 case|from your queue|or list view",""),("Read first","Score, comment|and history on|the record",""),("Reach out","Call or email|within one|business day",""),("Fix it","Solve or explain,|and agree the|next step",""),("Close loop","Record what you|did, then close|the case","")],
        "Five steps to work a detractor case: pick it up, read the score and comment on the record, reach out within one business day, fix or explain, record what you did and close the case")

def metric_compare():
    Wd,H=1000,580; b=t(40,50,"NPS, CSAT and CES side by side",22,NAVY,800)+t(40,78,"Three questions, three jobs. Pick the one that matches the moment.",15,MUTE,500)
    cols=[("NPS","Relationship",'"How likely are you to|recommend us to a friend|or colleague?"',"0 to 10","% promoters (9-10)|minus % detractors (0-6)","Loyalty to the whole|relationship","Every 6-12 months, or|after a big milestone"),
          ("CSAT","One interaction",'"How satisfied are you|with how we handled|your request?"',"Often 1 to 5","Satisfied answers (4-5)|÷ all answers, as a %","How one interaction|went","Right after the moment:|a case closes, a deal ends"),
          ("CES","Effort",'"How easy was it to|get what you needed|today?"',"Often 1 to 5 or 1 to 7","Average score, or the|share of easy answers","How much work the|customer had to do","After a task: a form,|a portal step, onboarding")]
    rows=["Question","Scale","Score","Measures","Best moment"]
    for i,(h,sub,q,sc,calc,meas,when) in enumerate(cols):
        x=40+i*312; hi=i==0
        b+=r(x,100,296,450,16,W,BLUE if hi else LINE,2 if hi else 1.5)+r(x,100,296,62,16,NAVY if not hi else BLUE,NAVY if not hi else BLUE)+f'<rect x="{x}" y="140" width="296" height="22" fill="{BLUE if hi else NAVY}"/>'
        b+=t(x+20,140,h,24,W,800)+t(x+276,138,sub.upper(),12,YEL,800,"end")
        y=186
        for lab,val in zip(rows,[q,sc,calc,meas,when]):
            b+=t(x+20,y,lab.upper(),11,BLUE,800)
            ls=val.split("|")
            for j,l in enumerate(ls): b+=t(x+20,y+20+j*18,l,13.5,NAVY if lab!="Question" else SOFT,600)
            y+=20+len(ls)*18+14
    return svg(Wd,H,b,"Comparison of NPS, CSAT and CES: the question each asks, the scale, how the score is calculated, what it measures and the best moment to send it")

def moment_map():
    return flow("One customer, five moments, the right measure for each","Each survey is sent by a Salesforce event and lands on that record",
        [("Deal won","Opportunity is|Closed Won: ask|about buying","CSAT"),("Onboarded","Onboarding is|done: ask how|easy setup was","CES"),("Case closed","Case moves to|closed: ask about|that one request","CSAT"),("Portal task","Form or request|submitted: ask how|easy it was","CES"),("Twice a year","Relationship|check on the|Account","NPS")],
        "Five moments in one customer journey and the measure for each: deal won uses CSAT, onboarding complete uses CES, case closed uses CSAT, a portal task uses CES, and a relationship check twice a year uses NPS")

def resident_311_flow():
    return flow("311 feedback: from closed request to closed loop","One trigger per request, every answer on the case, every low score to the department",
        [("Case closes","The 311 case|moves to a closed|status you chose",""),("Survey sends","Once, to the|resident who|asked for help",""),("They answer","\"Was your request|resolved?\" plus one|\"why\" question",""),("Saved","On the case, by|service type and|district",""),("Follow-up","A \"no\" or low|score opens a|follow-up case","")],
        "Five steps: a 311 request closes, the survey sends once to the resident, the resident says whether it was resolved and why, the answer is saved on the case by service type and district, and a no or low score opens a follow-up case for the owning department")

def city_311_dashboard():
    Wd,H=1000,520; b=t(40,50,"What a 311 feedback dashboard should show",22,NAVY,800)
    kp=[("Residents who say resolved","81%","of all answers",GRN),("Followed up on time","93%","target 95%",BLUE),("Median days to follow up","1.2","target 2 days",NAVY),("Responses","2,140","this quarter",NAVY)]
    for i,(a,v,c,col) in enumerate(kp):
        x=40+i*232; b+=r(x,80,216,104,14,W)+t(x+18,108,a,12.5,MUTE,700)+t(x+18,148,v,30,col,800)+t(x+18,172,c,12,MUTE,500)
    b+=r(40,200,440,290,14,W)+t(58,228,"Resolved, by service type",14,NAVY,800)
    bars=[("Streetlight out",88),("Missed pickup",84),("Graffiti",80),("Pothole",72),("Noise complaint",58)]
    for i,(lab,v) in enumerate(bars):
        y=258+i*44; c=GRN if v>=80 else (AMB if v>=65 else RED)
        b+=t(58,y+17,lab,13.5,SOFT,600)+r(190,y+2,220,20,6,TINT,TINT)+r(190,y+2,round(220*v/100),20,6,c,c)+t(460,y+18,f"{v}%",13,NAVY,800,"end")
    b+=r(500,200,460,290,14,W)+t(518,228,"Open follow-up cases",14,NAVY,800)
    rows=[("Pothole","District 3","Public Works","Today",RED),("Noise complaint","District 1","Code Enforcement","Today",RED),("Missed pickup","District 5","Sanitation","Tomorrow",AMB),("Pothole","District 2","Public Works","In 2 days",NAVY)]
    b+=t(518,258,"Service",12,MUTE,700)+t(660,258,"District",12,MUTE,700)+t(752,258,"Department",12,MUTE,700)+t(942,258,"Due",12,MUTE,700,"end")
    for i,(a,d,o,due,c) in enumerate(rows):
        y=294+i*46; b+=f'<line x1="518" y1="{y-26}" x2="942" y2="{y-26}" stroke="{LINE}"/>'+t(518,y,a,13.5,NAVY,700)+t(660,y,d,13.5,SOFT,600)+t(752,y,o,13.5,SOFT,600)+t(942,y,due,13.5,c,700,"end")
    return svg(Wd,H,b,"311 dashboard: share of residents who say their request was resolved, low scores followed up on time, median days to follow up, responses, resolved rate by service type, and open follow-up cases by district and department with due dates")


def migration_phases():
    return flow("A survey migration project in five phases","What a Salesforce partner delivers, from inventory to a live loop",
        [("Discover","Inventory every|survey, trigger,|owner and report",""),("Export","Survey definitions|and response|history, archived",""),("Rebuild","Surveys, triggers|and field mapping|in a sandbox",""),("Cut over","One survey live,|then the rest;|old tool read-only",""),("Hand over","Owners, follow-up|rules, dashboards|and admin training","")],
        "Five phases of a survey migration project: discover and inventory surveys, export definitions and history, rebuild surveys, triggers and field mapping in a sandbox, cut over one survey then the rest, and hand over owners, follow-up rules, dashboards and admin training")

def sow_scope():
    Wd,H=1000,470; b=t(40,50,"What to write into the statement of work",22,NAVY,800)+t(40,78,"Agree these lines before kickoff so the project has a clear finish",15,MUTE,500)
    cols=[("IN SCOPE",["Inventory of surveys in use","Rebuild of the agreed surveys","Triggers on agreed objects","Field mapping and reports","Low-score follow-up rules"],BLUE,"#EAF1FF",2.5),
          ("CLIENT PROVIDES",["Export from the old tool","A sandbox and admin access","Owner for each survey","Sign-off on each test","Security review contact"],LINE,W,1.5),
          ("OUT OF SCOPE",["Surveys nobody uses","New surveys not on the list","Custom code beyond config","Admin work after handover","Changes after sign-off"],LINE,W,1.5)]
    for k,(h,items,sc,fill,sw) in enumerate(cols):
        x=40+k*313; b+=r(x,104,294,330,16,fill,sc,sw)+t(x+22,140,h,13,BLUE if k==0 else MUTE,800)
        for i,it in enumerate(items):
            y=170+i*52
            if k==2: b+=f'<circle cx="{x+36}" cy="{y+14}" r="12" fill="{W}" stroke="{MUTE}" stroke-width="2"/><path d="M{x+31} {y+9} l10 10 M{x+41} {y+9} l-10 10" stroke="{MUTE}" stroke-width="2.5" stroke-linecap="round"/>'
            else: b+=r(x+22,y,28,28,7,W,BLUE,2.5)+f'<path d="M{x+29} {y+14} l6 7 l11 -13" fill="none" stroke="{GRN if k==0 else BLUE}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
            b+=t(x+62,y+20,it,15,NAVY,600)
    return svg(Wd,H,b,"Statement of work scope. In scope: survey inventory, rebuild of agreed surveys, triggers on agreed objects, field mapping and reports, low-score follow-up rules. Client provides: export from the old tool, a sandbox and admin access, an owner per survey, sign-off on each test, a security review contact. Out of scope: unused surveys, new surveys not on the list, custom code, ongoing admin after handover, changes after sign-off")

def reminder_wizard():
    return flow("Set up a survey with reminders: the five-step wizard","Automation in NPS Survey CX OS, from the Survey Scheduler and Reminders guide",
        [("Basic info","Name it, pick the|object and keep|it active",""),("Survey setup","Survey form, email|template, instant|or scheduled send",""),("Reminders","Limit, Live or|Snapshot mode,|template, schedule",""),("Conditions","Filters that pick|the records, then|preview matches",""),("Review","Check each|section, then|save","")],
        "Five-step wizard: basic info, survey setup, reminders, conditions, review and save")

def reminder_timeline():
    Wd,H=1000,420; b=t(40,50,"How reminders go out: only to people who haven't answered",22,NAVY,800)+t(40,78,"Example with a reminder limit of 2. Each step waits 24 hours for an answer.",15,MUTE,500)
    steps=[("Day 0","Initial survey","Sent when the record|qualifies, instantly|or on a schedule",None),("Day 1+","Reminder 1","Only if no answer|24 hours after|the survey",None),("Day 2+","Reminder 2","Only if still no|answer 24 hours|after Reminder 1",None),("Then","Stop","Limit reached:|no more emails|for this survey","last")]
    n=4; gap=44; bw=(920-gap*(n-1))/n
    for i,(d,h,c,last) in enumerate(steps):
        x=40+i*(bw+gap)
        b+=r(x,108,bw,176,16,"#EAF1FF" if last else W,BLUE if last else LINE,2.5 if last else 1.5)
        b+=t(x+20,140,d.upper(),12,BLUE,800)+t(x+20,172,h,19,NAVY,800)
        for j,l in enumerate(c.split("|")): b+=t(x+20,202+j*21,l,13.5,MUTE,500)
        if i<n-1: b+=arrow(x+bw+6,196,x+bw+gap-4,196,small=True)
    b+=r(40,312,920,72,16,W,GRN,2)+f'<circle cx="78" cy="348" r="16" fill="{GRN}"/>'+f'<path d="M70 348 l6 6 l11 -12" fill="none" stroke="{W}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=t(108,343,"Answered at any point? Reminders stop for that person and that survey.",16,NAVY,700)+t(108,366,"Reminder subjects are numbered automatically, for example \u201cReminder 1 - [your subject]\u201d.",13.5,MUTE,500)
    return svg(Wd,H,b,"Reminder timeline with a limit of 2: initial survey on day 0, reminder 1 only if no answer after 24 hours, reminder 2 only if still no answer 24 hours later, then stop. Any answer stops reminders.")

def reminder_modes():
    Wd,H=1000,430; b=t(40,50,"Live or Snapshot mode: what happens when you change the limit",22,NAVY,800)+t(40,78,"Example: the reminder limit is raised from 1 to 3. Filled dots are the reminders each pending event can get in total.",15,MUTE,500)
    rows=[("Event A","sent when the limit was 1",1),("Event B","sent when the limit was 2",2),("Event C","sent after it became 3",3)]
    for k,(h,sub) in enumerate([("Live mode","Every pending event follows today's limit"),("Snapshot mode","Each event keeps the limit it started with")]):
        x=40+k*470; b+=r(x,104,450,290,16,W,BLUE if k==0 else LINE,2 if k==0 else 1.5)+t(x+24,140,h,19,NAVY,800)+t(x+24,164,sub,14,MUTE,500)
        for i,(e,s2,lim) in enumerate(rows):
            y=206+i*62; b+=t(x+24,y,e,16,NAVY,700)+t(x+24,y+21,s2,13,MUTE,500)
            allowed=3 if k==0 else lim
            for d in range(3):
                cx=x+316+d*38; b+=f'<circle cx="{cx}" cy="{y+4}" r="13" fill="{BLUE if d<allowed else W}" stroke="{BLUE}" stroke-width="2"/>'
    return svg(Wd,H,b,"Live mode versus Snapshot mode after the limit is raised from 1 to 3. Live: events A, B and C can all get up to 3 reminders. Snapshot: event A keeps 1, event B keeps 2, event C gets 3.")

def health_flow():
    return flow("From survey answer to account health on the Account page","How a feedback-based health signal is built in Salesforce",
        [("Answer","A contact scores|you after a case,|a renewal or a QBR",""),("Save","The response is|saved on the|Contact and Account",""),("Roll up","Latest score, trend,|open follow-ups,|time since last reply",""),("Band","Act now, Watch,|Healthy or|Not heard from",""),("Act","The owner sees it|on the Account|before the next call","")],
        "Five steps: a contact answers, the response is saved on the Contact and Account, signals roll up, the account gets a health band, and the owner acts from the Account page")

def health_bands():
    Wd,H=1000,470; b=t(40,50,"Four health bands and the next step for each",22,NAVY,800)+t(40,78,"A starting rule set. Tune the thresholds to your own renewal cycle.",15,MUTE,500)
    bands=[("Act now",RED,"Latest score 0 to 6, or|a low-score follow-up|still open","Owner calls this week.|Start a save play|before renewal."),
           ("Watch",AMB,"Score 7 or 8, or|dropped 2+ points|since last time","Review open cases.|Ask what changed|at the next touch."),
           ("Healthy",GRN,"Score 9 or 10 and|no open follow-ups","Ask for a review,|a reference or|a referral."),
           ("Not heard from",MUTE,"No answer in the|last 180 days","Send a short survey|or book a check-in.|Silence is a risk.")]
    n=4; gap=24; bw=(920-gap*(n-1))/n
    for i,(h,c,rule,act) in enumerate(bands):
        x=40+i*(bw+gap)
        b+=r(x,104,bw,330,16,W,LINE,1.5)+f'<rect x="{x}" y="104" width="{bw}" height="10" rx="5" fill="{c}"/>'
        b+=f'<circle cx="{x+30}" cy="148" r="9" fill="{c}"/>'+t(x+46,154,h,18,NAVY,800)
        b+=t(x+20,196,"RULE",12,BLUE,800)
        for j,l in enumerate(rule.split("|")): b+=t(x+20,222+j*21,l,14,SOFT,500)
        b+=f'<line x1="{x+20}" y1="296" x2="{x+bw-20}" y2="296" stroke="{LINE}" stroke-width="1.5"/>'
        b+=t(x+20,326,"NEXT STEP",12,BLUE,800)
        for j,l in enumerate(act.split("|")): b+=t(x+20,352+j*21,l,14,NAVY,600)
    return svg(Wd,H,b,"Four health bands. Act now: latest score 0 to 6 or an open low-score follow-up; owner calls this week. Watch: score 7 or 8 or a 2-point drop; review cases. Healthy: 9 or 10 with no open follow-ups; ask for a review or referral. Not heard from: no answer in 180 days; send a short survey or book a check-in.")

def cx_panel_routine():
    return flow("Before every customer call: read the Customer Experience panel","A two-minute routine for account managers and customer success",
        [("Open","Open the Account|or Contact record|in Salesforce",""),("Check","Health, weighted|NPS, renewal date|and trajectory",""),("Read","The AI summary|of what this|customer said",""),("Act","Pick a next best|action: win back,|case review, save","")],
        "Four steps before a customer call: open the Account or Contact, check health, weighted NPS, renewal date and trajectory, read the AI summary, then pick a next best action")

def win_loss_flow():
    return flow("Win-loss feedback in Salesforce: from closed deal to next step","One survey per closed Opportunity, answered while the decision is fresh",
        [("Deal closes","Stage moves to|Closed Won or|Closed Lost",""),("Survey sends","To the buyer contact|on the Opportunity,|after a short wait",""),("Buyer answers","Why they chose,|or didn't, in|their own words",""),("Saved on deal","On the Opportunity,|Account and Contact|for reports",""),("Team acts","Lost: review with|sales. Won: hand|off to onboarding","")],
        "Five steps: the Opportunity closes won or lost, the survey goes to the buyer contact after a short wait, the buyer answers, the answer is saved on the Opportunity, Account and Contact, and the team acts on it")

def win_loss_questions():
    Wd,H=1000,500; b=t(40,50,"Two short surveys: one for wins, one for losses",22,NAVY,800)+t(40,78,"Five questions or fewer. One rating, then let the buyer explain.",15,MUTE,500)
    cols=[("CLOSED WON",GRN,["How easy was it to buy from us? (1 to 5)","What made you choose us?","What almost stopped you?","Who else did you consider?","What should onboarding get right first?"]),
          ("CLOSED LOST",RED,["How well did we understand your needs? (1 to 5)","Main reason you chose another option?","Who did you choose, if you can share?","What could we have done differently?","May we check back in six months?"])]
    for k,(h,c,items) in enumerate(cols):
        x=40+k*470; b+=r(x,104,450,360,16,W,LINE,1.5)+f'<rect x="{x}" y="104" width="450" height="10" rx="5" fill="{c}"/>'+t(x+24,150,h,14,NAVY,800)
        for i,it in enumerate(items):
            y=186+i*54; b+=f'<circle cx="{x+38}" cy="{y+10}" r="13" fill="{NAVY}"/>'+t(x+38,y+15,str(i+1),13,W,800,"middle")+t(x+64,y+16,it,15,NAVY,600)
    return svg(Wd,H,b,"Two short surveys. Closed won: ease of buying, why they chose us, what almost stopped them, who else they considered, what onboarding should get right. Closed lost: how well we understood their needs, main reason for the other choice, who they chose, what we could have done differently, permission to check back in six months.")

def static_vs_automation():
    Wd,H=1000,500; b=t(40,50,"Static survey or Automation Command Center?",22,NAVY,800)+t(40,78,"Both send surveys from Salesforce records. Pick by what the workflow needs.",15,MUTE,500)
    cols=[("STATIC SURVEY",["One predefined survey (CSAT or VOC)","Sends when one Salesforce condition is met","Set up in Salesforce Custom Settings","Case, Contact or Opportunity context","Best for: CSAT on case close, VOC on a won deal"],W,LINE),
          ("AUTOMATION COMMAND CENTER",["Any survey you build in Survey Builder","Conditions built in a guided wizard","Instant Send or Scheduled Send","Reminders: limit, mode, template, schedule","Best for: QBRs, events, trainings, recurring sends"],"#EAF1FF",BLUE)]
    for k,(h,items,fill,st) in enumerate(cols):
        x=40+k*470; b+=r(x,104,450,360,16,fill,st,2.5 if k else 1.5)+t(x+24,144,h,14,BLUE if k else MUTE,800)
        for i,it in enumerate(items):
            y=180+i*56; last=i==len(items)-1
            b+=f'<circle cx="{x+34}" cy="{y+10}" r="5" fill="{BLUE if k else NAVY}"/>'+t(x+50,y+16,it,15,NAVY,800 if last else 600)
    return svg(Wd,H,b,"Static survey: one predefined CSAT or VOC survey, sent when one Salesforce condition is met, set up in Custom Settings, for Case, Contact or Opportunity. Automation Command Center: any survey, conditions in a guided wizard, instant or scheduled send, and reminders. Best for recurring and event-based sends.")

def switch_week():
    return flow("Choosing a GetFeedback replacement in one working week","Export first, then test each finalist on one real survey and one low score",
        [("Export","Download surveys,|responses and|mappings","DAY 1"),("Shortlist","Score options on|seven questions,|keep two","DAY 1"),("Rebuild","One live survey|per finalist,|in a sandbox","DAY 2-3"),("Test the loop","Send a test low|score and watch|what happens","DAY 4"),("Decide","Pick, plan the|cutover, import|your history","DAY 5")],
        "Five days: export your data, shortlist two options with seven questions, rebuild one survey per finalist in a sandbox, test what happens after a low score, then decide and plan the cutover")

def switch_scorecard():
    Wd,H=1000,600; b=t(40,50,"Seven questions to ask any replacement",22,NAVY,800)+t(40,78,"Ask every vendor the same questions, and ask to see the answer working in a sandbox.",15,MUTE,500)
    rows=[("Where does response data live?","In your Salesforce org, or in another vendor's database"),
          ("Where does each answer land?","On the Case, Account, Opportunity or Contact your team uses"),
          ("What happens after a low score?","An owner, a due date, and a status you can report on"),
          ("What triggers a send?","Salesforce events and conditions, without custom code"),
          ("Can you bring your history?","So your trend line keeps going instead of restarting"),
          ("What will security review?","New data stores, user access, and where data leaves the org"),
          ("What does a year cost?","Per org, per seat or per response, and what is included")]
    b+=r(40,100,920,470,16,W,LINE,1.5)
    for i,(q,why) in enumerate(rows):
        y=124+i*64
        if i: b+=f'<line x1="64" y1="{y-12}" x2="936" y2="{y-12}" stroke="{LINE}" stroke-width="1"/>'
        b+=f'<circle cx="82" cy="{y+16}" r="16" fill="{BLUE}"/>'+t(82,y+21,str(i+1),15,W,800,"middle")
        b+=t(114,y+14,q,17,NAVY,700)+t(114,y+38,why,14.5,MUTE,500)
    return svg(Wd,H,b,"Seven questions: where response data lives, where each answer lands, what happens after a low score, what triggers a send, whether you can bring your history, what security will review, and what a year costs.")

def loop_board_routine():
    return flow("Working a loop on the Close the Loop board","Every unhappy answer opens a loop with an owner and a due time",
        [("Pick it up","Filter the board|to Past due or|Mine","OPEN"),("Read first","Open the card:|comment, score,|time waiting",""),("Reach out","Call or email,|then click|Log outreach","IN PROGRESS"),("Close loop","Write what you|did, then click|Close The Loop","CLOSED")],
        "Four steps on the Close the Loop board: pick up an open loop, read the card, reach out and log outreach so it moves to in progress, then write what you did and close the loop")


def detractor_journey():
    return flow("Detractor recovery: what runs after a score of 0 to 6","The journey starts the moment the answer is saved in Salesforce",
        [("Score 0 to 6","An NPS answer|of 6 or less|arrives","NPS"),("High case","A high-priority|case opens with|an owner",""),("Team alert","The team is|alerted, so no|one waits",""),("Recovery email","A recovery email|goes to the|customer",""),("Tagged","The contact is|marked as a|detractor","")],
        "Detractor recovery journey in five steps: an NPS answer of 6 or less arrives, a high-priority case opens with an owner, the team is alerted, a recovery email goes to the customer, and the contact is marked as a detractor")

def promoter_journey():
    return flow("Promoter thank-you and referral: turn a 9 or 10 into a next step","Two emails, one week apart, so the ask never comes before the thanks",
        [("Score 9 or 10","An NPS answer|of 9 or 10|arrives","NPS"),("Advocate","The contact is|marked as an|advocate",""),("Thank-you","A thank-you|email goes out|right away",""),("Wait 7 days","The journey|waits one|week",""),("Referral ask","A referral|request email|follows","")],
        "Promoter thank-you and referral journey in five steps: an NPS answer of 9 or 10 arrives, the contact is marked as an advocate, a thank-you email goes out, the journey waits seven days, and a referral request email follows")

def dashboard_review():
    return flow("A five-minute review of the NPS Dashboard","Work top to bottom, then open Survey Response Analytics for detail",
        [("Set filters","Time period,|account, contact|or survey form",""),("Read the score","NPS with|promoter, passive|and detractor mix",""),("Response rate","How many|surveyed contacts|answered",""),("Comments","Read detractor|comments first,|then passives",""),("Loop status","Check the|follow-up cases|are moving","")],
        "Five steps to review the NPS Dashboard: set the filters, read the score and the promoter, passive and detractor mix, check the contact response rate, read detractor comments, and check close-the-loop follow-up status")

FIGS={"detractor-journey":detractor_journey,"promoter-journey":promoter_journey,"dashboard-review":dashboard_review,"loop-board-routine":loop_board_routine,"switch-week":switch_week,"switch-scorecard":switch_scorecard,"win-loss-flow":win_loss_flow,"win-loss-questions":win_loss_questions,"static-vs-automation":static_vs_automation,"cx-panel-routine":cx_panel_routine,"health-flow":health_flow,"health-bands":health_bands,"migration-phases":migration_phases,"sow-scope":sow_scope,"resident-311-flow":resident_311_flow,"city-311-dashboard":city_311_dashboard,"metric-compare":metric_compare,"moment-map":moment_map,"detractor-case":detractor_case,"case-close-flow":case_close_flow,"case-close-checklist":case_close_checklist,"business-case-flow":business_case,"partner-tracks":partner_tracks,"switch-timeline":timeline,"native-vs-boltOn":architecture,"service-loop":loop,"score-routing":routing,"closed-loop-dashboard":dashboard,"reminder-wizard":reminder_wizard,"reminder-timeline":reminder_timeline,"reminder-modes":reminder_modes}
if __name__=="__main__":
    for k,f in FIGS.items(): open(os.path.join(OUT,k+".svg"),"w").write(f()); print(k)
