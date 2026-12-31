# المرحلة 2: الدخول بالكنية ثم ترحيب و6 مربعات. يبني full.html من launch.html + التوزيع في tables.py
import re,os,json,sys,html as H
from tables import *
from playwright.sync_api import sync_playwright as P
B=os.path.dirname(os.path.abspath(__file__))
# كل سيارة قائمة كنى، والسواق أول واحد. * = مشرف (ما عليه أي مهمة). العائلة تنكتب بعد | 
# واللي كنيته ما تتكرر يدخل بالكنية بس أو معها العائلة، والمتكررة لازم معها العائلة
CARS=[['*أبو البراء','أبو حاتم','أبو ثابت','أبو ياسر','أبو صالح|البريدي'],
['*أبو علي','*أبو فهد','أبو محمد|الصمعاني','أبو جواد','أبو صالح|الثنيان'],
['*أبو طارق','أبو عبدالعزيز','أبو محمد|الربعي','أبو محمد|الجريفاني','أبو عبدالله','أبو ماجد']]
SAMPLE=False
# المهام الشخصية اليومية: (معرف ثابت لا يتغير، الاسم). habit = عادة يكتبها الشخص بنفسه
DAILY=[('witr','الوتر'),('fajr','سنة الفجر'),('sabah','أذكار الصباح'),('masa','أذكار المساء'),('hizb','الحزب اليومي'),('phone','ساعة بدون جوال'),('habit','عادة من صنعك'),('nawm','أذكار النوم'),('salah','أذكار الصلاة')]
MAP=''      # رابط خرائط قوقل لجامع ابن القيم
RAW=[x for c in CARS for x in c];SUP=[x[0]=='*' for x in RAW]
KF=[(x.lstrip('*')+'|').split('|')[:2] for x in RAW];CNT=[sum(k==q for q,_ in KF) for k,_ in KF]
NAMES=[f'{k} {f}'.strip() for k,f in KF];N=len(RAW)
# ترتيب ثابت للتوزيع: نقل واحد بين السيارات ما يغير مهام أحد
ORDER=['أبو حاتم','أبو محمد الربعي','أبو ياسر','أبو صالح البريدي','أبو عبدالعزيز','أبو محمد الصمعاني','أبو جواد','أبو ثابت','أبو صالح الثنيان','أبو محمد الجريفاني','أبو عبدالله','أبو ماجد']
_w=[NAMES.index(x) for x in ORDER];assert sorted(_w)==[i for i in range(N) if not SUP[i]]
_a=assign(len(_w));check(_a);A=[[] for _ in range(N)]
for i,t in zip(_w,_a):A[i]=t
# تعديلات يدوية بعد التوزيع: (المهمة، اليوم، من، إلى)
def move(k,d,x,y):
    p,q=A[NAMES.index(x)],A[NAMES.index(y)];t=[z for z in p if z[0]==k and DAYS[z[1]]==d];assert len(t)==1 and t[0] not in q,(k,d,x,y);p.remove(t[0]);q.append(t[0])
for m in [('التسبيع بعد العشاء','السبت','أبو حاتم','أبو جواد'),
('العشاء','الجمعة','أبو حاتم','أبو محمد الصمعاني'),('الغداء','الجمعة','أبو محمد الصمعاني','أبو حاتم'),
('المسابقة','السبت','أبو حاتم','أبو عبدالله'),('المسابقة','الاثنين','أبو عبدالله','أبو حاتم'),
('الغداء','الجمعة','أبو صالح البريدي','أبو ياسر'),('الغداء','الأحد','أبو ياسر','أبو صالح البريدي'),
('المسابقة','الاثنين','أبو حاتم','أبو ياسر'),('المسابقة','الخميس','أبو ياسر','أبو حاتم'),
('المسابقة','الاثنين','أبو ماجد','أبو ثابت'),('المسابقة','الخميس','أبو ثابت','أبو ماجد'),
# مسابقة أبو حاتم وأبو ماجد السبت
('المسابقة','السبت','أبو عبدالله','أبو حاتم'),('المسابقة','السبت','أبو صالح الثنيان','أبو ماجد'),
('المسابقة','الخميس','أبو حاتم','أبو عبدالله'),('المسابقة','الخميس','أبو ماجد','أبو صالح الثنيان')]:move(*m)
_h,_b=(A[NAMES.index(n)] for n in('أبو حاتم','أبو صالح البريدي'));assert not {x[:3] for x in _h}&{x[:3] for x in _b}  # ما يجتمعون بمهمة
check([A[i] for i in _w])
ALL=[(NAMES[i],NAMES[i]) for i in range(N)]
def norm(s):
    s=re.sub('[\u064b-\u0652\u0640\\s]','',s);s=re.sub('[أإآ]','ا',s).replace('ى','ي').replace('ة','ه');return re.sub('^(ابو|ابا|ابي)','',s)
