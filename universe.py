"""Deterministic vector artwork for the 1ACEN profile."""
from random import Random
from math import sin, cos, pi

CSS = """
.twinkle{animation:twinkle 4.7s ease-in-out infinite alternate}
.drift{animation:drift 11s ease-in-out infinite alternate}
.breathe{animation:breathe 7s ease-in-out infinite alternate}
.float{animation:float 6s ease-in-out infinite alternate}
.orbit{transform-origin:0 0;animation:orbit 19s linear infinite}
.trace{animation:trace 13s linear infinite}
.signal{animation:signal 3.8s linear infinite}
@keyframes signal{to{stroke-dashoffset:-141}}
.secondary{opacity:0}
@keyframes twinkle{from{opacity:.27}to{opacity:1}}
@keyframes drift{from{transform:translate(-14px,-6px)}to{transform:translate(15px,8px)}}
@keyframes breathe{from{opacity:.62}to{opacity:1}}
@keyframes float{from{transform:translateY(-5px)}to{transform:translateY(5px)}}
@keyframes orbit{to{transform:rotate(360deg)}}
@keyframes trace{to{stroke-dashoffset:-1200}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.secondary{display:none}}
"""

def gradient(name,colors,params=''):
    stops=''.join(f'<stop offset="{i/(len(colors)-1):.3f}" stop-color="{c}"/>' for i,c in enumerate(colors))
    return f'<linearGradient id="{name}" {params}>{stops}</linearGradient>'

def definitions():
    s=gradient('prism',['#7453fc','#3bb6ff','#fff3be','#ff9126','#ff2662','#a568ff','#41f6ff'])
    s+=gradient('ring',['#ff3457','#ffd65a','#fffbd1','#6affff','#8988ff','#ff5897','#ffbc55'])
    s+=gradient('edge',['#1f1b30','#584061','#212139','#34475a'])
    for i,c in enumerate(['#3659ff','#ed2762','#ff9529','#9960ff','#50e8ff','#fff9ed']):
        s+=f'<radialGradient id="h{i}"><stop stop-color="{c}"/><stop offset=".42" stop-color="{c}" stop-opacity=".34"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    return '<defs>'+s+'</defs>'

def haze(x,y,w,h,i,a):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="url(#h{i})" opacity="{a}"/>'

