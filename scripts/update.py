import os,json,urllib.request,pathlib,datetime
root=pathlib.Path(__file__).resolve().parents[1]
query='query { user(login:"itslyletura") { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'lyle-os'})
with urllib.request.urlopen(req,timeout=30) as r: result=json.load(r)
cal=result['data']['user']['contributionsCollection']['contributionCalendar']; weeks=cal['weeks']; days=[d for w in weeks for d in w['contributionDays']]
(root/'docs/activity.json').write_text(json.dumps({'total':cal['totalContributions'],'days':days}))
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 172"><rect width="900" height="172" rx="12" fill="#16251e"/><g font-family="monospace" fill="#d2e6c4"><text x="20" y="25" font-size="14">CONTRIBUTION GARDEN / '+str(cal['totalContributions'])+' contributions</text>']
for x,w in enumerate(weeks):
 for d in w['contributionDays']:
  y=(datetime.date.fromisoformat(d['date']).weekday()+1)%7; a=20+x*16; b=40+y*16; n=d['contributionCount']; parts.append(f'<rect x="{a}" y="{b}" width="12" height="12" rx="2" fill="'+('#304437' if not n else '#8abf79' if n<4 else '#c8de92')+'"/>')
  if n: parts.append(f'<path d="M{a+6} {b+10}v-6m0 3l-3 -2m3 1l3 -3" stroke="#244b34" fill="none"/>')
parts.append('<text x="20" y="163" font-size="10">Every small step counts. / Updated automatically</text></g></svg>'); (root/'assets/garden.svg').write_text(''.join(parts))
