import json,sys,re
t=open('/home/claude/winback/template.html').read()
cfg=json.load(open(sys.argv[1]))
for k,v in cfg.items(): t=t.replace('{{'+k+'}}',v)
left=re.findall(r'\{\{[A-Z0-9]+\}\}',t)
assert not left, left
open(sys.argv[2],'w').write(t)
