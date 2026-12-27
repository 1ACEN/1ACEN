"""Render public GitHub data. No personal access token required."""
from design import *
import os,json,re
from datetime import datetime,timezone,timedelta
from urllib.request import Request,urlopen

def fetch(url,query=None):
    headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'1ACEN-profile'}
    data=json.dumps({'query':query}).encode() if query else None
    with urlopen(Request('https://api.github.com/'+url,headers=headers,data=data),timeout=30) as r:
        return json.load(r)

def calendar(weeks):
    days=sorted((d['date'],d['contributionCount']) for w in weeks for d in w['contributionDays'])
    assert len(days)>=350
    run=best=0
    for day,n in days:
        if not n and day==days[-1][0]: break
        run=run+1 if n else 0
        best=max(best,run)
    s=''
    for i,(title,value) in enumerate([('CURRENT STREAK',run),('LONGEST STREAK',best),('ACTIVE DAYS',sum(n>0 for _,n in days))]):
        x=36+310*i
        s+=label(x,41,title,17,'m')+label(x,90,value,40,'rise','font-weight="bold"')+label(x+24*len(str(value))+10,89,'day' if value==1 else 'days',20,'s')
    s+=label(36,143,'Public contributions',23)+label(924,143,days[0][0]+'  /  '+days[-1][0],16,'s','text-anchor="end"')
    for i,w in enumerate(weeks):
        for j,d in enumerate(w['contributionDays']):
            n=d['contributionCount']
            x=108+i*15-j*11
            y=240+i*1.9+j*6
            h=3+min(66,13*n**.56)
            c=['#1b1c34','#423a91','#a44ea1','#ff8b8f','#ffdca5'][min(n,4)]
            s+=f'<g transform="translate({x} {y:.1f})"><g class="rise" style="animation-delay:{i*.012:.3f}s"><path fill="{c}" d="M0 -{h:.1f}l14 2 -10 5 -14 -2Z M-10 {5-h:.1f}l14 2 10 -5V2L4 7 -10 5Z"/><path fill="#000" opacity=".32" d="M-10 {5-h:.1f}l14 2V7L-10 5Z"/></g></g>'
    save('year',408,s)

def habits(events):
    pushes=[e for e in events if e['type']=='PushEvent' and e['public'] and e['repo']['name'].lower()!='1acen/1acen' and e['actor']['login'].lower()=='1acen']
    times=[datetime.fromisoformat(e['created_at'].replace('Z','+00:00')).astimezone(timezone(timedelta(hours=5.5))) for e in pushes]
    s=label(35,43,'Push times  /  IST',23)+label(924,43,f'{len(times)} pushes in {len(events)} recent public events',17,'s','text-anchor="end"')
    if not times:
        s+=label(35,146,'No public project pushes in the current sample.',21,'s')
    else:
        hours=[sum(t.hour==h for t in times) for h in range(24)]
        for i,n in enumerate(hours):
            a=pi*i/12
            r=48+38*n/max(hours)
            s+=line(f'M{195+45*sin(a):.2f} {171-45*cos(a):.2f}L{195+r*sin(a):.2f} {171-r*cos(a):.2f}','#8cafff' if n else '#353049',6)
        for x,y,t in [(195,74,'00'),(299,177,'06'),(195,280,'12'),(91,177,'18')]:
            s+=label(x,y,t,16,'s','text-anchor="middle"')
        s+=label(195,178,'IST',18,'m','text-anchor="middle"')
        days=[sum(t.weekday()==i for t in times) for i in range(7)]
        for i,n in enumerate(days):
            x=404+i*79
            h=120*n/max(days)
            s+=f'<rect x="{x}" y="{232-h}" width="36" height="{max(2,h)}" rx="3" fill="url(#prism)" class="rise"/>'
            s+=label(x+18,261,['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][i],18,'s','text-anchor="middle"')+label(x+18,218-h,n,16,'m','text-anchor="middle"')
    save('habits',302,s)
    rows=[]
    labels={'PushEvent':'Pushed code','PullRequestEvent':'Pull request','IssuesEvent':'Issue update','ReleaseEvent':'Release','CreateEvent':'Created a reference'}
    for e in events:
        repo=e['repo']['name']
        if e['type'] not in labels or not e['public'] or repo.lower()=='1acen/1acen' or not re.fullmatch(r'[\w.-]+/[\w.-]+',repo):continue
        row=f"- {e['created_at'][:10]} · {labels[e['type']]} · [{repo}](https://github.com/{repo})"
        if row not in rows: rows.append(row)
        if len(rows)==3:break
    Path('recent.md').write_text('\n'.join(rows) or 'No recent public project events.')

if __name__=='__main__':
    data=fetch('graphql','{user(login:"1ACEN"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}')
    calendar(data['data']['user']['contributionsCollection']['contributionCalendar']['weeks'])
    habits(fetch('users/1ACEN/events/public?per_page=100'))

