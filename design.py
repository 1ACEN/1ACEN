from pathlib import Path
from math import sin,cos,pi
from html import escape
from textwrap import wrap
from xml.etree import ElementTree

import universe as u
accent, bg = '#ff591f', '#000000'
def save(name,h,body,w=960):
    decor=''
    if name not in ('identity','intro'):
        decor=u.stars(name,w,h,int(w*h/1150))
        decor+=u.haze(w*.88,0,w*.36,h*.94,3,.19)+u.haze(w*.13,h,w*.29,h*.92,1,.14)
    data=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
{u.CSS}
text{{fill:#fffaff;font-family:Arial,sans-serif}}
.m{{font-family:monospace;letter-spacing:1px;fill:#ffbd8b}}
.s{{fill:#dcd9ff}}
.a{{fill:{accent}}}
.fade{{animation:fade 3s ease-in-out infinite alternate}}
.flow{{animation:flow 8s linear infinite}}
.rise{{animation:rise 1.3s cubic-bezier(.22,.65,.3,1) backwards;transform-box:fill-box;transform-origin:bottom}}
@keyframes rise{{from{{transform:scaleY(.05);opacity:.2}}}}
@keyframes fade{{to{{opacity:.42}}}}
@keyframes flow{{to{{stroke-dashoffset:-600}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.other{{display:none}}.primary{{clip-path:none!important}}}}
</style>
{u.definitions()}<clipPath id="panel"><rect width="{w}" height="{h}" rx="18"/></clipPath>
<g clip-path="url(#panel)"><rect width="{w}" height="{h}" fill="{bg}"/>{decor}{body}</g></svg>'''
    ElementTree.fromstring(data)
    Path('assets/'+name+'.svg').write_text(data+'\n')

def label(x,y,t,size=20,cls='',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" {extra}>{escape(str(t))}</text>'
def line(d,color=accent,width=2,extra=''):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" fill="none" {extra}/>'
def dot(x,y,r=4,delay=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="a fade" style="animation-delay:-{delay}s"/>'

def header():
    save('identity',345,u.hero(label))
    save('intro',240,u.about(label))

def projects():
    icons = {
            "payment": "M-21 -13H21V13H-21ZM-20 -5H20M-14 6H-6",
        "chart": "M-15 14V3M0 14v-29M15 14v-20",
        "trend": "M-20 14l12 -19 10 9 18 -20m-12 0h12v12",
        "camera": "M-21 -10H-9L-6 -16H6L9 -10H21V15H-21ZM8 2a8 8 0 1 1 -16 0a8 8 0 1 1 16 0",
        "search": "M9 7l12 12M12 -4a14 14 0 1 1 -28 0a14 14 0 1 1 28 0",
        "map": "M-20 -11L-7 -17L7 -11L20 -17V11L7 17L-7 11L-20 17ZM-7 -17V11M7 -11V17",
        "video": "M-20 -13H6V13H-20ZM6 -4L20 -12V12L6 4",
        "wave": "M-24 0h10l6 -16 11 32 8 -21 5 5h8",
        "chat": "M-19 -15H19V9H-5L-15 18V9H-19ZM-10 -6H10M-10 1H4",
        "list": "M-18 -12h2M-18 0h2M-18 12h2M-6 -12H18M-6 0H18M-6 12H18",
        "nodes": "M-15 0L0 -14L15 0L0 14ZM-15 0H15M0 -14V14",
        "report": "M-14 -18H6L14 -10V18H-14ZM-7 -6H4M-7 1H7M-7 8H2",
        "train": "M-15 12V-13Q-15 -18 -9 -18H9Q15 -18 15 -13V12ZM-15 -2H15M-9 5h2M7 5h2M-8 12l-6 7M8 12l6 7",
        "seat": "M-13 -4V-17H13V-4M-19 -3V11H19V-3M-13 11V17M13 11V17M-12 3H12",
        "ticket": "M-21 -13H21V-5a5 5 0 0 0 0 10V13H-21V5a5 5 0 0 0 0 -10ZM7 -13v4M7 -2v4M7 9v4",
        "user": "M8 -9a8 8 0 1 1 -16 0a8 8 0 1 1 16 0M-17 17Q-17 4 0 4Q17 4 17 17",
        "alert": "M-16 11h32l-4 -8v-7a12 12 0 0 0 -24 0v7ZM-3 16h6",
        "download": "M-19 -4v18h38V-4M0 -18v22l-8 -8M0 4l8 -8",
        "check": "M-18 0l12 12 24 -26",
        "index": "M-18 -12h36M-18 0h36M-18 12h36",
        "rank": "M-18 -12h36M-18 0h24M-18 12h12"
    }
    cards = [
        ('lineguard', 'LineGuard', ["Sensors","Forecast","Alert"], ["wave","trend","alert"]),
        ('strata', 'Strata', ["Ingest","Validate","Report"], ["download","check","chart"]),
        ('sift', 'Sift', ["Query","Index","Rank"], ["search","index","rank"]),
        ('ledgerflow', 'LedgerFlow', ["Payments","Cash flow","Forecast"], ["payment","chart","trend"]),
        ('pench', 'Pench Eye', ["Camera trap","Review","Map"], ["camera","search","map"]),
        ('shiksha', 'Shiksha Netra', ["Lesson","Analysis","Feedback"], ["video","wave","chat"]),
        ('genathon', 'Genathon', ["Symptoms","Model","Prediction"], ["list","nodes","report"]),
        ('seats', 'Seat Manager', ["Train","Seat","Ticket"], ["train","seat","ticket"]),
        ('eclipse', 'Eclipse', ["Patient","Records","Dashboard"], ["user","report","chart"]),
    ]
    for i,(slug,name,steps,symbols) in enumerate(cards,1):
        size = 36 if len(name)<10 else (32 if len(name)<=11 else 27)
        s=u.haze(68,70,116,105,i%4,.55)+u.planet('world',64,69,29,i,i%3==1)
        s+=label(129,48,'FORK' if slug=='eclipse' else ['INDUSTRIAL AI','DATA ENGINEERING','SEARCH','FINTECH','WILDLIFE','EDUCATION','HEALTH ML','TRANSPORT','FORK'][i-1],13,'m')
        s+=label(128,92,name,min(size,28) if len(name)<11 else 23,'','font-weight="bold" letter-spacing="-0.7"')
        s+=line('M317 28V110','url(#edge)',1)
        for j,(step,symbol) in enumerate(zip(steps,symbols)):
            x=411+j*217
            if j<2:
                d=f'M{x+38} 54h141'
                delay=(i*.43-j*2.17)%6
                s+=line(d,'url(#prism)',1.4,'opacity=".62"')+line(d,'#fff5de',4,f'class="signal" stroke-dasharray="9 132" style="animation-duration:3.8s;animation-delay:-{delay:.2f}s"')
            s+=line(icons[symbol],['#ffb578','#fa90bc','#8eeaff'][j],2.6,f'transform="translate({x} 54)"')
            s+=label(x,108,step,21,'','text-anchor="middle"')
        descriptions = {
            "lineguard": "Forecasts steam temperature one minute ahead and shows which sensors contributed to each alert.",
            "strata": "Checks boiler telemetry in Databricks. Structural errors block a report, and missing readings stay visible to analysts.",
            "sift": "Searches over 10,000 documentation entries and uses a SIEVE cache for repeat queries.",
            "ledgerflow": "Lets finance teams compare forecast and actual cash flow, then drill into individual transactions. Demo uses synthetic data.",
            "pench": "Helps reviewers sort camera-trap images and map wildlife sightings. The demo simulates tiger identification.",
            "shiksha": "Turns a recorded lesson into coaching feedback using speech, gestures and the transcript.",
            "genathon": "Flask prototype that converts selected symptoms into model inputs and displays a predicted disease label.",
            "seats": "Java train booking app with seat selection, ticketing and optional MySQL authentication.",
            "eclipse": "Fork of Vikas345saini’s project with separate patient and doctor dashboards."
        }
        s+=line('M32 130H928','url(#edge)',1,'opacity=".8"')
        for j,txt in enumerate(wrap(descriptions[slug],width=78)):
            s+=label(32,157+j*25,txt,21,'s')
        save(slug,204,s)

def extras():
    for name,txt,path in [('linkedin','LinkedIn','M0 0v13M0 -6v.1M7 0v13M7 6q10 -13 10 0v7'),('github','Repositories','M-3 -7h8l4 4h12v17H-3Z'),('stars','Stars','M8 -9l4 8 9 1-7 6 2 9-8 -4-8 4 2-9-7-6 9-1Z')]:
        save(name,52,line(path,'#ffb578',2.6,'class="fade" transform="translate(70 23)"')+label(102,33,txt,21),310)
    for name,title in [('workheading','Selected work'),('activityheading','GitHub activity'),('playheading','Playground')]:
        s=u.flare(36,32,.22)+label(63,40,title,30,'','font-weight="600"')
        s+=line('M910 32H720','url(#prism)',1.5,'opacity=".75"')
        save(name,66,s)
    s=label(36,53,'02',31,'m')+label(91,52,'/  Second place',24)+label(924,52,'Genathon 3.0   ·   Tantrafiesta ’25',24,'','text-anchor="end"')
    save('award',78,s+line('M38 69h884',accent,2,'class="flow" stroke-dasharray="80 520"'))
    s=line('M44 41H370M590 41H916','url(#prism)')+u.flare(372,41,.31)+u.flare(588,41,.31)+line('M44 41H370M590 41H916',accent,3,'class="flow" stroke-dasharray="10 590"')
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
            s+=f'<rect x="{x-12}" y="{y-22}" width="191" height="46" rx="23" fill="#06050d" fill-opacity=".64" stroke="url(#edge)"/>'
            key={'Spark':'apachespark','C++':'cplusplus','scikit-learn':'scikitlearn'}.get(item,item.lower())
            icon=f'<path fill="#f5b697" d="{icons[key]}"/>' if key in icons else line('M2 5c0-5 20-5 20 0s-20 5-20 0v13c0 5 20 5 20 0V5M2 12c0 5 20 5 20 0','#f5b697')
            s+=f'<g transform="translate({x} {y-13}) scale(1.1)" class="fade" style="animation-delay:-{.6*j+.4*i}s">{icon}</g>'+label(x+40,y+8,item,19 if len(item)>9 else 22)
    save('stack',196,s)
if __name__=='__main__': tools()

