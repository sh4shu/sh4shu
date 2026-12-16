import os,json,urllib.request,datetime,html
from pathlib import Path
user=os.environ.get('PROFILE_USER','sh4shu')
query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':user}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'sh4shu-telemetry'})
with urllib.request.urlopen(req,timeout=30) as r: data=json.load(r)
cal=data['data']['user']['contributionsCollection']['contributionCalendar']; weeks=cal['weeks']; days=[d for w in weeks for d in w['contributionDays']]; recent=days[-90:]; counts=[d['contributionCount'] for d in recent]; peak=max(counts,default=0); streak=0
for d in reversed(days):
 if not d['contributionCount']: break
 streak+=1
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="405" viewBox="0 0 1000 405"><rect width="1000" height="405" rx="12" fill="#101725"/>']
def txt(x,y,v,size=14,c='#aab4c3'):
 s.append(f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{c}">{html.escape(str(v))}</text>')
txt(30,34,'03 / RACE TELEMETRY',17,'#56dfff');txt(700,34,'UPDATED '+datetime.date.today().isoformat(),13)
for i,(label,v) in enumerate([('YEAR CONTRIBUTIONS',cal['totalContributions']),('90D CONTRIBUTIONS',sum(counts)),('90D BEST DAY',peak),('CURRENT STREAK',str(streak)+'D')]):
 x=30+i*245;txt(x,70,label,12);txt(x,105,v,30,'#f2f1eb')
for i in range(5):
 y=130+i*27;s.append(f'<path d="M30 {y}H970" stroke="#303743" stroke-dasharray="3 5"/>')
pts=' '.join(f'{30+i*940/max(1,len(counts)-1):.2f},{238-v*108/max(1,peak):.2f}' for i,v in enumerate(counts));s.append(f'<polyline points="{pts}" fill="none" stroke="#56dfff" stroke-width="2.5" stroke-linejoin="round"/>');txt(30,262,'LAST 90 DAYS / DAILY CONTRIBUTIONS',12)
colors=['#252b35','#164653','#217c91','#37b6ce','#8beaff']; maximum=max((d['contributionCount'] for d in days),default=1)
for i,w in enumerate(weeks[-54:]):
 for d in w['contributionDays']:
  j=(datetime.date.fromisoformat(d['date']).weekday()+1)%7;v=d['contributionCount'];level=0 if not v else min(4,1+int(3*v/max(1,maximum)));s.append(f'<rect x="{30+i*17.4:.1f}" y="{280+j*14}" width="13" height="11" rx="2" fill="{colors[level]}"/>')
s.append('<path d="M30 8H970" stroke="#56dfff" stroke-width="2" stroke-dasharray="65 875"><animate attributeName="stroke-dashoffset" from="0" to="-940" dur="6s" repeatCount="indefinite"/></path>');txt(30,394,'SEASON ACTIVITY / GITHUB CONTRIBUTION CALENDAR',12);s.append('</svg>');Path('assets/telemetry.svg').write_text(''.join(s))
