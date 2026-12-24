# المرحلة 2: الدخول بالكنية ثم ترحيب و6 مربعات. يبني full.html من launch.html + التوزيع في tables.py
import re,os,json,sys,html as H
from tables import *
from playwright.sync_api import sync_playwright as P
B=os.path.dirname(os.path.abspath(__file__))
# كل سيارة قائمة 'الاسم|الكنية'، والسواق أول واحد
CARS=[['شخص 1|أبو محمد','شخص 2|أبو عبدالله','شخص 3|أبو خالد','شخص 4|أبو فهد'],['شخص 5|أبو سعود','شخص 6|أبو ناصر','شخص 7|أبو صالح','شخص 8|أبو إبراهيم'],['شخص 9|أبو علي','شخص 10|أبو يوسف','شخص 11|أبو تركي','شخص 12|أبو أنس']]
SAMPLE=True
MAP=''      # رابط خرائط قوقل لجامع ابن القيم
ALL=[x.split('|') for c in CARS for x in c];NAMES=[a for a,_ in ALL];N=len(ALL);A=assign(N);check(A)
def norm(s):
    s=re.sub('[\u064b-\u0652\u0640\\s]','',s);s=re.sub('[أإآ]','ا',s).replace('ى','ي').replace('ة','ه');return re.sub('^(ابو|ابا|ابي)','',s)
K=[norm(k) for _,k in ALL];assert len(set(K))==N,'فيه كنية مكررة: '+str([k for k in K if K.count(k)>1])
T=['الغداء والعشاء والتسبيع','القهوة والشاهي والحلى','الصلاة والأذان','كلمات بعد الصلاة']
e=H.escape
who=lambda k,d,s:'<br>'.join(f'<span data-p="{i}">{e(NAMES[i])}</span>' for i in range(N) if any(x[:3]==(k,d,s) for x in A[i])) or '—'
def table(cols,rows):
    return '<table><thead><tr>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+f'<th>{r[0]}</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table>'
