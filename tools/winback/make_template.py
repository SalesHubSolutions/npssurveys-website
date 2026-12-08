# Build winback template from the Vastian page by cutting company-specific line ranges into tokens.
import json
src=open('vastian_src.html').read().split('\n')
# 1-indexed inclusive ranges -> token
R=[(8,8,'TITLE'),(12,12,'ROOTCSS'),(23,23,'HEROBG'),(25,25,'HEROP'),(100,100,'VBBAR'),(104,104,'VBBTN'),(106,106,'VBLABEL'),
   (123,123,'ROINOTE'),(127,127,'VLOCKCSS'),(135,151,'HERO'),(155,170,'NOTE'),(181,181,'P1LEAD'),(184,209,'FORM'),
   (221,221,'P2LEAD'),(224,224,'EBAR'),(227,227,'EQ'),(231,231,'ECMT'),(268,273,'P4TOP'),(285,300,'P4SIDE'),
   (307,328,'ROI'),(330,384,'OFFER'),(387,387,'FOOTER'),(394,403,'JSDATA'),(409,409,'JSCMTS'),(436,451,'JSLOOP'),
   (460,460,'JSROWS'),(462,463,'JSUPD')]
out=[];vals={};i=1
for a,b,t in R:
    while i<a: out.append(src[i-1]); i+=1
    out.append('{{'+t+'}}'); vals[t]='\n'.join(src[a-1:b]); i=b+1
while i<=len(src): out.append(src[i-1]); i+=1
open('template.html','w').write('\n'.join(out))
json.dump(vals,open('vastian.json','w'),indent=1)
