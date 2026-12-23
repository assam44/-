# المرحلة 2: الموقع الكامل باليوزرات. يبني full.html من رأس launch.html + التوزيع في tables.py
import re,os,json,html as H
from tables import *
from playwright.sync_api import sync_playwright as P
B=os.path.dirname(os.path.abspath(__file__))
# كل سيارة قائمة أسماء، والسواق أول واحد
CARS=[['شخص 1','شخص 2','شخص 3','شخص 4'],['شخص 5','شخص 6','شخص 7','شخص 8'],['شخص 9','شخص 10','شخص 11','شخص 12']]
SAMPLE=True
NAMES=[x for c in CARS for x in c];N=len(NAMES);A=assign(N);check(A)
T=['الغداء والعشاء والتسبيع','القهوة والشاهي والحلى','الصلاة والأذان','كلمات بعد الصلاة']
e=H.escape
who=lambda k,d,s:'<br>'.join(f'<span data-p="{i}">{e(NAMES[i])}</span>' for i in range(N) if any(x[:3]==(k,d,s) for x in A[i])) or '—'
def table(cols,rows):
    return '<table><thead><tr>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+f'<th>{r[0]}</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table>'
t1=table(['اليوم','الغداء','العشاء','التسبيع'],[[DAYS[d]]+[who(k,d,-1) for k in('الغداء','العشاء','التسبيع')] for d in range(4)])
t2=table(['اليوم','القهوة والشاهي','الحلى'],[[DAYS[d]]+[who(k,d,-1) for k in('القهوة والشاهي','الحلى')] for d in range(4)])
def pr(f):return [[DAYS[d]]+[f(d,s) if (d,s) in PR else '—' for s in range(3)] for d in range(5)]
t3=table(['اليوم']+STOPS,pr(lambda d,s:f'<small>إمام</small>{who("إمام",d,s)}<small>مؤذن</small>{who("مؤذن",d,s)}'))
t4=table(['اليوم']+STOPS,pr(lambda d,s:who('كلمة',d,s)))
notes=['','','ثلاث وقفات باليوم لأننا مسافرين ونجمع.','كلمة قصيرة بعد كل وقفة صلاة.']
tabs=''.join(f'<section class="tb" id="t{i+1}"><h3>{T[i]}</h3>{f"<p>{notes[i]}</p>" if notes[i] else ""}{t}</section>' for i,t in enumerate([t1,t2,t3,t4]))
cars=''.join(f'<div class="car"><h3>سيارة {i+1}</h3><ul>'+''.join(f'<li class="{"" if k else "drv"}"><span data-p="{NAMES.index(x)}">{e(x)}</span><small>{"راكب" if k else "السائق"}</small></li>' for k,x in enumerate(c))+'</ul></div>' for i,c in enumerate(CARS))
def when(x):return DAYS[x[1]]+('، '+STOPS[x[2]] if x[2]>=0 else '')
data=[{'name':n,'car':next(i for i,c in enumerate(CARS) if n in c)+1,'drv':next(c[0] for c in CARS if n in c),'todo':[[[x[0],when(x)] for x in sorted(A[i],key=lambda x:(x[1],x[2])) if x[3]==t] for t in range(4)]} for i,n in enumerate(NAMES)]
L=open(B+'/launch.html',encoding='utf8').read()
head=L[:L.index('<section class="band" id="trip">')]
trip=re.search(r'<section class="band" id="trip">.*?</section>',L,re.S)[0]
feev=re.search(r'<p class="big">.*?</p>',L)[0]
page=head.replace('</head>','''<style>
.js .v,.js .stat{display:none}.js .v.on{display:block}
.js[data-v=home] header,.js[data-v=sub] header{min-height:0}.js[data-v=home] .title,.js[data-v=sub] .title{display:none}
.sample{background:var(--sun);color:#0b2a31;padding:8px 16px;text-align:center;font-size:15px}
.dark{background:var(--deep);color:#fff}
form{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}form input{border:2px solid #7fc4c2;background:#fff;color:#0b2a31;padding:0 14px;flex:1 1 170px;max-width:320px;font-size:17px}
#err{color:#ffd08a;margin-top:8px;min-height:1.6em}
#hi{text-align:center}#hi h2{font-size:clamp(32px,9vw,46px)}#hi p{font-size:18px}#hi button{margin-top:22px;padding-inline:30px;font-size:18px}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:16px}.ghost{background:none;color:#fff;border:1px solid #7fc4c2}
#todo{padding:4px clamp(12px,3vw,24px) 14px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));column-gap:28px}
#todo h3{font-size:18px;color:#ffcf80;padding-top:16px}#todo label{display:flex;gap:12px;align-items:center;min-height:52px;border-bottom:1px solid #2f8b97;cursor:pointer}
#todo b{font-size:18px}#todo span span{display:block;color:#cdeae7;font-size:15px}
#todo input{appearance:auto;min-height:0;width:22px;height:22px;flex:0 0 22px;margin:0;accent-color:#ffb23e}#todo label:has(:checked) b{text-decoration:line-through}
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:18px}.tiles button{background:#0b6e7c;color:#fff;padding:8px 6px;min-height:62px;line-height:1.35}
#tables{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:40px 36px}
.tb h3{font-size:24px}.tb p{color:var(--mute)}
table{width:100%;border-collapse:collapse;margin-top:10px;table-layout:fixed;font-size:15px}
th,td{border-bottom:1px solid var(--line);padding:9px 4px;text-align:start;vertical-align:top;line-height:1.75}
thead th{background:var(--red);color:#fff;font-size:14px;line-height:1.4;vertical-align:middle}tbody th{color:var(--link);font-size:14px}
td small{display:block;color:var(--mute);font-size:13px;line-height:1.4}
.me{background:var(--sun);color:#0b2a31;font-weight:600;border-radius:4px;padding:1px 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
#carlist{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,225px),1fr));gap:18px;margin-top:20px}
.car{background:#0b6e7c;color:#fff;border-radius:34px 34px 10px 10px;padding:14px 18px 18px}.car h3{text-align:center;margin-bottom:12px}
.car ul{display:grid;grid-template-columns:1fr 1fr;gap:8px}.car li{background:#fff;color:#0b2a31;border-radius:9px 9px 4px 4px;padding:9px;text-align:center}.car small{display:block;font-size:13px;color:#43636a}.car .drv{grid-column:1/-1;background:#ffdf9e}
.big{font:700 60px/1.25 "Reem Kufi",Tahoma,sans-serif;color:var(--link)}
.back{margin-bottom:20px}.stat .back,html:not(.js) .back{display:none}
footer{background:var(--deep);color:#fff;text-align:center;padding:26px 16px}
</style><script>document.documentElement.classList.add('js')</script>
</head>''')
tcss=re.search(r'<style>\s*#trip\{.*?</style>',L,re.S)[0]
if tcss not in page:page+=tcss
back='<button class="back" type="button" data-go="home">رجوع للقائمة</button>'
page+=f'''{'<p class="sample">معاينة: الأسماء والعدد أمثلة لين يتأكد العدد.</p>' if SAMPLE else ''}
<section class="band dark v" id="login"><div class="in"><h2>ادخل بيوزرك</h2><p>يوزرك عند مسؤول الرحلة.</p><form id="lf"><input id="traveller" aria-label="اليوزر" placeholder="h01" autocomplete="off" autocapitalize="none" dir="ltr"><button>دخول</button></form><p id="err" role="alert"></p></div></section>
<section class="band dark v" id="hi"><h2 id="hiname"></h2><p>نورت رحلة حلقة حسان بن ثابت.</p><button type="button" data-go="home">شف المطلوب منك</button></section>
<div class="v" id="home"><section class="band dark"><div class="in"><div class="row"><h2>المطلوب منك</h2><button class="ghost" id="out" type="button">خروج</button></div><div class="frame" id="todo"></div>
<div class="tiles"><button type="button" data-go="cars" id="mycar"></button><button type="button" data-go="trip">تفاصيل الرحلة</button><button type="button" data-go="fees">الرسوم</button></div></div></section></div>
<section class="band v" id="all"><div class="in"><h2>جداول الكل</h2><p class="lead">اسمك ملوّن بالأصفر.</p><div id="tables">{tabs}</div></div></section>
<section class="band soft v" id="cars"><div class="in">{back}<h2>تقسيم السيارات</h2><div id="carlist">{cars}</div></div></section>
<div class="v" id="tripv"><div class="band dark" style="padding-bottom:0">{back}</div>{trip}</div>
<section class="band soft v" id="fees"><div class="in">{back}<h2>الرسوم</h2>{feev}</div></section>
<footer>حلقة حسان بن ثابت</footer>
<script>
{{
const D={json.dumps(data,ensure_ascii=False).replace('<','\\u003c')},T={json.dumps(T,ensure_ascii=False)};
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store={{get(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set(k,v){{try{{localStorage.setItem(k,v)}}catch(e){{}}}}}};
const V={{login:['login'],hi:['hi'],home:['home','all'],cars:['cars'],trip:['tripv'],fees:['fees']}};
let me=-1;const id=n=>'h'+String(n+1).padStart(2,'0');
function find(v){{const m=String(v||'').trim().replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632).match(/^#?h?0*(\\d{{1,2}})$/i);return m&&D[m[1]-1]?m[1]-1:-1}}
function draw(){{
 document.querySelectorAll('[data-p]').forEach(e=>e.classList.toggle('me',+e.dataset.p===me));if(me<0)return;const p=D[me];
 $('hiname').textContent='حياك الله يا '+p.name;
 $('mycar').textContent='سيارة '+p.car+(p.drv===p.name?' (أنت السائق)':'، مع '+p.drv);
 $('todo').innerHTML=p.todo.map((l,t)=>`<div><h3>${{T[t]}}</h3>${{l.map(o=>{{const k='k-'+id(me)+'-'+o.join('-');return `<label><input type="checkbox" data-k="${{esc(k)}}"${{store.get(k)==='1'?' checked':''}}><span><b>${{esc(o[0])}}</b><span>${{esc(o[1])}}</span></span></label>`}}).join('')}}</div>`).join('');
}}
function show(v){{
 if(me<0)v='login';else if(!V[v]||v==='login')v='home';
 document.documentElement.dataset.v=V[v].length>1?'home':['login','hi'].includes(v)?v:'sub';
 document.querySelectorAll('.v').forEach(e=>e.classList.toggle('on',V[v].includes(e.id)));scrollTo(0,0);
}}
function go(v){{if(location.hash==='#'+v)show(v);else location.hash=v}}
function set(n){{me=n;store.set('me',id(n));draw()}}
function route(){{const h=location.hash.slice(1),n=/^h\\d+$/i.test(h)?find(h):-1;if(n>=0){{set(n);show('hi')}}else show(h)}}
$('lf').addEventListener('submit',e=>{{e.preventDefault();const n=find($('traveller').value);if(n<0)return $('err').textContent='اليوزر غير موجود. تأكد منه وجرّب مرة ثانية.';$('err').textContent='';set(n);go('hi')}});
document.addEventListener('click',e=>{{const b=e.target.closest('[data-go]');if(b)go(b.dataset.go)}});
$('todo').addEventListener('change',e=>{{if(e.target.dataset.k)store.set(e.target.dataset.k,e.target.checked?'1':'0')}});
$('out').onclick=()=>{{me=-1;store.set('me','');$('traveller').value='';draw();go('login')}};
addEventListener('hashchange',route);me=find(store.get('me'));draw();route();
const hot=window.claude&&window.claude.hot;
if(hot){{hot.snapshot&&hot.snapshot(()=>({{u:$('traveller').value}}));hot.ready&&hot.ready(d=>{{if(d&&d.u)$('traveller').value=d.u}})}}
}}
</script>
</body>
</html>
'''
page=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1Arabic group-trip website for a study circle. Each traveller enters a username, gets a welcome by name, then sees a framed list of their own duties followed by four rosters for everyone: meals and washing-up, coffee and sweets, prayer and adhan, and short talks. Also shows car groups, trip details and fees. Gulf-coast teal and sand look. Also: trip rota, duty roster.',page)
open(B+'/full.html','w',encoding='utf8').write(page)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda x:print('ERR',x));U='file://'+B+'/full.html'
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path='/tmp/1.png')
    g.fill('#traveller','٥');g.click('#lf button');g.wait_for_timeout(200);print(g.inner_text('#hi h2'))
    g.click('#hi button');g.wait_for_timeout(200);g.screenshot(path='/tmp/2.png',full_page=True);print(g.evaluate('document.documentElement.scrollWidth'),g.locator('.me:visible').count(),len(A[4]))
    for i,v in enumerate(('cars','trip')):
        g.click(f'[data-go={v}]:visible');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/{3+i}.png',full_page=True);g.click('.back:visible');g.wait_for_timeout(150)
    g.click('#out');g.wait_for_timeout(200);assert g.is_visible('#login') and not g.is_visible('#all')