K=[norm(n) for n in NAMES];AL=[sorted({K[i]}|({norm(KF[i][0])} if CNT[i]==1 else set())) for i in range(N)]
_f=[a for x in AL for a in x];assert len(set(_f))==len(_f),'فيه يوزر مكرر'
DUP=sorted({norm(k) for (k,_),c in zip(KF,CNT) if c>1})
T=['الغداء والعشاء والتسبيع','القهوة والشاهي والحلى','الصلاة والأذان','كلمات بعد الصلاة']
e=H.escape
who=lambda k,d,s:''.join(f'<span data-p="{i}">{e(NAMES[i])}</span>' for i in range(N) if any(x[:3]==(k,d,s) for x in A[i])) or '—'
def table(cols,rows):
    return '<table><thead><tr>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+f'<th>{r[0]}</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table>'
def pr(f):return [[DAYS[d]]+[f(d,s) if (d,s) in PR else '—' for s in range(3)] for d in range(5)]
tb=[table(['اليوم','الغداء','العشاء'],[[DAYS[d],who('الغداء',d,-1),who('العشاء',d,-1)] for d in range(4)])+'<h3 class="allh">جدول التسبيع</h3>'+table(['اليوم','بعد الغداء','بعد العشاء'],[[DAYS[d],who('التسبيع بعد الغداء',d,-1),who('التسبيع بعد العشاء',d,-1)] for d in range(4)]),
table(['اليوم','قهوة وشاهي الصباح','قهوة وشاهي المساء','الحلى مساءً'],[[DAYS[d]]+[who(k,d,-1) for k in('القهوة والشاهي الصباحية','القهوة والشاهي المسائية','الحلى')] for d in range(5)]),
table(['اليوم']+STOPS,pr(lambda d,s:f'<small>إمام</small>{who("إمام",d,s)}<small>مؤذن</small>{who("مؤذن",d,s)}')),
table(['اليوم']+STOPS,pr(lambda d,s:who('كلمة',d,s)))]
notes=['التسبيع فترتين: بعد الغداء وبعد العشاء.','القهوة والشاهي صباح ومساء، والحلى في المساء.','ثلاث وقفات باليوم لأننا مسافرين ونجمع.','كلمة قصيرة بعد كل وقفة صلاة.']
back='<button class="back" type="button" data-go="home">رجوع للمربعات</button>'
tabs=''.join(f'<section class="band v" id="t{i+1}"><div class="in">{back}<h2>{T[i]}</h2><p class="lead">{notes[i]}</p><div class="frame todo" id="todo{i+1}"></div><h3 class="allh">{"جدول الغداء والعشاء" if i==0 else "الجدول كامل"}</h3>{t}</div></section>' for i,t in enumerate(tb))
cars=''.join(f'<div class="car"><h3>سيارة {i+1}</h3><ul>'+''.join(f'<li class="{"" if k else "drv"}"><span data-p="{sum(map(len,CARS[:i]))+k}">{e(NAMES[sum(map(len,CARS[:i]))+k])}</span><small>{"السائق" if not k else "مشرف" if x[0]=="*" else "راكب"}</small></li>' for k,x in enumerate(c))+'</ul></div>' for i,c in enumerate(CARS))
def when(x):return DAYS[x[1]]+('، '+STOPS[x[2]] if x[2]>=0 else '')
data=[{'name':NAMES[i],'k':K[i],'a':AL[i],'sup':SUP[i],'todo':[[[x[0],when(x)] for x in sorted(A[i],key=lambda x:(x[1],x[2])) if x[3]==t] for t in range(5)]} for i in range(N)]
L=open(B+'/launch.html',encoding='utf8').read()
L=re.sub(r'<!--path-->.*?<!--/path-->\n','',L,flags=re.S)
i,j=L.index('<style>\n#front'),L.index('<style>\n#trip');L=L[:i]+L[j:]+L[i:j]  # أقسام التدشين ما تدخل هنا
head=L[:L.index('<section class="band" id="trip">')]
# واجهة الدخول: شعار أُوال مكان الرسمة وبرواز الاسم
head=re.sub(r'<header>\s*<svg.*?</svg>','<header id="top">',head,count=1,flags=re.S)
head=re.sub(r'<div class="frame title">.*?</div>\n','',head,count=1,flags=re.S)
head=head.replace('</header>','</header>\n<div class="poster"><img src="awal.webp" width="1296" height="1728" alt="شعار رحلة أُوال: ﴿والذين جاهدوا فينا لنهدينهم سبلنا﴾، الشرقية - الدمام، من 29 / 7 إلى 3 / 8 / 1448 هـ"></div>',1)
ticket=re.search(r'<div class="ticket">.*?</div>\n</div></section>',L,re.S)[0][:-len('</div></section>')]
tcss=re.search(r'<style>\s*#trip\{.*?</style>',L,re.S)[0]
fee=re.search(r"^FEE='(\d+)'",open(B+'/launch.py',encoding='utf8').read(),re.M)[1]+' <small>ريال</small>'  # نفس قيمة FEE في launch.py
steps=[('الخميس 7 يناير، بعد الظهر','التجمع عند جامع ابن القيم','كل واحد يروح لسيارته، والسواق يتأكد إن ركابه اكتملوا.'),('الخميس','الانطلاق من القصيم إلى الشرقية','نمشي سوا.'),('الخميس','وقفة المغرب والعشاء','في الطريق، نصلي جمعًا.'),('الخميس','الوصول إلى الشرقية','مكان السكن ينزل هنا قريبًا.'),('الاثنين 11 يناير، بعد الظهر','الرجعة إلى القصيم','نصلي الظهر والعصر ثم نمشي.')]
stepsh=''.join(f'<li><span>{a}</span><h3>{b}</h3><p>{c}</p></li>' for a,b,c in steps)
mapb=f'<a class="map" href="{e(MAP)}">افتح موقع جامع ابن القيم بالخرائط</a>' if MAP else '<p class="map off">رابط الموقع على الخرائط ينزل هنا قريبًا</p>'
cult=table(['اليوم','مسؤولين المسابقة'],[[DAYS[d],who('المسابقة',d,-1)] for d in range(5)])
S='<svg viewBox="0 0 64 64" aria-hidden="true">'
IC=[S+'<path fill="#fff" d="M10 28h44v14a12 12 0 0 1-12 12H22a12 12 0 0 1-12-12z"/><path fill="#ffb23e" d="M8 20h48v7H8zM28 14h8v5h-8z"/><path fill="#fff" d="M3 31h6v7H3zM55 31h6v7h-6z"/><path fill="#9cc9c6" d="M42 28h12v14a12 12 0 0 1-12 12z"/></svg>',
S+'<path fill="#fff" d="M22 20h20l-4 12c10 6 10 16 6 24H20c-5-8-4-18 6-24z"/><path fill="#ffb23e" d="M22 20l10-14 10 14z"/><path fill="none" stroke="#fff" stroke-width="5" d="M41 30c14-6 16 12 3 18"/><path fill="#fff" d="M24 32L6 22l3-5 18 8z"/><path fill="#9cc9c6" d="M36 32c8 6 8 16 4 24h4c4-8 4-18-6-24z"/></svg>',
S+'<path fill="#fff" d="M12 34c0-12 14-14 18-24 4 10 18 12 18 24v22H12z"/><path fill="#ffb23e" d="M24 56V44c0-5 6-6 6-10 0 4 6 5 6 10v12z"/><path fill="#9cc9c6" d="M52 20h6v36h-6z"/><path fill="#ffb23e" d="M52 20l3-9 3 9z"/></svg>',
S+'<path fill="#fff" d="M8 10h48v32H34L20 55V42H8z"/><path fill="#0b6e7c" d="M16 19h32v4H16zM16 28h22v4H16z"/><path fill="#ffb23e" d="M42 27h6v6h-6z"/></svg>',
S+'<path fill="#fff" d="M24 8h16l18 48H6z"/><path fill="#0b6e7c" d="M30 12h4v8h-4zM29.500 26h5v10h-5zM29 42h6v14h-6z"/><path fill="#ffb23e" d="M50 4a9 9 0 0 1 9 9c0 6-9 14-9 14s-9-8-9-14a9 9 0 0 1 9-9z"/><circle cx="50" cy="13" r="3.500" fill="#0b2a31"/></svg>',
S+'<path fill="#ffb23e" d="M18 8h28v14c0 10-6 17-14 17s-14-7-14-17z"/><path fill="none" stroke="#ffb23e" stroke-width="4" d="M18 13H8c0 10 5 15 11 15M46 13h10c0 10-5 15-11 15"/><path fill="#fff" d="M29 38h6v9h-6zM20 47h24v9H20z"/><path fill="#fff" d="M32 13l2.500 5 5.500.6-4 3.800 1 5.400-5-2.600-5 2.600 1-5.400-4-3.800 5.500-.6z"/></svg>']
TI=[(f't{i+1}',T[i]) for i in range(4)]+[('trip','تقسيم السيارات'),('culture','الثقافة')]
sub=['','','','','السيارات وسير الرحلة','المسابقات']
tiles=''.join(f'<button type="button" data-go="{v}">{IC[i]}<b>{n}</b><span id="s{i+1}">{sub[i]}</span></button>' for i,(v,n) in enumerate(TI))
tiles='<button type="button" class="wide" data-go="daily">'+S+'<path fill="#fff" d="M12 8h40v50H12z"/><path fill="#ffb23e" d="M22 4h20v9H22z"/><path fill="none" stroke="#0b6e7c" stroke-width="4" d="M18 25l4 4 7-8M18 42l4 4 7-8"/><path fill="#9cc9c6" d="M34 23h13v4H34zM34 40h13v4H34z"/></svg><div><b>مهامي اليومية</b><span id="s7"></span><i class="bar"><i id="b7"></i></i></div></button>'+tiles
CSS='''<style>
.js .v{display:none}.js .v.on{display:block}
.js[data-v=home] header,.js[data-v=sub] header{min-height:0}.js[data-v=home] .title,.js[data-v=sub] .title{display:none}
.sample{background:var(--sun);color:#0b2a31;padding:8px 16px;text-align:center;font-size:15px}
.dark{background:var(--deep);color:#fff}
form{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}form input{border:2px solid #7fc4c2;background:#fff;color:#0b2a31;padding:0 14px;flex:1 1 190px;max-width:340px;font-size:18px}
#err{color:#ffd08a;margin-top:8px;min-height:1.6em}
#top{min-height:0}.poster{background:#fff}.poster img{display:block;width:100%;max-width:600px;height:auto;aspect-ratio:864/1040;object-fit:cover;object-position:bottom;margin:auto}.js:not([data-v=login]) .poster{display:none}
.js[data-v=login] #top .top::after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='12'%3E%3Cpath fill='%23fff' d='M0 12V9c6 0 6-7 12-7s6 7 12 7v3z'/%3E%3Cpath fill='none' stroke='%237fd0ca' stroke-width='2' d='M0 9c6 0 6-7 12-7s6 7 12 7'/%3E%3C/svg%3E")}
@media(min-width:601px){.poster img{-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}}
#home{min-height:70vh}
.hello{text-align:center;padding:14px 12px 20px;max-width:640px;margin:0 auto 26px}.hello p{font-size:20px}.hello h1{font-size:clamp(42px,13vw,72px);overflow-wrap:anywhere}
#tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:760px;margin:auto}
@media(min-width:700px){#tiles{grid-template-columns:repeat(3,minmax(0,1fr))}}
#tiles button,#tiles a{aspect-ratio:1;text-decoration:none;background:#0b6e7c;color:#fff;border-radius:16px;padding:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;font-weight:400}
#tiles button:active{background:#0d8391}#tiles svg{width:min(38%,76px)}
#tiles b{font:700 clamp(17px,4.900vw,22px)/1.3 "Reem Kufi",Tahoma,sans-serif}#tiles span{color:#ffcf80;font-size:14px;line-height:1.4}
#tiles .wide{grid-column:1/-1;aspect-ratio:auto;flex-direction:row;justify-content:start;text-align:start;gap:18px;padding:18px 20px;border:2px solid #ffb23e}#tiles .wide svg{width:58px;flex:none}#tiles .wide div{flex:1}#tiles .wide b{display:block;font-size:23px}
.bar{display:block;height:10px;border-radius:5px;background:#073f4c;margin-top:8px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:#ffb23e;border-radius:5px}
#daily{min-height:75vh}#daily .top2{display:flex;justify-content:space-between;align-items:end;gap:12px}#dcount{font:700 30px/1.1 "Reem Kufi",Tahoma,sans-serif;color:var(--link);flex:none}
#daily .bar{background:var(--line);height:14px;margin:8px 0 20px}#daily .bar i{border-radius:7px}
#dlist{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:10px}
#dlist label{display:flex;gap:14px;align-items:center;min-height:60px;padding:8px 16px;background:var(--soft);border-radius:10px;font-size:19px;font-weight:600;cursor:pointer}
#dlist input[type=checkbox]{appearance:none;-webkit-appearance:none;width:32px;height:32px;min-height:0;flex:none;margin:0;border:2.5px solid #0b6e7c;border-radius:8px;background:#fff}
#dlist input[type=checkbox]:checked{background:#0b6e7c url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='none' stroke='%23fff' stroke-width='3.500' d='M5 12l5 5 9-10'/%3E%3C/svg%3E") center/24px no-repeat}
#dlist label:has(:checked){background:var(--sun);color:#0b2a31}
#hbox b{display:block}#hbox input{width:100%;border:2px solid #0b6e7c;background:#fff;color:#0b2a31;padding:0 14px;font-size:17px;margin-top:6px}#hbox{margin-top:24px;display:block}
#dmsg{min-height:1.7em;margin-top:14px;font-weight:600;font-size:18px;color:var(--link)}
#week{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:16px 0 14px}#week button{background:var(--chip);color:var(--ink);padding:8px 2px;min-height:62px;font-size:14px;font-weight:600;line-height:1.3;border:2px solid transparent}#week b{display:block;font-size:16px;margin-top:2px}#week .full{background:#0b6e7c;color:#fff}#week button[aria-pressed=true]{border-color:#ffb23e;background:var(--sun);color:#0b2a31}#week button:disabled{opacity:.5;cursor:default}
#dlock{text-align:center;padding:30px 16px;margin-top:18px}#dlock svg{width:84px}#dlock h3{font-size:26px;margin:10px 0 4px}#dlock[hidden],#dopen[hidden]{display:none}#tiles .wide.lock{border-color:#7fc4c2;background:#0a4f5c}#tiles .wide.lock .bar{display:none}
.priv{color:var(--mute);font-size:15px;margin-top:20px}
#out{display:block;margin:24px auto 0;background:none;color:#fff;border:1px solid #7fc4c2}
.back{position:fixed;inset:auto 0 0;z-index:5;width:100%;min-height:72px;padding-bottom:env(safe-area-inset-bottom,0px);border-radius:14px 14px 0 0;font-size:24px;box-shadow:0 -4px 0 #073f4c}.js[data-v=sub] body{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))}html:not(.js) .back,html:not(.js) .todo{display:none}
.todo{padding:12px clamp(12px,3vw,24px)}.todo h3{color:#ffcf80}
.todo label{display:flex;gap:12px;align-items:center;min-height:56px;border-bottom:1px solid #2f8b97;cursor:pointer}.todo label:last-child{border:0}
.todo b{font-size:19px}.todo span span{display:block;color:#cdeae7;font-size:15px}
.todo input{appearance:auto;min-height:0;width:24px;height:24px;flex:0 0 24px;margin:0;accent-color:#ffb23e}.todo label:has(:checked) b{text-decoration:line-through}
.allh{margin-top:30px;font-size:24px}
table{width:100%;border-collapse:collapse;margin-top:10px;table-layout:fixed;font-size:15px}
th,td{border-bottom:1px solid var(--line);padding:9px 4px;text-align:start;vertical-align:top;line-height:1.75;overflow-wrap:anywhere}
thead th{background:var(--red);color:#fff;font-size:14px;line-height:1.4;vertical-align:middle}tbody th{color:var(--link);font-size:14px}#t1 th:first-child{width:22%}#t1 td{padding-inline:5px}
td [data-p]{display:block;line-height:1.35;margin:0 0 7px;padding:5px 7px;border-radius:7px;background:var(--chip);font-size:14px}
td small{display:block;color:var(--mute);font-size:13px;line-height:1.4}
:root{--chip:#dcefec}@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--chip:#17505c}}:root[data-theme=dark]{--chip:#17505c}
.me,td .me{background:var(--sun);color:#0b2a31;font-weight:600;border-radius:4px;padding:5px 7px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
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
const D=__D__,DUP=__DUP__;
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const V={daily:['daily'],login:['login'],home:['home'],t1:['t1'],t2:['t2'],t3:['t3'],t4:['t4'],trip:['tripv'],culture:['culture']};
let me=-1;
// الكنية: ما تفرق الهمزات والتشكيل والمسافات، ولا أبو/أبا
const norm=s=>String(s||'').replace(/[\\u064b-\\u0652\\u0640\\s]/g,'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/^(ابو|ابا|ابي)/,'');
const find=v=>{const k=norm(v);return k?D.findIndex(p=>p.a.includes(k)):-1};
function draw(){
 document.querySelectorAll('[data-p]').forEach(e=>e.classList.toggle('me',+e.dataset.p===me));if(me<0)return;const p=D[me];
 $('hiname').textContent=p.name;
 p.todo.forEach((l,t)=>{
  const box=$('todo'+(t+1));box.hidden=!l.length;
  if(t===4)$('s6').textContent=l.length?'عليك مسابقة '+l[0][1]:'مسابقة كل يوم';else if(p.sup)$('s'+(t+1)).textContent='شف الجدول';else $('s'+(t+1)).textContent='عليك '+(l.length===1?'مهمة':l.length===2?'مهمتين':l.length+' مهام');
  box.innerHTML='<h3>المطلوب منك</h3>'+l.map(o=>{const k='k-'+p.k+'-'+o.join('-');return `<label><input type="checkbox" data-k="${esc(k)}"${store.get(k)==='1'?' checked':''}><span><b>${esc(o[0])}</b><span>${esc(o[1])}</span></span></label>`}).join('');
 });
}
// المهام اليومية: مقفلة لين ظهر الخميس 7 يناير بتوقيت السعودية، ثم 5 أيام. اليوم يبدأ 3 الفجر (= منتصف الليل UTC)
const DL=__DL__,TD=__DAYS__,T0=Date.UTC(2027,0,7),OPEN=T0+9*36e5;
const opened=()=>Date.now()>=OPEN,today=()=>Math.max(0,Math.min(TD.length-1,Math.floor((Date.now()-T0)/864e5)));
let sel=-1,shown='';
const dk=d=>'d-'+D[me].k+'-2027-1-'+(7+d);
const got=d=>{try{const a=JSON.parse(store.get(dk(d))||'[]');return Array.isArray(a)?DL.map(x=>x[0]).filter(i=>a.includes(i)):[]}catch(e){return []}};
const hk=()=>'habit-'+D[me].k,state=()=>me+'/'+opened()+'/'+today();
function stats(){
 const t=DL.length,o=opened(),n=o?got(today()).length:0,c=o?got(sel).length:0;
 $('s7').textContent=!o?'مقفلة، تفتح ظهر الخميس 7 يناير':n===t?'كملت يومك':'سويت '+n+' من '+t+' اليوم';$('b7').style.width=n/t*100+'%';$('db').style.width=c/t*100+'%';
 $('dcount').textContent=o?c+' من '+t:'';$('dmsg').textContent=o&&c===t?'ما شاء الله، كملت يوم '+TD[sel]+'.':'';
 $('week').innerHTML=TD.map((x,d)=>`<button type="button" data-day="${d}" aria-pressed="${d===sel}"${d>today()?' disabled':''} class="${o&&got(d).length===t?'full':''}">${x}<b>${d>today()?'—':got(d).length+'/'+t}</b></button>`).join('');
}
function daily(){
 if(me<0)return;const o=opened();if(shown!==state()||sel<0)sel=today();shown=state();
 $('dlock').hidden=o;$('dopen').hidden=!o;document.querySelector('.wide').classList.toggle('lock',!o);
 if(o){const g=got(sel),h=store.get(hk())||'';
 $('dlist').innerHTML=DL.map(([i,n])=>`<label><input type="checkbox" data-d="${i}"${g.includes(i)?' checked':''}><span${i==='habit'?' id="hl"':''}>${esc(i==='habit'&&h?h:n)}</span></label>`).join('');
 if(document.activeElement!==$('hname'))$('hname').value=h;}
 stats();
}
$('week').addEventListener('click',e=>{const b=e.target.closest('[data-day]');if(b&&!b.disabled){sel=+b.dataset.day;daily()}});
$('dlist').addEventListener('change',e=>{const i=e.target.dataset.d;if(!i)return;const a=got(sel).filter(x=>x!==i);if(e.target.checked)a.push(i);store.set(dk(sel),JSON.stringify(a));stats()});
$('hname').addEventListener('input',e=>{const v=e.target.value.trim();store.set(hk(),v);$('hl').textContent=v||DL.find(x=>x[0]==='habit')[1]});
const fresh=()=>{if(me>=0&&shown!==state())daily()};
setInterval(fresh,20000);document.addEventListener('visibilitychange',fresh);
function show(v){
 daily();
 if(me<0)v='login';else if(!V[v]||v==='login')v='home';
 document.documentElement.dataset.v=v==='login'||v==='home'?v:'sub';
 document.querySelectorAll('.v').forEach(e=>e.classList.toggle('on',V[v].includes(e.id)));scrollTo(0,0);
}
function go(v){if(location.hash==='#'+v)show(v);else location.hash=v}
const route=()=>show(location.hash.slice(1));
$('lf').addEventListener('submit',e=>{e.preventDefault();const n=find($('traveller').value);if(n<0){$('err').textContent=DUP.includes(norm($('traveller').value))?'فيه أكثر من واحد بهالكنية. زد اسم العائلة بعدها.':'ما لقينا هالكنية. اكتبها مثل ما عطيتها مسؤول الرحلة.';return}$('err').textContent='';me=n;store.set('kunya',D[n].k);draw();go('home')});
document.addEventListener('click',e=>{const b=e.target.closest('[data-go]');if(b)go(b.dataset.go)});
document.addEventListener('change',e=>{if(e.target.dataset.k)store.set(e.target.dataset.k,e.target.checked?'1':'0')});
$('out').onclick=()=>{me=-1;store.set('kunya','');$('traveller').value='';draw();go('login')};
addEventListener('hashchange',route);me=find(store.get('kunya'));draw();route();
const hot=window.claude&&window.claude.hot;
if(hot){hot.snapshot&&hot.snapshot(()=>({u:$('traveller').value}));hot.ready&&hot.ready(d=>{if(d&&d.u)$('traveller').value=d.u})}
}
</script>'''.replace('__DUP__',json.dumps(DUP,ensure_ascii=False)).replace('__DAYS__',json.dumps(DAYS,ensure_ascii=False)).replace('__DL__',json.dumps(DAILY,ensure_ascii=False)).replace('__D__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
page=head.replace('</head>',tcss+CSS)+f'''{'<p class="sample">معاينة: الأسماء والكنى والعدد أمثلة.</p>' if SAMPLE else ''}
<section class="band dark v" id="login"><div class="in"><h2>وش كنيتك؟</h2><p>اكتبها عشان تدخل.</p><form id="lf"><input id="traveller" aria-label="الكنية" placeholder="أبو ..." autocomplete="off"><button>دخول</button></form><p id="err" role="alert"></p></div></section>
<section class="band dark v" id="home"><div class="frame hello"><p>حياك الله يا</p><h1 id="hiname"></h1><p>نورت الرحلة</p></div><div id="tiles">{tiles}<a class="wide" href="awal.html">{S}<path fill="#ffb23e" d="M44 6a9 9 0 1 1 0 18 9 9 0 0 1 0-18z"/><path fill="#fff" d="M28 10v30H8C10 26 17 16 28 10zM32 16c8 6 13 14 14 24H32z"/><path fill="#9cc9c6" d="M4 44h56l-8 12H12z"/></svg><div><b>عن الرحلة</b><span>الفقرات والمتطلبات والأهداف والميزانية</span></div></a></div><button id="out" type="button">مو أنا؟ غيّر الكنية</button><div id="notify" hidden></div></section>
{tabs}
<div class="v" id="tripv"><section class="band soft"><div class="in">{back}<h2>تقسيم السيارات</h2><div id="carlist">{cars}</div></div></section><section class="band"><div class="in"><h2>سير الرحلة</h2><ol class="steps">{stepsh}</ol></div></section><section class="band dark">{ticket}</div>{mapb}</section></div>
<section class="band v" id="culture"><div class="in">{back}<h2>الثقافة</h2><p class="lead">كل يوم مسابقة، وكل يوم اثنين يجهزونها ويقدمونها.</p><div class="frame todo" id="todo5"></div><h3 class="allh">جدول المسابقات</h3>{cult}</div></section>
<section class="band v" id="daily"><div class="in">{back}<div class="top2"><h2>مهامي اليومية</h2><span id="dcount"></span></div>
<div class="frame" id="dlock"><svg viewBox="0 0 64 64" aria-hidden="true"><path fill="none" stroke="#fff" stroke-width="6" d="M19 30V20a13 13 0 0 1 26 0v10"/><rect x="11" y="28" width="42" height="30" rx="6" fill="#ffb23e"/><path fill="#0b2a31" d="M32 37a4.500 4.500 0 0 1 2.500 8.200V51h-5v-5.800A4.500 4.500 0 0 1 32 37z"/></svg><h3>تفتح ظهر الخميس 7 يناير</h3><p>مع بداية السفرة، ولكل يوم من أيامها قائمته.</p></div>
<div id="dopen" hidden><div id="week"></div><div class="bar"><i id="db"></i></div><div id="dlist"></div><p id="dmsg" role="status"></p>
<label id="hbox"><b>وش العادة اللي بتلتزم فيها؟</b><input type="text" id="hname" maxlength="50" placeholder="مثال: أقرأ 5 صفحات" autocomplete="off"></label>
<p class="priv">اليوم الجديد يفتح الساعة 3 الفجر. محفوظة في جوالك أنت، وما يشوفها غيرك.</p></div></div></section>
<footer><div class="fee"><span>رسوم الرحلة</span><b>{fee}</b></div>حلقة حسان بن ثابت</footer>
{JS}
<script src="notify.js" defer></script>
</body>
</html>
'''
page=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1Arabic group-trip website for a study circle. Each traveller types their kunya nickname, gets a large welcome by name, then a personal daily habit checklist that renews each day and six big squares: four duty rosters (meals and washing-up, coffee and sweets, prayer and adhan, short talks), the trip route with car groups, and a culture page for contests. Each roster frames the traveller\'s own duties above the full table. Gulf-coast teal and sand look. Also: trip rota, duty roster.',page)
open(B+'/full.html','w',encoding='utf8').write(page);open(B+'/index.html','w',encoding='utf8').write(page)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda x:print('ERR',x));U='file://'+B+'/full.html'
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path='/tmp/1.png',full_page=True)
    for w in('غلط','أبو محمد','ابو صالح'):g.fill('#traveller',w);g.click('#lf button');print(w,':',g.inner_text('#err'))
    for t in ALL:
        g.fill('#traveller',t[1].replace('أ','ا')+' ');g.click('#lf button');g.wait_for_timeout(150);assert g.inner_text('#hiname')==t[0]
        g.screenshot(path='/tmp/2.png',full_page=True)
        for i,v in enumerate(('t1','t3','trip','culture','t2','t4')):
            g.click(f'[data-go={v}]:visible');g.wait_for_timeout(120);g.screenshot(path=f'/tmp/{3+i}.png',full_page=True);assert g.evaluate('document.documentElement.scrollWidth')<=390;assert not g.is_visible('.fee');g.click('.back:visible');g.wait_for_timeout(120)
        assert g.is_visible('.fee')
        from datetime import datetime as DT
        if t is not ALL[1]:
            g.click('#out');g.wait_for_timeout(120);assert g.is_visible('#login');continue
        C=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Riyadh');q=C.new_page();q.on('pageerror',lambda x:print('ERR',x))
        q.clock.install(time=DT.fromisoformat('2027-01-07T11:59:00+03:00'));q.goto(U,wait_until='domcontentloaded')
        q.fill('#traveller',t[1]);q.click('#lf button');q.screenshot(path='/tmp/20.png',full_page=True);q.click('[data-go=daily]');q.wait_for_selector('#daily',state='visible');assert q.is_visible('#dlock') and not q.is_visible('#dopen');q.screenshot(path='/tmp/21.png')
        q.clock.fast_forward('02:00');assert q.is_visible('#dopen') and not q.is_visible('#dlock') and q.locator('#week button:disabled').count()==4
        for z in('masa','nawm'):q.check(f'[data-d={z}]')
        q.fill('#hname','أقرأ 5 صفحات');assert q.inner_text('#dcount')=='2 من 9'
        q.clock.fast_forward('14:00:00');assert q.inner_text('#dcount')=='2 من 9'   # 2 الفجر: لسا الخميس
        q.clock.fast_forward('02:00:00');assert q.inner_text('#dcount')=='0 من 9' and q.inner_text('#hl')=='أقرأ 5 صفحات' and q.locator('#week button:disabled').count()==3
        for x in q.locator('#dlist input').all():x.check()
        assert q.inner_text('#dmsg');q.click('[data-day="0"]');assert q.inner_text('#dcount')=='2 من 9';q.reload(wait_until='domcontentloaded');assert q.inner_text('#dcount')=='9 من 9';q.click('[data-day="1"]')
        for z in('hizb','phone','salah'):q.uncheck(f'[data-d={z}]')
        q.screenshot(path='/tmp/22.png',full_page=True);assert q.evaluate('document.documentElement.scrollWidth')<=390
        q.clock.fast_forward(864000000);assert q.locator('#week button:disabled').count()==0;print('daily ok')
        g.click('#out');g.wait_for_timeout(120);assert g.is_visible('#login')
print('OK',N)
