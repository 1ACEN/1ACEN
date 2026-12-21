from pathlib import Path
from math import sin,cos,pi
from html import escape
from xml.etree import ElementTree

accent, bg = '#ff591f', '#100b0a'
def save(name,h,body,w=960):
    data=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text{{fill:#fff7f3;font-family:Arial,sans-serif}}
.m{{font-family:monospace;letter-spacing:1px;fill:#ff9369}}
.s{{fill:#dbc6be}}
.a{{fill:{accent}}}
.fade{{animation:fade 3s ease-in-out infinite alternate}}
.flow{{animation:flow 8s linear infinite}}
.rise{{animation:rise 1.3s cubic-bezier(.22,.65,.3,1) backwards;transform-box:fill-box;transform-origin:bottom}}
@keyframes rise{{from{{transform:scaleY(.05);opacity:.2}}}}
@keyframes fade{{to{{opacity:.42}}}}
@keyframes flow{{to{{stroke-dashoffset:-600}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.other{{display:none}}.primary{{clip-path:none!important}}}}
</style>
<rect width="{w}" height="{h}" rx="18" fill="{bg}"/>{body}</svg>'''
    ElementTree.fromstring(data)
    Path('assets/'+name+'.svg').write_text(data+'\n')

def label(x,y,t,size=20,cls='',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" {extra}>{escape(str(t))}</text>'
def line(d,color=accent,width=2,extra=''):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" fill="none" {extra}/>'
def dot(x,y,r=4,delay=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="a fade" style="animation-delay:-{delay}s"/>'

def header():
    s='<defs><clipPath id="edge"><rect width="960" height="246" rx="18"/></clipPath><linearGradient id="fire"><stop stop-color="#ff591f" stop-opacity="0"/><stop offset=".27" stop-color="#ff591f"/><stop offset="1" stop-color="#ff8c53"/></linearGradient></defs><g clip-path="url(#edge)">'
    for i in range(35):
        d=f'M505 {235-i*5} C665 {220-i*6} 690 {-135+i*9} 803 {68+i*4} S963 {108-i*8} 1040 {-60+i*9}'
        s+=line(d,'url(#fire)',1.25,f'opacity="{.19+.48*sin(i*.09):.2f}"')
        if i%7==0:
            s+=line(d,'#fff0dc',2.6,f'class="flow" stroke-dasharray="2 598" style="animation-delay:-{i*.38}s"')
    s+='</g>'+dot(49,48,6)+label(68,54,'1ACEN   /   IIIT NAGPUR',18,'m')
    s+=label(39,132,'Mudit Chourasiya',55,'','font-weight="bold" letter-spacing="-2"')
    for i,role in enumerate(['Machine Learning Engineer','Data Engineer','Software Developer']):
        n=len(role)
        s+=f'''<style>@keyframes type{i}{{0%{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({n})}}8%,25%{{clip-path:inset(0 0 0 0);animation-timing-function:steps({n})}}32%,100%{{clip-path:inset(0 100% 0 0)}}}}</style>'''
        s+=label(44,192,role,25,'m '+('primary' if i==0 else 'other'),f'style="transform-box:fill-box;animation:type{i} 18s linear {i*6-2}s infinite both"')
    save('identity',246,s)

def projects():
    for i,(name,steps) in enumerate([('LineGuard',['Sensors','Forecast','Alert']),('Strata',['Ingest','Validate','Report']),('Sift',['Query','Index','Rank'])]):
        s=label(34,48,'0'+str(i+1),18,'m')+label(34,96,name,36,'','font-weight="bold"')
        s+=line('M235 28V110','#48271b',1)
        for j in range(3):
            x=350+j*245
            if j<2:
                d=f'M{x+38} 54h169'
                s+=line(d,'#533021')+line(d,'#ff9266',4,f'class="flow" stroke-dasharray="9 591" style="animation-duration:6s;animation-delay:-{6-j*2.45}s"')
            shapes=['M-24 0h10l6 -16 11 32 8 -21 5 5h8','M-20 14l12 -19 10 9 18 -20m-12 0h12v12','M-16 11h32l-4 -8v-7a12 12 0 0 0 -24 0v7ZM-3 16h6','M-19 -4v18h38V-4M0 -18v22l-8 -8M0 4l8 -8','M-18 0l12 12 24 -26','M-15 14V3M0 14v-29M15 14v-20','M9 7l12 12M12 -4a14 14 0 1 1 -28 0a14 14 0 1 1 28 0','M-18 -12h36M-18 0h36M-18 12h36','M-18 -12h36M-18 0h24M-18 12h12']
            s+=line(shapes[i*3+j],'#ff7944',3,f'transform="translate({x} 54)"')+label(x,108,steps[j],24,'','text-anchor="middle"')
        save(name.lower(),138,s)
def extras():
    for name,txt,path in [('linkedin','LinkedIn','M0 0v13M0 -6v.1M7 0v13M7 6q10 -13 10 0v7'),('github','Repositories','M-3 -7h8l4 4h12v17H-3Z'),('stars','Stars','M8 -9l4 8 9 1-7 6 2 9-8 -4-8 4 2-9-7-6 9-1Z')]:
        save(name,52,line(path,'#ff7847',3,'class="fade" transform="translate(21 23)"')+label(58,33,txt,20),75+len(txt)*11)
    s=label(36,53,'02',31,'m')+label(91,52,'/  Second place',24)+label(924,52,'Genathon 3.0   ·   Tantrafiesta ’25',24,'','text-anchor="end"')
    save('award',78,s+line('M38 69h884',accent,2,'class="flow" stroke-dasharray="80 520"'))
    s=line('M44 41H370M590 41H916','#69311f')+line('M44 41H370M590 41H916',accent,3,'class="flow" stroke-dasharray="10 590"')
    save('end',82,s+label(480,49,'< / 1ACEN >',23,'m','text-anchor="middle"'))
    art=['  #    ###   #### ##### #   #',' ##   #   # #     #     ##  #','  #   ##### #     ####  # # #','  #   #   # #     #     #  ##',' ###  #   #  #### ##### #   #']
    save('terminal',158,''.join(label(36,39+i*23,row,21,'m fade',f'xml:space="preserve" style="animation-delay:-{i*.35}s"') for i,row in enumerate(art))+label(512,63,'Mudit Chourasiya',28)+label(513,105,'IIIT Nagpur  /  India',21,'s'))
if __name__=='__main__':
    header()
    projects()
    extras()

def tools():
    import json
    icons=json.loads(Path('icons.json').read_text())
    s=''
    rows=[('ML',['Python','pandas','scikit-learn']),('DATA',['SQL','Spark','Databricks','PostgreSQL']),('DEV',['C++','JavaScript','Git','Docker'])]
    for i,(group,items) in enumerate(rows):
        y=40+i*58
        s+=label(29,y+6,group,17,'m')
        for j,item in enumerate(items):
            x=142+205*j
            key={'Spark':'apachespark','C++':'cplusplus','scikit-learn':'scikitlearn'}.get(item,item.lower())
            icon=f'<path fill="#ff8050" d="{icons[key]}"/>' if key in icons else line('M2 5c0-5 20-5 20 0s-20 5-20 0v13c0 5 20 5 20 0V5M2 12c0 5 20 5 20 0','#ff8050')
            s+=f'<g transform="translate({x} {y-13}) scale(1.1)" class="fade" style="animation-delay:-{.6*j+.4*i}s">{icon}</g>'+label(x+40,y+8,item,22)
    save('stack',196,s)
if __name__=='__main__': tools()