def stars(seed,w,h,n):
    r=Random(seed)
    out=''
    for j in range(4):
        points=''.join(f'M{r.randrange(w)} {r.randrange(h)}h.1' for _ in range(n//4))
        out+=f'<path d="{points}" stroke="{["#9091ca","#f5c3ae","#ffffff","#c6efff"][j]}" stroke-width="{1+j*.38}" stroke-linecap="round" class="twinkle" style="animation-delay:-{j*2.4}s"/>'
    return out

def flare(x,y,k=1):
    return f'<g transform="translate({x} {y}) scale({k})"><g class="breathe">'+haze(0,0,81,48,0,.96)+haze(0,0,82,5,4,1)+haze(0,0,25,25,5,1)+'<path d="M-63 0Q-3 -2 0 -25Q3 -2 63 0Q3 2 0 25Q-3 2 -63 0" fill="#fff"/><circle r="5" fill="#fff"/></g></g>'

def curtain():
    # Layer tapered contours around a shared curve, like a long exposure.
    paths=['M-60 62 C120 204 175 -76 418 8 S680 30 817 70',
           'M-50 102 C112 230 221 -18 393 10 S671 109 817 70',
           'M-70 183 C114 200 78 30 267 39 S633 12 817 70']
    s='<g class="drift">'
    for i,d in enumerate(paths):
        s+=f'<g opacity="{[1,.53,.34][i]}">'
        for width,c,a in [(100,'#583bff',.055),(67,'#5947ff',.09),(44,'#d04aff',.13),(28,'#ff365f',.23),(18,'#ff6233',.42),(11,'#ffaf37',.75),(6,'#ffeaab',.92),(2,'#ffffff',1)]:
            s+=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" opacity="{a}"/>'
        s+=f'<path d="{d}" fill="none" stroke="url(#prism)" stroke-width="3" class="trace" stroke-dasharray="76 124"/>'
        for j in range(6):
            s+=f'<path d="{d}" transform="translate(0 {(j-2.5)*3})" fill="none" stroke="#ffd899" stroke-width=".65" opacity="{.08+.05*j}"/>'
        s+='</g>'
    s+='<path fill="url(#prism)" opacity=".85" d="M-60 100C104 260 158 -48 387 17C242 -7 145 175 62 175S-55 139 -60 100"/>'
    s+='<path fill="url(#prism)" d="M-52 14C106 184 162 -54 337 -6C174 -25 101 200 -52 82Z"/>'
    return s+flare(817,70)+haze(884,70,136,4,4,.9)+'</g>'

def hero(label):
    s=haze(85,100,330,191,1,.45)+haze(831,64,304,164,0,.52)+haze(534,335,500,153,3,.36)
    s+=stars('sky',960,345,460)+curtain()
    s+='<g transform="translate(960 345) rotate(180) scale(1 .63)" opacity=".88">'+curtain()+'</g>'
    s+=haze(477,168,367,111,3,.14)
    middle='text-anchor="middle"'
    s+=label(480,117,'1 A C E N    /    I N D I A',15,'m',middle)
    s+=label(480,192,'Mudit Chourasiya',70,'',middle+' font-weight="700" letter-spacing="-3"')
    for i,t in enumerate(['Machine Learning Engineer','Data Engineer','Software Developer']):
        s+=f'<style>@keyframes role{i}{{0%,33%,100%{{opacity:0;transform:translateY(5px)}}4%,28%{{opacity:1;transform:translateY(0)}}32%{{opacity:0;transform:translateY(-5px)}}}}</style>'
        s+=label(480,240,t,24,'s '+('secondary' if i else 'primary'),middle+f' opacity="{0 if i else 1}" style="animation:role{i} 18s ease-in-out {i*6-2}s infinite both"')
    return s+flare(81,237,.28)+flare(882,175,.25)

def planet(key,x,y,r,index,rings=False):
    colors=[('#fff4c1','#ff9675','#b64282','#4f3eba'),('#c2ffff','#63b6ff','#3047bc','#661470'),('#ffe3ad','#ec6959','#a61b5e','#39114f'),('#d6f9ff','#b99aff','#6944b9','#04204d'),('#d6fff5','#65ede5','#047e91','#09234f')][index%5]
    stops=''.join(f'<stop offset="{p}" stop-color="{c}"/>' for p,c in zip([0,.33,.63,.89,1],(*colors,'#050315')))
    s=f'<defs><radialGradient id="p{key}" cx=".26" cy=".15" r=".94">{stops}</radialGradient><clipPath id="c{key}"><circle r="60"/></clipPath></defs>'
    s+=f'<g transform="translate({x} {y}) scale({r/60:.4f})"><g class="float" style="animation-delay:-{index}s"><g transform="rotate({-31 if index%2 else 29})">'
    s+=haze(0,0,113,113,index%4,.46)
    def arc(front):
        d='M-108 0 A108 20 0 0 '+('0' if front else '1')+' 108 0'
        return ''.join(f'<path d="{d}" fill="none" stroke="{c}" opacity="{a}" stroke-width="{w}"/>' for c,a,w in [('#f43475',.18,20),('#ff9246',.5,11),('url(#ring)',1,7),('#ffffdd',.82,1.3)])+f'<path d="{d}" transform="scale(1.09 1.3)" stroke="url(#ring)" fill="none" opacity=".84"/>'
    if rings:s+=arc(False)
    s+=f'<circle r="60" fill="url(#p{key})" stroke="{colors[1]}" stroke-width=".9"/>'
    s+=f'<g clip-path="url(#c{key})"><g class="drift">'
    for i in range(12):
        y0=-57+i*10
        s+=f'<path d="M-94 {y0} Q-10 {y0+13} 94 {y0-2}" stroke="{colors[i%4]}" stroke-width="{[1,4,8][i%3]}" opacity=".19" fill="none"/>'
    s+='</g></g>'
    if rings:s+=arc(True)+flare(-89,11,.28)
    s+='<g class="orbit"><circle cx="83" r="4" fill="#fff5cb"/></g></g></g></g>'
    return s

def about(label):
    s='<rect width="616" height="240" rx="18" fill="#000000"/><rect x="630" width="330" height="113" rx="18"/><rect x="630" y="127" width="330" height="113" rx="18"/>'
    s+=haze(475,106,179,158,1,.4)+haze(362,185,187,124,0,.3)+haze(869,39,160,88,3,.42)+haze(919,205,134,99,0,.52)
    s+=stars('about',960,240,178)+planet('saturn',471,121,68,0,True)
    s+=label(32,51,'ABOUT ME',16,'m')+label(31,103,'I build search engines',28,'','font-weight="bold"')+label(31,139,'and data tools.',28,'','font-weight="bold"')
    s+=label(32,194,'ML  /  Data  /  Software',19,'s')
    s+=label(655,39,'STUDYING AT',15,'m')+label(655,79,'IIIT Nagpur',25)+planet('earth',899,55,30,4)
    s+=label(655,155,'GENATHON 3.0  /  2025',14,'m')+label(655,190,'Second place',24)+label(655,218,'Team Data Not Valid',16,'s')+flare(898,185,.72)
    return s+''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="none" stroke="url(#edge)" stroke-width="2"/>' for x,y,w,h in [(1,1,614,238),(631,1,328,111),(631,128,328,111)])+'<path d="M623 0V240M630 120H960" stroke="#000" stroke-width="12"/>'

