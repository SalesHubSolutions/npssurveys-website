"""Brand SVG figures for Insights posts. Run: python3 tools/figures.py  (writes content/figures/*.svg)
Embed in a post with {{FIG:name|Caption text}}."""
import os, math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(ROOT,"content/figures"); os.makedirs(OUT,exist_ok=True)
NAVY="#0F1A3D"; BLUE="#002FA7"; DEEP="#002FA7"; SKY="#DCE7FF"; TINT="#F4F7FF"; LINE="#DCE4F7"; MUTE="#5E6B98"; SOFT="#3B4877"
RED="#EB6665"; AMB="#E9A52B"; GRN="#267A72"; YEL="#C9D5F2"; W="#FFFFFF"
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
 "Conditions":"filter","Review":"done","Answer":"chat","Save":"db","Roll up":"bars","Band":"gauge","Act":"bolt","Open":"window","Check":"gauge","Read":"ai","Deal closes":"trophy","Buyer answers":"chat","Saved on deal":"db","Team acts":"team"}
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
    Wd,H=1000,552; Hy=H-26
    SER='font-family="IBM Plex Serif, Georgia, serif"'
    def T(x,y,s,size,fill,w=600,a="start",f=F,extra=""): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" {f}{extra}>{s}</text>'
    ICON={
     "svc":'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M4 14h3v5H5.5A1.5 1.5 0 0 1 4 17.5z"/><path d="M20 14h-3v5h1.5a1.5 1.5 0 0 0 1.5-1.5z"/><path d="M17 19c0 1.6-2 2.5-4.5 2.5"/>',
     "srv":'<rect x="5" y="4.5" width="14" height="17" rx="2.5"/><path d="M9.5 3h5v3h-5z"/><path d="M8.8 13.2l2.2 2.2 4.2-4.4"/>',
     "rec":'<ellipse cx="12" cy="6" rx="7" ry="2.8"/><path d="M5 6v12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8V6"/><path d="M5 12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8"/>',
     "low":'<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.6 2H4.4z"/><path d="M10 21a2.2 2.2 0 0 0 4 0"/><path d="M12 8.5v3.5"/><path d="M12 14.6v.1"/>',
     "ai":'<path d="M11 3.5l1.7 4.4 4.4 1.7-4.4 1.7L11 15.7l-1.7-4.4-4.4-1.7 4.4-1.7z"/><path d="M18 14.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
     "re":'<path d="M19.5 10.5A7.8 7.8 0 0 0 5.3 7.6"/><path d="M4.5 3.8v4.4h4.4"/><path d="M4.5 13.5a7.8 7.8 0 0 0 14.2 2.9"/><path d="M19.5 20.2v-4.4h-4.4"/>'}
    # clockwise: 1,2,3 across the top (left to right), 4,5,6 across the bottom (right to left)
    BW,BH=268,112; XS=[46,366,686]; YT,YB=128,388
    nodes=[("svc","Service happens","application,|call or visit",0,XS[0],YT),("srv","Short survey","CSAT or effort,|1 to 3 questions",0,XS[1],YT),("rec","Answer on the record","case and contact|in Salesforce",0,XS[2],YT),
           ("low","Low score routed","owner and due date,|same day",1,XS[2],YB),("ai","Monthly review","AI groups|comments by cause",0,XS[1],YB),("re","Redesign","then measure|again",0,XS[0],YB)]
    d=('<defs>'
       '<linearGradient id="slBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1640"/><stop offset=".55" stop-color="#0F1F63"/><stop offset="1" stop-color="#002FA7"/></linearGradient>'
       '<radialGradient id="slCore" cx=".38" cy=".32" r=".9"><stop offset="0" stop-color="#2B57F0"/><stop offset=".6" stop-color="#002FA7"/><stop offset="1" stop-color="#0A1B5C"/></radialGradient>'
       '<radialGradient id="slOrb1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#5B82FF" stop-opacity=".35"/><stop offset="1" stop-color="#5B82FF" stop-opacity="0"/></radialGradient>'
       '<linearGradient id="slRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9FB6FF"/><stop offset=".5" stop-color="#4C74FF"/><stop offset="1" stop-color="#C9D5F2"/></linearGradient>'
       '<linearGradient id="slTile" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2B57F0"/><stop offset="1" stop-color="#002FA7"/></linearGradient>'
       '<linearGradient id="slTileR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F58483"/><stop offset="1" stop-color="#D94F4E"/></linearGradient>'
       '<filter id="slGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
       '<filter id="slSoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>'
       '<filter id="slShadow" x="-20%" y="-30%" width="140%" height="190%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#020A2E" flood-opacity=".45"/></filter>'
       '<marker id="slAh" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#E4ECFF"/></marker>'
       '<style>.slMover{}@media (prefers-reduced-motion:reduce){.slMover{display:none}}</style>'
       '</defs>')
    b=f'<rect width="{Wd}" height="{H}" rx="22" fill="url(#slBg)"/>'
    b+='<circle cx="900" cy="60" r="230" fill="url(#slOrb1)"/><circle cx="80" cy="560" r="210" fill="url(#slOrb1)"/>'
    b+=T(44,58,"The service measurement loop",28,"#FFFFFF",600,f=SER)+T(44,88,"Ask at the moment of service, route low scores, find the themes, redesign, then measure again.",15,"#C9D5F2",500)
    LOGO='<g transform="translate(812 28) scale(0.36)">'+'<g transform="translate(12 12) scale(1.0)"><path d="M31.07 77.03 A33 33 0 1 1 68.93 77.03" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round"/><circle cx="50" cy="83" r="7.5" fill="#FFFFFF"/></g><path fill="#FFFFFF" d="M131.0322265625 64.0H138.0400390625V48.6142578125C138.0400390625 46.6376953125 137.837890625 43.0439453125 137.5908203125 39.0009765625C139.6572265625 43.1787109375 140.892578125 45.626953125 142.7568359375 48.63671875L152.3701171875 64.0H160.029296875V30.533203125H153.021484375V46.5927734375C153.021484375 48.7939453125 153.201171875 52.3876953125 153.4482421875 55.6669921875C151.98828125 52.185546875 150.5732421875 49.6474609375 149.248046875 47.46875L138.6689453125 30.533203125H131.0322265625ZM165.54175 64.0H172.3923359375V53.0615234375H178.434328125C186.1384296875 53.0615234375 190.563234375 48.45703125 190.563234375 41.8310546875C190.563234375 35.25 186.2058125 30.533203125 178.5915546875 30.533203125H165.54175ZM172.3923359375 47.5361328125V36.193359375H177.31128125C181.5114765625 36.193359375 183.4880390625 38.4619140625 183.4880390625 41.8310546875C183.4880390625 45.2001953125 181.5114765625 47.5361328125 177.3337421875 47.5361328125ZM207.05908593750002 64.494140625C215.18994531250002 64.494140625 219.97412500000002 60.5634765625 219.97412500000002 54.4765625C219.97412500000002 48.861328125 215.61670312500002 45.986328125 209.97900781250002 44.68359375L206.94678125000002 43.9423828125C204.11670312500002 43.2685546875 201.60107812500002 42.212890625 201.60107812500002 39.7197265625C201.60107812500002 37.4736328125 203.57764062500002 35.8564453125 207.08154687500002 35.8564453125C210.51807031250002 35.8564453125 212.65185937500002 37.40625 212.89892968750002 40.0791015625H219.52490625000002C219.41260156250002 34.1943359375 214.56103906250002 30.083984375 207.14892968750002 30.083984375C199.87158593750002 30.083984375 194.57080468750002 34.126953125 194.57080468750002 40.1689453125C194.57080468750002 45.04296875 197.96240625000002 47.8955078125 203.62256250000002 49.265625L207.30615625000002 50.1865234375C210.94482812500002 51.0849609375 213.07861718750002 52.140625 213.07861718750002 54.431640625C213.07861718750002 56.9697265625 210.65283593750002 58.69921875 206.99170312500002 58.69921875C203.28564843750002 58.69921875 200.56787500000002 57.0146484375 200.34326562500002 53.623046875H193.67236718750002C193.87451562500002 60.7431640625 199.01807031250002 64.494140625 207.05908593750002 64.494140625ZM246.96875781250003 64.494140625C255.09961718750003 64.494140625 259.88379687500003 60.5634765625 259.88379687500003 54.4765625C259.88379687500003 48.861328125 255.52637500000003 45.986328125 249.88867968750003 44.68359375L246.85645312500003 43.9423828125C244.02637500000003 43.2685546875 241.51075000000003 42.212890625 241.51075000000003 39.7197265625C241.51075000000003 37.4736328125 243.48731250000003 35.8564453125 246.99121875000003 35.8564453125C250.42774218750003 35.8564453125 252.56153125000003 37.40625 252.80860156250003 40.0791015625H259.43457812500003C259.32227343750003 34.1943359375 254.47071093750003 30.083984375 247.05860156250003 30.083984375C239.78125781250003 30.083984375 234.48047656250003 34.126953125 234.48047656250003 40.1689453125C234.48047656250003 45.04296875 237.87207812500003 47.8955078125 243.53223437500003 49.265625L247.21582812500003 50.1865234375C250.85450000000003 51.0849609375 252.98828906250003 52.140625 252.98828906250003 54.431640625C252.98828906250003 56.9697265625 250.56250781250003 58.69921875 246.90137500000003 58.69921875C243.19532031250003 58.69921875 240.47754687500003 57.0146484375 240.25293750000003 53.623046875H233.58203906250003C233.78418750000003 60.7431640625 238.92774218750003 64.494140625 246.96875781250003 64.494140625ZM272.7634375 64.314453125C276.581796875 64.314453125 279.14234375 62.337890625 280.5573828125 58.7890625L280.6472265625 64.0H287.0261328125V38.888671875H280.265390625V53.4208984375C280.265390625 56.7451171875 278.24390625 58.6767578125 275.3913671875 58.6767578125C272.5612890625 58.6767578125 270.8542578125 56.8125 270.8542578125 53.6904296875V38.888671875H264.1159765625V54.8583984375C264.1159765625 60.7431640625 267.5525 64.314453125 272.7634375 64.314453125ZM292.201671875 64.0H298.939953125V49.71484375C298.939953125 46.5927734375 301.2085078125 44.458984375 304.3081171875 44.458984375C305.2963984375 44.458984375 306.62159375 44.6162109375 307.2280390625 44.7958984375V38.7763671875C306.62159375 38.6416015625 305.7456171875 38.5517578125 305.049328125 38.5517578125C302.21925 38.5517578125 299.9057734375 40.1689453125 298.984875 43.2685546875H298.71534375V38.888671875H292.201671875ZM318.17603906249997 64.0H325.83521874999997L335.11158593749997 38.888671875H328.03639062499997L323.85865624999997 51.916015625C323.16236718749997 54.1845703125 322.62330468749997 56.4306640625 322.10670312499997 58.7666015625C321.56764062499997 56.4306640625 321.00611718749997 54.162109375 320.30982812499997 51.916015625L316.08717187499997 38.888671875H308.92213281249997ZM348.64259374999995 64.494140625C354.48243749999995 64.494140625 358.48048437499995 61.7763671875 359.71583593749995 57.5986328125L353.60646093749995 56.453125C352.88771093749995 58.384765625 351.11329687499995 59.41796875 348.75489843749995 59.41796875C345.36329687499995 59.41796875 343.07228124999995 57.306640625 342.91505468749995 53.1962890625H360.09767187499995V51.3095703125C360.09767187499995 42.7294921875 354.86427343749995 38.57421875 348.30567968749995 38.57421875C340.96095312499995 38.57421875 336.24415624999995 43.830078125 336.24415624999995 51.5791015625C336.24415624999995 59.5078125 340.96095312499995 64.494140625 348.64259374999995 64.494140625ZM342.95997656249995 48.9736328125C343.22950781249995 45.8740234375 345.16114843749995 43.650390625 348.37306249999995 43.650390625C351.49513281249995 43.650390625 353.26954687499995 45.6943359375 353.60646093749995 48.9736328125ZM363.1394218749999 72.89453125C364.1052421874999 73.2763671875 365.7673515624999 73.568359375 367.5417656249999 73.568359375C372.5730156249999 73.568359375 375.2234062499999 71.0302734375 376.7507499999999 66.96484375L387.4196953124999 38.888671875H380.3444999999999L375.9421562499999 51.916015625C375.2234062499999 54.072265625 374.6394218749999 56.228515625 374.1228203124999 58.474609375C373.6511406249999 56.2509765625 373.2019218749999 54.0947265625 372.5280937499999 51.916015625L368.3054374999999 38.888671875H361.1403984374999L370.5739921874999 64.0673828125L370.3943046874999 65.4150390625C370.1023124999999 67.9306640625 368.2380546874999 68.76171875 365.5202812499999 68.0205078125L364.6892265624999 67.818359375Z"/><path fill="#C9D5F2" d="M138.421875 96.21484375C141.9560546875 96.21484375 144.5341796875 93.98046875 145.0283203125 90.8115234375H142.5576171875C142.1494140625 92.8525390625 140.44140625 93.98046875 138.443359375 93.98046875C135.7041015625 93.98046875 133.6416015625 91.896484375 133.6416015625 88.0078125C133.6416015625 84.140625 135.693359375 82.013671875 138.443359375 82.013671875C140.44140625 82.013671875 142.1494140625 83.130859375 142.5576171875 85.171875H145.017578125C144.48046875 81.77734375 141.794921875 79.779296875 138.421875 79.779296875C134.275390625 79.779296875 131.2138671875 82.873046875 131.2138671875 88.0078125C131.2138671875 93.12109375 134.2646484375 96.21484375 138.421875 96.21484375ZM146.54296875 96.0H149.357421875L152.0 92.17578125C152.8056640625 91.0048828125 153.181640625 90.392578125 153.6650390625 89.46875C154.1591796875 90.4140625 154.513671875 91.015625 155.30859375 92.17578125L157.9189453125 96.0H160.7763671875L155.1044921875 87.728515625L160.421875 79.994140625H157.6396484375L155.48046875 83.15234375C154.599609375 84.4521484375 154.2021484375 85.171875 153.6865234375 86.181640625C153.1708984375 85.1611328125 152.794921875 84.462890625 151.9140625 83.15234375L149.7978515625 79.994140625H146.951171875L152.279296875 87.8037109375ZM175.67578125 96.21484375C179.822265625 96.21484375 182.8837890625 93.12109375 182.8837890625 88.0078125C182.8837890625 82.873046875 179.822265625 79.779296875 175.67578125 79.779296875C171.5185546875 79.779296875 168.4462890625 82.873046875 168.4462890625 88.0078125C168.4462890625 93.12109375 171.5185546875 96.21484375 175.67578125 96.21484375ZM175.67578125 93.98046875C172.92578125 93.98046875 170.8740234375 91.875 170.8740234375 88.0078125C170.8740234375 84.1298828125 172.92578125 82.013671875 175.67578125 82.013671875C178.404296875 82.013671875 180.4560546875 84.119140625 180.4560546875 88.0078125C180.4560546875 91.875 178.404296875 93.98046875 175.67578125 93.98046875ZM191.2412109375 96.2685546875C195.0009765625 96.2685546875 197.1708984375 94.2919921875 197.1708984375 91.57421875C197.1708984375 88.6845703125 194.603515625 87.5888671875 192.5625 87.0625L191.0048828125 86.654296875C189.7802734375 86.33203125 188.1259765625 85.7626953125 188.1259765625 84.248046875C188.1259765625 82.89453125 189.3505859375 81.90625 191.294921875 81.90625C193.1103515625 81.90625 194.41015625 82.744140625 194.5712890625 84.205078125H196.9560546875C196.880859375 81.6591796875 194.6357421875 79.779296875 191.3486328125 79.779296875C188.1259765625 79.779296875 185.6767578125 81.6162109375 185.6767578125 84.3876953125C185.6767578125 86.5791015625 187.2236328125 87.921875 189.8447265625 88.6201171875L191.7138671875 89.1357421875C193.4326171875 89.59765625 194.75390625 90.1455078125 194.75390625 91.5419921875C194.75390625 93.0888671875 193.2607421875 94.1201171875 191.23046875 94.1201171875C189.3828125 94.1201171875 187.8359375 93.3037109375 187.6962890625 91.552734375H185.236328125C185.38671875 94.474609375 187.642578125 96.2685546875 191.2412109375 96.2685546875ZM211.7265625 96.236328125C214.6484375 96.236328125 216.7431640625 93.9052734375 216.7431640625 90.02734375C216.7431640625 86.1171875 214.60546875 83.83984375 211.7265625 83.83984375C209.4814453125 83.83984375 208.67578125 85.2041015625 208.2568359375 85.9453125H208.1279296875V79.994140625H205.7646484375V96.0H208.0634765625V94.1201171875H208.2568359375C208.67578125 94.8828125 209.5458984375 96.236328125 211.7265625 96.236328125ZM211.2001953125 94.2275390625C209.2021484375 94.2275390625 208.0849609375 92.5087890625 208.0849609375 90.005859375C208.0849609375 87.513671875 209.169921875 85.8486328125 211.2001953125 85.8486328125C213.2841796875 85.8486328125 214.326171875 87.642578125 214.326171875 90.005859375C214.326171875 92.390625 213.251953125 94.2275390625 211.2001953125 94.2275390625ZM218.7841796875 100.318359375C219.07421875 100.447265625 219.697265625 100.576171875 220.4384765625 100.576171875C222.3720703125 100.576171875 223.564453125 99.587890625 224.294921875 97.6650390625L229.515625 83.990234375H226.98046875L224.5634765625 90.8115234375C224.1875 91.853515625 223.9189453125 92.8955078125 223.650390625 93.9267578125C223.392578125 92.8955078125 223.1455078125 91.8642578125 222.7802734375 90.8115234375L220.40625 83.990234375H217.849609375L222.4150390625 96.0537109375L222.1572265625 96.9345703125C221.716796875 98.4814453125 220.857421875 98.7822265625 219.6328125 98.4599609375L219.3642578125 98.3955078125ZM243.0185546875 96.2685546875C246.7783203125 96.2685546875 248.9482421875 94.2919921875 248.9482421875 91.57421875C248.9482421875 88.6845703125 246.380859375 87.5888671875 244.33984375 87.0625L242.7822265625 86.654296875C241.5576171875 86.33203125 239.9033203125 85.7626953125 239.9033203125 84.248046875C239.9033203125 82.89453125 241.1279296875 81.90625 243.072265625 81.90625C244.8876953125 81.90625 246.1875 82.744140625 246.3486328125 84.205078125H248.7333984375C248.658203125 81.6591796875 246.4130859375 79.779296875 243.1259765625 79.779296875C239.9033203125 79.779296875 237.4541015625 81.6162109375 237.4541015625 84.3876953125C237.4541015625 86.5791015625 239.0009765625 87.921875 241.6220703125 88.6201171875L243.4912109375 89.1357421875C245.2099609375 89.59765625 246.53125 90.1455078125 246.53125 91.5419921875C246.53125 93.0888671875 245.0380859375 94.1201171875 243.0078125 94.1201171875C241.16015625 94.1201171875 239.61328125 93.3037109375 239.4736328125 91.552734375H237.013671875C237.1640625 94.474609375 239.419921875 96.2685546875 243.0185546875 96.2685546875ZM255.0390625 96.2685546875C256.9833984375 96.2685546875 258.1220703125 95.291015625 258.583984375 94.3564453125H258.7021484375V96.0H260.990234375V88.029296875C260.990234375 84.5595703125 258.2294921875 83.83984375 256.2958984375 83.83984375C254.158203125 83.83984375 252.138671875 84.677734375 251.322265625 86.826171875L253.5458984375 87.40625C253.87890625 86.58984375 254.759765625 85.7626953125 256.328125 85.7626953125C257.83203125 85.7626953125 258.626953125 86.5361328125 258.626953125 87.8681640625V87.9326171875C258.626953125 88.78125 257.7138671875 88.7705078125 255.59765625 89.017578125C253.3310546875 89.275390625 250.978515625 89.876953125 250.978515625 92.60546875C250.978515625 94.96875 252.7509765625 96.2685546875 255.0390625 96.2685546875ZM255.5654296875 94.3671875C254.244140625 94.3671875 253.298828125 93.7763671875 253.298828125 92.6376953125C253.298828125 91.40234375 254.39453125 90.951171875 255.7265625 90.7685546875C256.45703125 90.671875 258.283203125 90.478515625 258.6376953125 90.134765625V91.6708984375C258.6376953125 93.078125 257.48828125 94.3671875 255.5654296875 94.3671875ZM266.533203125 79.994140625H264.169921875V96.0H266.533203125ZM274.890625 96.2470703125C277.4580078125 96.2470703125 279.294921875 94.990234375 279.8642578125 93.12109375L277.640625 92.5947265625C277.2216796875 93.7119140625 276.2333984375 94.2919921875 274.912109375 94.2919921875C272.9462890625 94.2919921875 271.6142578125 93.03515625 271.5283203125 90.71484375H280.046875V89.876953125C280.046875 85.5478515625 277.42578125 83.83984375 274.6865234375 83.83984375C271.32421875 83.83984375 269.154296875 86.3857421875 269.154296875 90.0810546875C269.154296875 93.80859375 271.345703125 96.2470703125 274.890625 96.2470703125ZM271.5390625 88.953125C271.66796875 87.2236328125 272.806640625 85.794921875 274.697265625 85.794921875C276.5126953125 85.794921875 277.533203125 87.0625 277.705078125 88.953125ZM286.943359375 96.2470703125C289.8759765625 96.2470703125 291.8955078125 94.7001953125 291.8955078125 92.5087890625C291.8955078125 90.84375 290.8427734375 89.76953125 288.619140625 89.2646484375L286.685546875 88.8349609375C285.3642578125 88.5341796875 284.8271484375 88.0615234375 284.8271484375 87.2666015625C284.8271484375 86.3642578125 285.8154296875 85.708984375 287.115234375 85.708984375C288.533203125 85.708984375 289.2099609375 86.4609375 289.521484375 87.298828125L291.6376953125 86.8369140625C291.1220703125 85.0537109375 289.693359375 83.83984375 287.09375 83.83984375C284.3759765625 83.83984375 282.4423828125 85.2685546875 282.4423828125 87.4169921875C282.4423828125 89.1357421875 283.5166015625 90.2314453125 285.7509765625 90.736328125L287.7705078125 91.1982421875C288.9091796875 91.4560546875 289.45703125 91.9501953125 289.45703125 92.712890625C289.45703125 93.6044921875 288.490234375 94.3349609375 286.96484375 94.3349609375C285.568359375 94.3349609375 284.6552734375 93.7548828125 284.322265625 92.498046875L282.0986328125 92.9599609375C282.5283203125 95.0869140625 284.3330078125 96.2470703125 286.943359375 96.2470703125ZM294.6669921875 96.0H297.1162109375V88.8671875H305.0439453125V96.0H307.50390625V79.994140625H305.0439453125V86.76171875H297.1162109375V79.994140625H294.6669921875ZM314.958984375 96.150390625C316.61328125 96.150390625 317.90234375 95.4091796875 318.654296875 93.6689453125L318.6650390625 96.0H320.931640625V83.990234375H318.5576171875V91.1015625C318.5576171875 93.0029296875 317.365234375 94.087890625 315.7646484375 94.087890625C314.1962890625 94.087890625 313.2294921875 93.056640625 313.2294921875 91.3271484375V83.990234375H310.8662109375V91.6171875C310.8662109375 94.58203125 312.509765625 96.150390625 314.958984375 96.150390625ZM330.0625 96.236328125C332.984375 96.236328125 335.0791015625 93.9052734375 335.0791015625 90.02734375C335.0791015625 86.1171875 332.94140625 83.83984375 330.0625 83.83984375C327.8173828125 83.83984375 327.01171875 85.2041015625 326.5927734375 85.9453125H326.4638671875V79.994140625H324.1005859375V96.0H326.3994140625V94.1201171875H326.5927734375C327.01171875 94.8828125 327.8818359375 96.236328125 330.0625 96.236328125ZM329.5361328125 94.2275390625C327.5380859375 94.2275390625 326.4208984375 92.5087890625 326.4208984375 90.005859375C326.4208984375 87.513671875 327.505859375 85.8486328125 329.5361328125 85.8486328125C331.6201171875 85.8486328125 332.662109375 87.642578125 332.662109375 90.005859375C332.662109375 92.390625 331.587890625 94.2275390625 329.5361328125 94.2275390625Z"/>'+'</g>'
    # the loop track: runs through the card centres, so it shows only in the gaps and on the two sides
    track="M240 184H760A60 60 0 0 1 820 244V384A60 60 0 0 1 760 444H240A60 60 0 0 1 180 384V244A60 60 0 0 1 240 184Z"
    b+=f'<path d="{track}" fill="none" stroke="#FFFFFF" stroke-opacity=".10" stroke-width="16"/>'
    b+=f'<path d="{track}" fill="none" stroke="url(#slRing)" stroke-width="3.5" filter="url(#slGlow)" opacity=".85"/>'
    # direction arrows in the gaps and on the sides
    ya,yb=184,444
    for x1,x2,y in [(322,358,ya),(642,678,ya),(678,642,yb),(358,322,yb)]:
        b+=f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#E4ECFF" stroke-width="3" stroke-linecap="round" marker-end="url(#slAh)"/>'
    b+='<line x1="820" y1="262" x2="820" y2="366" stroke="#E4ECFF" stroke-width="3" stroke-linecap="round" marker-end="url(#slAh)"/>'
    b+='<line x1="180" y1="366" x2="180" y2="262" stroke="#E4ECFF" stroke-width="3" stroke-linecap="round" marker-end="url(#slAh)"/>'
    b+=(f'<g class="slMover"><circle r="9" fill="#9FB6FF" filter="url(#slSoft)" opacity=".9"/><circle r="4" fill="#FFFFFF"/>'
        f'<animateMotion dur="10s" repeatCount="indefinite" path="{track}"/></g>')
    # side labels
    b+=f'<rect x="108" y="300" width="144" height="30" rx="15" fill="#0B1640" stroke="#9FB6FF" stroke-opacity=".5"/>'+T(180,320,"measure again",13,"#E4ECFF",600,"middle")
    b+=f'<rect x="748" y="300" width="144" height="30" rx="15" fill="#0B1640" stroke="#EB6665" stroke-opacity=".7"/>'+T(820,320,"same-day follow-up",13,"#F9C4C3",600,"middle")
    # centre question
    b+='<rect x="288" y="274" width="424" height="80" rx="40" fill="#2450E6" opacity=".35" filter="url(#slGlow)"/>'
    b+='<rect x="292" y="278" width="416" height="72" rx="36" fill="url(#slCore)" stroke="#FFFFFF" stroke-opacity=".35" stroke-width="1.5"/>'
    b+=f'<g transform="translate(375 300) scale(1.1)" fill="none" stroke="#C9D5F2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON["ai"]}</g>'
    b+=T(421,308,"Did it work",20,"#FFFFFF",600,f=SER)+T(421,334,"for the people we serve?",20,"#FFFFFF",600,f=SER)
    b+=LOGO+T(956,Hy,"npssurveys.com",13,"#C9D5F2",600,"end")
    # cards on top
    for i,(ic,a,c,hot,bx,by) in enumerate(nodes):
        b+=f'<g filter="url(#slShadow)"><rect x="{bx}" y="{by}" width="{BW}" height="{BH}" rx="18" fill="#FFFFFF"/></g>'
        b+=f'<rect x="{bx}" y="{by}" width="{BW}" height="{BH}" rx="18" fill="none" stroke="{"#EB6665" if hot else "#DCE7FF"}" stroke-width="{2 if hot else 1}"/>'
        tx,ty=bx+18,by+(BH-46)/2
        if hot: b+=f'<rect x="{tx-3}" y="{ty-3}" width="52" height="52" rx="15" fill="#EB6665" opacity=".25" filter="url(#slSoft)"/>'
        b+=f'<rect x="{tx}" y="{ty}" width="46" height="46" rx="13" fill="url(#{"slTileR" if hot else "slTile"})"/>'
        b+=f'<rect x="{tx+1}" y="{ty+1}" width="44" height="21" rx="12" fill="#FFFFFF" opacity=".12"/>'
        b+=f'<g transform="translate({tx+9} {ty+9}) scale(1.12)" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</g>'
        b+=f'<circle cx="{tx+44}" cy="{ty+2}" r="10" fill="#0F1A3D" stroke="#FFFFFF" stroke-width="2"/>'+T(tx+44,ty+6,str(i+1),11,"#FFFFFF",700,"middle")
        tx2=bx+78
        b+=T(tx2,by+40,a,16,"#0F1A3D",700)
        for j,l in enumerate(c.split("|")): b+=T(tx2,by+62+j*19,l,13,"#5A6787",500)
    lab="A six-step loop: service happens, a short survey, the answer on the record, low scores routed to an owner the same day, a monthly review where AI groups comments by cause, then redesign and measure again"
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

FIGS={"win-loss-flow":win_loss_flow,"win-loss-questions":win_loss_questions,"static-vs-automation":static_vs_automation,"cx-panel-routine":cx_panel_routine,"health-flow":health_flow,"health-bands":health_bands,"migration-phases":migration_phases,"sow-scope":sow_scope,"resident-311-flow":resident_311_flow,"city-311-dashboard":city_311_dashboard,"metric-compare":metric_compare,"moment-map":moment_map,"detractor-case":detractor_case,"case-close-flow":case_close_flow,"case-close-checklist":case_close_checklist,"business-case-flow":business_case,"partner-tracks":partner_tracks,"switch-timeline":timeline,"native-vs-boltOn":architecture,"service-loop":loop,"score-routing":routing,"closed-loop-dashboard":dashboard,"reminder-wizard":reminder_wizard,"reminder-timeline":reminder_timeline,"reminder-modes":reminder_modes}
if __name__=="__main__":
    for k,f in FIGS.items(): open(os.path.join(OUT,k+".svg"),"w").write(f()); print(k)
