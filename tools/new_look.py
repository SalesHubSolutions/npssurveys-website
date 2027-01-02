import re,glob,sys
SKIP=re.compile(r'^(demo|proposals|greetings|for|files|tools|social|content|worker|signature)/')
DARK={'#001A66','#040B26','#071338','#00227A','#0A1F6B','#031A6B','#001F73','#0A1238','#06155A','#00217A'}
def rgb(h):
  h=h.lstrip('#');h=''.join(c*2 for c in h) if len(h)==3 else h; return [int(h[i:i+2],16) for i in (0,2,4)]
def lum(h): r,g,b=rgb(h);return (.3*r+.59*g+.11*b)/255
def bg(m):
  p,v=m.group(1),m.group(2); u=v.upper()
  if 'url(' in v or 'var(--ph' in v: return p+re.sub(r'rgba\((0,34,122|7,19,56|4,11,38),',r'rgba(0,47,167,',v)
  if 'conic' in v or 'repeating' in v or 'F46767' in u or 'EB6665' in u or 'FFF6ED' in u: return m.group(0)
  imp='!important' if '!important' in v else ''
  if re.search(r'1px,\s*transparent',v): return ('background:' if 'image' not in p else p)+('none' if 'F2' not in u else 'none')+imp
  tail=v[v.rfind('linear-gradient'):] if 'linear-gradient' in v else v
  hx=re.findall(r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b',tail)
  if not hx:
    sv=re.search(r'\),\s*(var\(--[\w-]+\)|#[0-9A-Fa-f]{3,6})\s*$',v.replace('!important',''))
    if sv: return 'background:'+sv.group(1)+imp
    if 'var(--surface)' in v: return 'background:var(--bg-tint)'+imp
    return 'background:none'+imp
  l=sum(map(lum,hx))/len(hx)
  return 'background:'+('#002FA7' if l<.5 else '#F3F5FA')+imp
def css(s):
  def rule(m):
    sel,b=m.group(1),m.group(2)
    if 'background-clip:text' in b.replace(' ',''):
      b=re.sub(r'background(-image)?\s*:[^;]*gradient[^;]*;?','',b);b=re.sub(r'-webkit-background-clip\s*:[^;]*;?|background-clip\s*:[^;]*;?|-webkit-text-fill-color\s*:[^;]*;?','',b);b=re.sub(r'(^|;)\s*color\s*:\s*transparent',r'\1color:inherit',b)
    b=re.sub(r'text-transform\s*:\s*uppercase','text-transform:none',b)
    b=re.sub(r'letter-spacing\s*:\s*\.?0?\.?\d*(em|px)',lambda k:k.group(0) if re.search(r':\s*-',k.group(0)) else 'letter-spacing:0',b)
    b=re.sub(r'font-weight\s*:\s*(700|800|900|bold)','font-weight:600',b); b=re.sub(r'(font\s*:\s*(?:italic )?)(700|800|900)\b',r'\g<1>600',b)
    b=re.sub(r'(background(?:-image)?\s*:)\s*([^;]*gradient[^;]*)',bg,b)
    b=re.sub(r'(background(?:-color)?\s*:\s*)(#[0-9A-Fa-f]{6})\b',lambda k:k.group(1)+('#002FA7' if (k.group(2).upper() in DARK or (lum(k.group(2))<.16 and rgb(k.group(2))[2]>=rgb(k.group(2))[0])) else k.group(2)),b); b=re.sub(r'(background(?:-color)?\s*:\s*)var\(--(navy|ink|blue-deep)\)',r'\1#002FA7',b)
    b=re.sub(r'(box-shadow\s*:\s*)([^;]*)',lambda k:k.group(0) if re.search(r'inset|^\s*0 0 0 [1-4]px [^,]*$|none|var\(|5,\s*20,\s*[89]0',k.group(2)) else k.group(1)+'none'+('!important' if '!important' in k.group(2) else ''),b)
    if ':hover' in sel: b=re.sub(r'transform\s*:\s*(translateY\(-[^)]*\)|scale\([^)]*\))','transform:none',b)
    return sel+'{'+b+'}'
  s=re.sub(r'([^{}]*)\{([^{}]*)\}',rule,s)
  s=re.sub(r'"IBM Plex Serif"\s*,\s*Georgia\s*,\s*(?:"Times New Roman"\s*,\s*)?serif|"IBM Plex Serif"\s*,\s*serif','"IBM Plex Sans",Arial,sans-serif',s)
  s=re.sub(r'(--[\w-]+\s*:)([^;{}]*gradient[^;{}]*)',lambda m:m.group(1)+('#002FA7' if 'hero' in m.group(1) else 'none'),s)
  s=re.sub(r'["\']?IBM Plex Serif["\']?\s*,\s*(Georgia\s*,\s*)?([^;}]*?)serif','"IBM Plex Sans",Arial,sans-serif',s); return s.replace("'IBM Plex Serif'","'IBM Plex Sans'").replace('"IBM Plex Serif"','"IBM Plex Sans"')
n=0  # tools/new_look.py: run after any page build. Applies the 2027 look (one sans family, flat brand color, premium.css). Safe to run twice.
for f in glob.glob('**/*.html',recursive=True)+glob.glob('assets/**/*.css',recursive=True)+['brand/scale.css','brand/scale-article.css']:
  if SKIP.match(f) or f in('assets/premium.css',): continue
  s=o=open(f).read()
  if f.endswith('.css'): s=css(s)
  else:
    s=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m.group(1)+css(m.group(2))+m.group(3),s,flags=re.S)
    s=re.sub(r' (→|&rarr;|&#8594;)(?=\s*(</a>|</button>|["`\']))','',s)
    s=re.sub(r'IBM Plex Serif([\'"]?)\s*,\s*(Georgia\s*,\s*)?([\'"]?Times New Roman[\'"]?\s*,\s*)?serif',r'IBM Plex Sans\1,Arial,sans-serif',s).replace('IBM Plex Serif','IBM Plex Sans')
    s=s.replace('nps-survey-cx-os-mark-white.svg" alt=""><span>NPS Survey','nps-survey-cx-os-mark.svg" alt=""><span>NPS Survey')
    s=re.sub(r'<link[^>]*fonts\.googleapis\.com/css2\?family=IBM\+Plex[^>]*>','',s)
    if '/assets/premium.css' not in s and '</head>' in s and 'http-equiv="refresh"' not in s: s=s.replace('</head>','<link rel="stylesheet" href="/assets/premium.css?v=3"></head>',1)
  if s!=o: open(f,'w').write(s);n+=1
print('changed',n)
