import re,html,sys
xml=open('doc141.xml').read()
tagre=re.compile(r'<(/?)([a-zA-Z0-9_]+)([^>]*?)(/?)>')
lines=[]; stack=[]; buf=[]; rowcells=[]
def idof(a):
    m=re.search(r"\bid='([^']*)'",a); return m.group(1) if m else ''
pos=0
for m in tagre.finditer(xml):
    t=html.unescape(xml[pos:m.start()]); pos=m.end()
    if t: buf.append(t)
    close,name,attrs,selfc=m.groups()
    incell=any(s[0]=='cell' for s in stack)
    if selfc:
        if name=='gap': lines.append('[GAP %s]'%attrs.strip())
        elif name=='date': buf.append(re.search(r"value='([^']*)'",attrs).group(1))
        elif name=='mention': buf.append('@'+re.search(r"name='([^']*)'",attrs).group(1))
        elif name=='embed': lines.append('[EMBED %s]'%attrs.strip()[:160])
        continue
    if not close:
        stack.append((name,idof(attrs),attrs))
        if name=='paragraph' and not incell: buf=[]
        if name=='cell': buf=[]
        if name=='row': rowcells=[]
        if name=='table': lines.append('[TABLE %s]'%idof(attrs))
        if name in ('codeBlock','listItem','embed') and not incell: buf=[]
    else:
        n,i,a=stack.pop(); incell=any(s[0]=='cell' for s in stack)
        if n=='cell': rowcells.append(' '.join(''.join(buf).split())); buf=[]
        elif n=='row': lines.append('  | '+' | '.join(rowcells)+'   [%s]'%i)
        elif n=='table': lines.append('[/TABLE]')
        elif n=='paragraph' and not incell:
            h=re.search(r"heading='(\d)'",a); s=''.join(buf).strip(); buf=[]
            inlist=any(x[0]=='listItem' for x in stack)
            if h: lines.append('\n'+'#'*int(h.group(1))+' '+s+'   [%s]'%i)
            else: lines.append(('  - ' if inlist else '')+s+'   [%s]'%i)
        elif n=='codeBlock' and not incell:
            lines.append('[CODE %s] '%i+' '.join(''.join(buf).split())[:300]); buf=[]
        elif n=='embed':
            lines.append('[EMBED %s] %s'%(i,a.strip()[:160])); buf=[]
open('doc141.txt','w').write('\n'.join(lines))
print(len(lines),'lines',sum(map(len,lines)),'chars')