def pr(f):return [[DAYS[d]]+[f(d,s) if (d,s) in PR else '—' for s in range(3)] for d in range(5)]
two=lambda d:(f'<small>بعد الغداء</small>{who("التسبيع بعد الغداء",d,-1)}' if d else '')+f'<small>بعد العشاء</small>{who("التسبيع بعد العشاء",d,-1)}'
tb=[table(['اليوم','الغداء','العشاء','التسبيع'],[[DAYS[d],who('الغداء',d,-1),who('العشاء',d,-1),two(d)] for d in range(4)]),
table(['اليوم','قهوة وشاهي الصباح','قهوة وشاهي المساء','الحلى مساءً'],[[DAYS[d]]+[who(k,d,-1) for k in('القهوة والشاهي الصباحية','القهوة والشاهي المسائية','الحلى')] for d in range(5)]),
table(['اليوم']+STOPS,pr(lambda d,s:f'<small>إمام</small>{who("إمام",d,s)}<small>مؤذن</small>{who("مؤذن",d,s)}')),
table(['اليوم']+STOPS,pr(lambda d,s:who('كلمة',d,s)))]
notes=['التسبيع فترتين: بعد الغداء وبعد العشاء.','القهوة والشاهي صباح ومساء، والحلى في المساء.','ثلاث وقفات باليوم لأننا مسافرين ونجمع.','كلمة قصيرة بعد كل وقفة صلاة.']
back='<button class="back" type="button" data-go="home">رجوع للمربعات</button>'
tabs=''.join(f'<section class="band v" id="t{i+1}"><div class="in">{back}<h2>{T[i]}</h2><p class="lead">{notes[i]}</p><div class="frame todo" id="todo{i+1}"></div><h3 class="allh">الجدول كامل</h3>{t}</div></section>' for i,t in enumerate(tb))
cars=''.join(f'<div class="car"><h3>سيارة {i+1}</h3><ul>'+''.join(f'<li class="{"" if k else "drv"}"><span data-p="{sum(map(len,CARS[:i]))+k}">{e(x.split("|")[0])}</span><small>{"راكب" if k else "السائق"}</small></li>' for k,x in enumerate(c))+'</ul></div>' for i,c in enumerate(CARS))
def when(x):return DAYS[x[1]]+('، '+STOPS[x[2]] if x[2]>=0 else '')
data=[{'name':NAMES[i],'k':K[i],'todo':[[[x[0],when(x)] for x in sorted(A[i],key=lambda x:(x[1],x[2])) if x[3]==t] for t in range(5)]} for i in range(N)]
L=open(B+'/launch.html',encoding='utf8').read()
head=L[:L.index('<section class="band" id="trip">')]
ticket=re.search(r'<div class="ticket">.*?</div>\n</div></section>',L,re.S)[0][:-len('</div></section>')]
tcss=re.search(r'<style>\s*#trip\{.*?</style>',L,re.S)[0]
fee=re.search(r'<p class="big">(.*?)</p>',L)[1]  # نفس قيمة FEE في launch.py
steps=[('الجمعة، بعد صلاة الجمعة','التجمع عند جامع ابن القيم','كل واحد يروح لسيارته، والسواق يتأكد إن ركابه اكتملوا.'),('الجمعة','الانطلاق من القصيم إلى الشرقية','نمشي سوا.'),('الجمعة','وقفة المغرب والعشاء','في الطريق، نصلي جمعًا.'),('الجمعة','الوصول إلى الشرقية','مكان السكن ينزل هنا قريبًا.'),('الثلاثاء، بعد الظهر','الرجعة إلى القصيم','نصلي الظهر والعصر ثم نمشي.')]
stepsh=''.join(f'<li><span>{a}</span><h3>{b}</h3><p>{c}</p></li>' for a,b,c in steps)
mapb=f'<a class="map" href="{e(MAP)}">افتح موقع جامع ابن القيم بالخرائط</a>' if MAP else '<p class="map off">رابط الموقع على الخرائط ينزل هنا قريبًا</p>'
cult=table(['اليوم','مسؤول المسابقة'],[[DAYS[d],who('المسابقة',d,-1)] for d in range(5)])
S='<svg viewBox="0 0 64 64" aria-hidden="true">'
IC=[S+'<path fill="#fff" d="M10 28h44v14a12 12 0 0 1-12 12H22a12 12 0 0 1-12-12z"/><path fill="#ffb23e" d="M8 20h48v7H8zM28 14h8v5h-8z"/><path fill="#fff" d="M3 31h6v7H3zM55 31h6v7h-6z"/><path fill="#9cc9c6" d="M42 28h12v14a12 12 0 0 1-12 12z"/></svg>',
S+'<path fill="#fff" d="M22 20h20l-4 12c10 6 10 16 6 24H20c-5-8-4-18 6-24z"/><path fill="#ffb23e" d="M22 20l10-14 10 14z"/><path fill="none" stroke="#fff" stroke-width="5" d="M41 30c14-6 16 12 3 18"/><path fill="#fff" d="M24 32L6 22l3-5 18 8z"/><path fill="#9cc9c6" d="M36 32c8 6 8 16 4 24h4c4-8 4-18-6-24z"/></svg>',
S+'<path fill="#fff" d="M12 34c0-12 14-14 18-24 4 10 18 12 18 24v22H12z"/><path fill="#ffb23e" d="M24 56V44c0-5 6-6 6-10 0 4 6 5 6 10v12z"/><path fill="#9cc9c6" d="M52 20h6v36h-6z"/><path fill="#ffb23e" d="M52 20l3-9 3 9z"/></svg>',
S+'<path fill="#fff" d="M8 10h48v32H34L20 55V42H8z"/><path fill="#0b6e7c" d="M16 19h32v4H16zM16 28h22v4H16z"/><path fill="#ffb23e" d="M42 27h6v6h-6z"/></svg>',
S+'<path fill="#fff" d="M24 8h16l18 48H6z"/><path fill="#0b6e7c" d="M30 12h4v8h-4zM29.500 26h5v10h-5zM29 42h6v14h-6z"/><path fill="#ffb23e" d="M50 4a9 9 0 0 1 9 9c0 6-9 14-9 14s-9-8-9-14a9 9 0 0 1 9-9z"/><circle cx="50" cy="13" r="3.500" fill="#0b2a31"/></svg>',
S+'<path fill="#ffb23e" d="M18 8h28v14c0 10-6 17-14 17s-14-7-14-17z"/><path fill="none" stroke="#ffb23e" stroke-width="4" d="M18 13H8c0 10 5 15 11 15M46 13h10c0 10-5 15-11 15"/><path fill="#fff" d="M29 38h6v9h-6zM20 47h24v9H20z"/><path fill="#fff" d="M32 13l2.500 5 5.500.6-4 3.800 1 5.400-5-2.600-5 2.600 1-5.400-4-3.800 5.500-.6z"/></svg>']
TI=[(f't{i+1}',T[i]) for i in range(4)]+[('trip','سير الرحلة'),('culture','الثقافة')]
sub=['','','','','التجمع والسيارات','المسابقات']
tiles=''.join(f'<button type="button" data-go="{v}">{IC[i]}<b>{n}</b><span id="s{i+1}">{sub[i]}</span></button>' for i,(v,n) in enumerate(TI))
CSS='''<style>
.js .v{display:none}.js .v.on{display:block}
.js[data-v=home] header,.js[data-v=sub] header{min-height:0}.js[data-v=home] .title,.js[data-v=sub] .title{display:none}
.sample{background:var(--sun);color:#0b2a31;padding:8px 16px;text-align:center;font-size:15px}
.dark{background:var(--deep);color:#fff}
form{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}form input{border:2px solid #7fc4c2;background:#fff;color:#0b2a31;padding:0 14px;flex:1 1 190px;max-width:340px;font-size:18px}
#err{color:#ffd08a;margin-top:8px;min-height:1.6em}
#home{min-height:70vh}
.hello{text-align:center;padding:14px 12px 20px;max-width:640px;margin:0 auto 26px}.hello p{font-size:20px}.hello h1{font-size:clamp(42px,13vw,72px);overflow-wrap:anywhere}
#tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:760px;margin:auto}
@media(min-width:700px){#tiles{grid-template-columns:repeat(3,minmax(0,1fr))}}
#tiles button{aspect-ratio:1;background:#0b6e7c;color:#fff;border-radius:16px;padding:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;font-weight:400}
#tiles button:active{background:#0d8391}#tiles svg{width:min(38%,76px)}
#tiles b{font:700 clamp(17px,4.900vw,22px)/1.3 "Reem Kufi",Tahoma,sans-serif}#tiles span{color:#ffcf80;font-size:14px;line-height:1.4}
#out{display:block;margin:24px auto 0;background:none;color:#fff;border:1px solid #7fc4c2}
.back{margin-bottom:20px}html:not(.js) .back,html:not(.js) .todo{display:none}
.todo{padding:12px clamp(12px,3vw,24px)}.todo h3{color:#ffcf80}
.todo label{display:flex;gap:12px;align-items:center;min-height:56px;border-bottom:1px solid #2f8b97;cursor:pointer}.todo label:last-child{border:0}
.todo b{font-size:19px}.todo span span{display:block;color:#cdeae7;font-size:15px}
.todo input{appearance:auto;min-height:0;width:24px;height:24px;flex:0 0 24px;margin:0;accent-color:#ffb23e}.todo label:has(:checked) b{text-decoration:line-through}
.allh{margin-top:30px;font-size:24px}
table{width:100%;border-collapse:collapse;margin-top:10px;table-layout:fixed;font-size:15px}
th,td{border-bottom:1px solid var(--line);padding:9px 4px;text-align:start;vertical-align:top;line-height:1.75;overflow-wrap:anywhere}
thead th{background:var(--red);color:#fff;font-size:14px;line-height:1.4;vertical-align:middle}tbody th{color:var(--link);font-size:14px}
td small{display:block;color:var(--mute);font-size:13px;line-height:1.4}
.me{background:var(--sun);color:#0b2a31;font-weight:600;border-radius:4px;padding:1px 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.steps{margin:34px auto 0;max-width:820px}.steps li{border-inline-start:5px solid var(--red);margin-inline-start:9px;padding:0 24px 26px 0;position:relative}.steps li:last-child{border-color:transparent}
.steps li::before{content:"";box-sizing:border-box;position:absolute;top:2px;right:-14px;width:23px;height:23px;border-radius:50%;background:var(--sun);border:5px solid var(--red)}
.steps span{color:var(--mute);font-size:15px}
.map{display:block;max-width:820px;margin:18px auto 0;background:var(--sun);color:#0b2a31;font-weight:600;text-align:center;border-radius:8px;padding:13px;text-decoration:none}.map.off{background:none;color:#cdeae7;border:1px dashed #7fc4c2;font-weight:400}
#carlist{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,225px),1fr));gap:18px;margin-top:20px}
.car{background:#0b6e7c;color:#fff;border-radius:34px 34px 10px 10px;padding:14px 18px 18px}.car h3{text-align:center;margin-bottom:12px}
.car ul{display:grid;grid-template-columns:1fr 1fr;gap:8px}.car li{background:#fff;color:#0b2a31;border-radius:9px 9px 4px 4px;padding:9px;text-align:center}.car small{display:block;font-size:13px;color:#43636a}.car .drv{grid-column:1/-1;background:#ffdf9e}
#culture{min-height:75vh}
footer{background:var(--deep);color:#fff;text-align:center;padding:0 0 26px}
.fee{background:var(--sun);color:#0b2a31;display:flex;justify-content:center;align-items:baseline;gap:14px;padding:14px 16px;margin-bottom:24px;font-size:17px}.fee b{font:700 28px/1.3 "Reem Kufi",Tahoma,sans-serif}.fee small{font-size:16px}
.js:not([data-v=home]) .fee{display:none}
</style><script>document.documentElement.classList.add('js')</script>
</head>'''
JS='''<script>
{
const D=__D__;
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const V={login:['login'],home:['home'],t1:['t1'],t2:['t2'],t3:['t3'],t4:['t4'],trip:['tripv'],culture:['culture']};
let me=-1;
// الكنية: ما تفرق الهمزات والتشكيل والمسافات، ولا أبو/أبا
const norm=s=>String(s||'').replace(/[\\u064b-\\u0652\\u0640\\s]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/^(ابو|ابا|ابي)/,'');
const find=v=>{const k=norm(v);return k?D.findIndex(p=>p.k===k):-1};
function draw(){
 document.querySelectorAll('[data-p]').forEach(e=>e.classList.toggle('me',+e.dataset.p===me));if(me<0)return;const p=D[me];
 $('hiname').textContent=p.name;
 p.todo.forEach((l,t)=>{
  const box=$('todo'+(t+1));box.hidden=!l.length;
  if(t===4)$('s6').textContent=l.length?'عليك مسابقة '+l[0][1]:'مسابقة كل يوم';else $('s'+(t+1)).textContent='عليك '+(l.length===1?'مهمة':l.length===2?'مهمتين':l.length+' مهام');
  box.innerHTML='<h3>المطلوب منك</h3>'+l.map(o=>{const k='k-'+p.k+'-'+o.join('-');return `<label><input type="checkbox" data-k="${esc(k)}"${store.get(k)==='1'?' checked':''}><span><b>${esc(o[0])}</b><span>${esc(o[1])}</span></span></label>`}).join('');
 });
}
function show(v){
 if(me<0)v='login';else if(!V[v]||v==='login')v='home';
 document.documentElement.dataset.v=v==='login'||v==='home'?v:'sub';
 document.querySelectorAll('.v').forEach(e=>e.classList.toggle('on',V[v].includes(e.id)));scrollTo(0,0);
}
function go(v){if(location.hash==='#'+v)show(v);else location.hash=v}
const route=()=>show(location.hash.slice(1));
$('lf').addEventListener('submit',e=>{e.preventDefault();const n=find($('traveller').value);if(n<0){$('err').textContent='ما لقينا هالكنية. اكتبها مثل ما عطيتها مسؤول الرحلة.';return}$('err').textContent='';me=n;store.set('kunya',D[n].k);draw();go('home')});
document.addEventListener('click',e=>{const b=e.target.closest('[data-go]');if(b)go(b.dataset.go)});
document.addEventListener('change',e=>{if(e.target.dataset.k)store.set(e.target.dataset.k,e.target.checked?'1':'0')});
$('out').onclick=()=>{me=-1;store.set('kunya','');$('traveller').value='';draw();go('login')};
addEventListener('hashchange',route);me=find(store.get('kunya'));draw();route();
const hot=window.claude&&window.claude.hot;
if(hot){hot.snapshot&&hot.snapshot(()=>({u:$('traveller').value}));hot.ready&&hot.ready(d=>{if(d&&d.u)$('traveller').value=d.u})}
}
</script>'''.replace('__D__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
page=head.replace('</head>',tcss+CSS)+f'''{'<p class="sample">معاينة: الأسماء والكنى والعدد أمثلة.</p>' if SAMPLE else ''}
<section class="band dark v" id="login"><div class="in"><h2>وش كنيتك؟</h2><p>اكتبها عشان تدخل.</p><form id="lf"><input id="traveller" aria-label="الكنية" placeholder="أبو ..." autocomplete="off"><button>دخول</button></form><p id="err" role="alert"></p></div></section>
<section class="band dark v" id="home"><div class="frame hello"><p>حياك الله يا</p><h1 id="hiname"></h1><p>نورت الرحلة</p></div><div id="tiles">{tiles}</div><button id="out" type="button">مو أنا؟ غيّر الكنية</button></section>
{tabs}
<div class="v" id="tripv"><section class="band dark">{back}{ticket}</div>{mapb}</section><section class="band"><div class="in"><h2>سير الرحلة</h2><ol class="steps">{stepsh}</ol></div></section><section class="band soft"><div class="in"><h2>تقسيم السيارات</h2><div id="carlist">{cars}</div></div></section></div>
<section class="band v" id="culture"><div class="in">{back}<h2>الثقافة</h2><p class="lead">كل يوم مسابقة، وكل يوم شخص يجهزها ويقدمها.</p><div class="frame todo" id="todo5"></div><h3 class="allh">جدول المسابقات</h3>{cult}</div></section>
<footer><div class="fee"><span>رسوم الرحلة</span><b>{fee}</b></div>حلقة حسان بن ثابت</footer>
{JS}
</body>
</html>
'''
page=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1Arabic group-trip website for a study circle. Each traveller types their kunya nickname, gets a large welcome by name, then six big squares: four duty rosters (meals and washing-up, coffee and sweets, prayer and adhan, short talks), the trip route with car groups, and a culture page for contests. Each roster frames the traveller\'s own duties above the full table. Gulf-coast teal and sand look. Also: trip rota, duty roster.',page)
open(B+'/full.html','w',encoding='utf8').write(page)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda x:print('ERR',x));U='file://'+B+'/full.html'
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path='/tmp/1.png')
    g.fill('#traveller','غلط');g.click('#lf button');assert g.inner_text('#err')
    for t in ALL if not SAMPLE else ALL[4:5]:
        g.fill('#traveller',t[1].replace('أ','ا')+' ');g.click('#lf button');g.wait_for_timeout(150);assert g.inner_text('#hiname')==t[0]
        g.screenshot(path='/tmp/2.png',full_page=True)
        for i,v in enumerate(('t1','t3','trip','culture','t2','t4')):
            g.click(f'[data-go={v}]:visible');g.wait_for_timeout(120);g.screenshot(path=f'/tmp/{3+i}.png',full_page=True);assert g.evaluate('document.documentElement.scrollWidth')<=390;assert not g.is_visible('.fee');g.click('.back:visible');g.wait_for_timeout(120)
        assert g.is_visible('.fee')
        g.click('#out');g.wait_for_timeout(120);assert g.is_visible('#login')
print('OK',N)
