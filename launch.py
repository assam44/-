# يبني صفحة «عن الرحلة» (التدشين بدون التسجيل): awal.html و trip.pdf و cover.jpg. الصفحة الرئيسية index.html من full.py. غيّر القيم هنا فقط
import re,os,base64
from playwright.sync_api import sync_playwright as P
NAME='أُوال'
DEST='الشرقية'
DATE=''          # مثال: '8 يناير' (تاريخ جمعة المشية)
DATE_BACK=''     # مثال: '12 يناير'
PHONE=''        # اختياري: رقم المسؤول مثل 9665xxxxxxxx (بيكون ظاهر للكل). فاضي = يختار هو المحادثة
FORM=('1FAIpQLSeF6o8dwxQJUiNPedyQBPvBk8zSBAW5d2PznmtY3RBlWpS63g','entry.43130840','entry.306637025')         # نموذج قوقل: ('معرف النموذج','entry.رقم الاسم','entry.رقم الكنية'). فاضي = رسالة واتساب
# مجموع اللي وصل فعليًا بالريال: زده كل ما حوّل واحد (المبالغ تختلف)، والبار يمشي لحاله
GOT=5800
DEFICIT=7000
FEES=6000  # مجموع رسوم الطلاب
COSTS=[('السكن',3200),('البنزين',2000),('الغذاء',2000),('المفرحات',400),('اللانش',800),('الفعاليات',3000)]
FEE='500'           # مثال: '350'
B=os.path.dirname(os.path.abspath(__file__));URL='https://assam44.github.io/-/'
s=open(B+'/src.html',encoding='utf8').read()
css=re.search(r'<style>(.*?)</style>',s,re.S)[1]
hcss=re.search(r'<style>\s*header\{.*?</style>',s,re.S)[0]
svg=re.search(r'<svg viewBox="0 0 1200 640".*?</svg>',s,re.S)[0]
fonts=re.search(r'<link rel="stylesheet"[^>]*>',s)[0]
img=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'{B}/{n}.webp','rb').read()).decode()
fee=f'<p class="big">{FEE} <small>ريال</small></p><p>حوّلها لمسؤول الرحلة عشان يتأكد مكانك.</p>' if FEE else '<p class="big">قريبًا</p><p>بنعلن المبلغ هنا، وبالتحويل يتأكد مكانك.</p>'
desc=f'من القصيم إلى {DEST}. من الخميس 29 رجب إلى الاثنين 3 شعبان 1448.'
soon=[('جداول المهام الأربعة','الغداء والعشاء والتسبيع، القهوة والشاهي والحلى، الصلاة والأذان، وكلمات بعد الصلاة'),('تقسيم السيارات','مين يركب مع مين'),('برنامج كل يوم','من الخميس إلى الاثنين'),('صفحتك الخاصة','تدخل بكنيتك وتشوف المطلوب منك')]
# الدوائر: (الاسم، ملف الصورة في img/، سطر إضافي)
SEA=[('اللانش','launch'),('الدونات','donut'),('الشراع','parasail')]
LAND=[('الاستضافات','hosting'),('المسابقات اليومية','contest'),('زيارة علمية','science'),('زيارة تاريخية','history'),('زيارة صناعية','factory'),('كارتنق','karting'),('ترامبولين','trampoline'),('الرايات','flags'),('بولينق','bowling')]
NEEDS=[('شنطة ملابس','bag','من الخميس إلى الاثنين'),('ملابس شتوية','warm','خذ حذرك من البرد'),('قميص نوم','thobe'),('ملابس سباحة','swim')]
circles=lambda L:'<ul class="cc">'+''.join(f'<li><img src="img/{x[1]}.webp" width="400" height="400" alt="" ><b>{x[0]}</b>'+(f'<span>{x[2]}</span>' if len(x)>2 else '')+'</li>' for x in L)+'</ul>'
path=''
V='<svg viewBox="0 0 64 64" aria-hidden="true">'
GOALS=[('الانضباط','<circle cx="32" cy="34" r="22" fill="#fff"/><circle cx="32" cy="34" r="22" fill="none" stroke="#ffb23e" stroke-width="4"/><path fill="#ffb23e" d="M27 4h10v8H27zM50 11l6 6-4 4-6-6z"/><path fill="none" stroke="#073f4c" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round" d="M32 20v14l9 6"/>'),
('مجاهدة النفس','<path fill="#9cc9c6" d="M2 56l20-32 12 18 8-12 20 26z"/><path fill="#fff" d="M10 56l24-42 24 42z"/><path fill="#9cc9c6" d="M34 14l24 42H40z"/><path fill="none" stroke="#073f4c" stroke-width="3" stroke-dasharray="4 4" d="M18 54c10-4 20-4 14-12s4-8 2-16"/><path stroke="#ffb23e" stroke-width="3" d="M34 15V2"/><path fill="#ffb23e" d="M35 2l14 5-14 5z"/>'),
('بناء العادات','<path fill="#fff" d="M4 44h16v14H4zM24 32h16v26H24zM44 20h16v38H44z"/><path fill="#9cc9c6" d="M4 44h16v5H4zM24 32h16v5H24zM44 20h16v5H44z"/><path fill="none" stroke="#ffb23e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" d="M6 32L24 18l8 4L50 6M40 5h11v11"/>')]
li=lambda L:''.join(f'<li><h3>{a}</h3>'+(f'<p>{b}</p>' if b else '')+'</li>' for a,b in L)
GOALH='<ul id="goals">'+''.join(f'<li>{V}{c}</svg><b>{n}</b></li>' for n,c in GOALS)+'</ul>'
TOTAL=sum(c for _,c in COSTS);left=GOT;st=[]
for n,c in COSTS:
    g=min(left,c);left-=g;st.append((n,c,g))
cur=next((k for k,(n,c,g) in enumerate(st) if g<c),None)
CAR='<svg class="mv" viewBox="0 0 74 36" aria-hidden="true"><path fill="#fff" d="M0 26l6-15 12-11h34l10 11h12v15z"/><path fill="#0b6e7c" d="M12 11l8-7h12v7zM36 4h14l6 7H36z"/><circle cx="16" cy="28" r="7" fill="#ffb23e"/><circle cx="58" cy="28" r="7" fill="#ffb23e"/></svg>'
road=''.join(f'<li class="{"ok" if g==c else "now" if k==cur else ""}" style="--p:{g/c*100:.1f}%;--k:{k}"><i><u></u>{CAR if k==cur else ""}</i><div><h3>{n}</h3><b>{c:,} ريال</b><p>{"اكتمل" if g==c else f"وصلنا {g:,}، وباقي {c-g:,}" if g else "ما اكتمل للحين"}</p></div></li>' for k,(n,c,g) in enumerate(st))
front='''<style>
#front{background:var(--deep);color:#fff;text-align:center}
#goals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:760px;margin:24px auto 6px;position:relative}
#goals::before{content:"";position:absolute;top:clamp(46px,13vw,62px);right:16%;left:16%;height:3px;background:#ffb23e}
#goals li{position:relative;padding-inline:4px}
#goals svg{display:block;box-sizing:border-box;width:clamp(92px,26vw,124px);height:auto;aspect-ratio:1;margin:auto;padding:clamp(20px,6vw,28px);background:#0b6e7c;border:4px solid #ffb23e;border-radius:50%;box-shadow:0 0 0 7px var(--deep);overflow:visible}
#goals b{display:block;margin-top:16px;font:700 clamp(18px,5vw,25px)/1.3 "Reem Kufi",Tahoma,sans-serif}
.act{text-align:center;color:#fff;background:#0b6e7c}.act.land{background:#f0d6a0;color:#0b2a31}.act h2{margin-bottom:4px}
.cc{display:flex;flex-wrap:wrap;justify-content:center;gap:24px 14px;max-width:760px;margin:20px auto 0}
.cc li{width:calc((100% - 28px)/3);max-width:170px;text-align:center}.act.sea .cc li{width:calc((100% - 14px)/2)}.act.sea .cc{max-width:430px}
.cc img{display:block;width:100%;height:auto;border-radius:50%;border:4px solid #fff;outline:3px solid #ffb23e}
.cc b{display:block;margin-top:9px;font:700 17px/1.3 "Reem Kufi",Tahoma,sans-serif}.cc span{display:block;font-size:14px;line-height:1.45}
@media(min-width:760px){.act.sea .cc{max-width:760px}.act.sea .cc li{width:calc((100% - 42px)/4)}}
.need .cc{max-width:400px}.need .cc li{width:calc((100% - 14px)/2)}@media(min-width:760px){.need .cc{max-width:760px}.need .cc li{width:calc((100% - 42px)/4)}}
.need{background:#fff;color:#0b2a31;text-align:center}
.lead2{font-size:18px}.lead2 b{color:#ffcf80}
.mix{display:flex;gap:4px;margin:14px 0 12px;font-weight:600;text-align:center}.mix span{padding:10px 4px;background:#2fa3a0;color:#042a34;border-radius:0 10px 10px 0}.mix span+span{background:#ffb23e;border-radius:10px 0 0 10px}
.bx{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:12px;margin-bottom:26px}.bx>div{background:#0b6e7c;border-top:7px solid #2fa3a0;border-radius:14px;padding:16px 18px}.bx .df{border-color:#ffb23e}
.bx b{display:block;font:700 38px/1.3 "Reem Kufi",Tahoma,sans-serif}.bx .df b{color:#ffcf80}.bx p{color:#d7efec;font-size:16px}
.dua{font:700 24px/1.6 "Reem Kufi",Tahoma,sans-serif;text-align:center;margin-bottom:26px}.dua span{display:block;font-size:19px;color:#b5dedb}
#budget{background:var(--deep);color:#fff}#budget .in{max-width:640px}
#budget .big{color:#ffb23e}.sum2{display:flex;justify-content:space-between;gap:10px;font-size:18px;margin-top:10px}
.whole{height:16px;border-radius:8px;background:#0b6e7c;overflow:hidden;margin:8px 0 26px}.whole i{display:block;height:100%;background:#ffb23e;border-radius:8px}
#road li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:16px;min-height:112px}
#road i{position:relative;display:block;width:14px;margin-inline:auto;background:#0b6e7c}#road li:first-child i{border-radius:7px 7px 0 0}
#road u{position:absolute;inset:0 0 auto;height:var(--p);background:#ffb23e}
#road i::after{content:"";position:absolute;bottom:-17px;left:50%;width:34px;height:34px;box-sizing:border-box;transform:translateX(-50%);border-radius:50%;background:#073f4c;border:5px solid #0b6e7c;z-index:1}
#road .ok i::after{border-color:#ffb23e;background:#ffb23e url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='none' stroke='%23073f4c' stroke-width='4' d='M4 12l6 6L20 6'/%3E%3C/svg%3E") center/20px no-repeat}
.mv{position:absolute;top:var(--p);left:50%;width:44px;transform:translate(-50%,-50%);z-index:2;overflow:visible}
#road div{align-self:end;transform:translateY(22px)}#road h3{display:inline;font-size:22px}#road b{margin-inline-start:10px;color:#ffcf80}#road p{color:#b5dedb;font-size:15px}
#road{padding-bottom:34px}
.go u{animation:gr .5s calc(var(--k)*.5s) backwards linear}@keyframes gr{from{height:0}}
</style>
<section class="band" id="front"><div><h2>أهداف الرحلة</h2>'''+GOALH+f'''</div></section>
<section class="band need"><h2>المتطلبات</h2>{circles(NEEDS)}</section>
<section class="band act sea"><h2>الفقرات البحرية</h2>{circles(SEA)}</section>
<section class="band act land"><h2>الفقرات البرية</h2>{circles(LAND)}</section>
<section class="band" id="budget"><div class="in"><h2>الميزانية</h2><p class="lead2">الرحلة تتغطى من جهتين:</p>
<div class="mix" role="img" aria-label="رسوم الطلاب تغطي جزء من التكلفة، والعجز هو الباقي"><span style="flex:{FEES}">رسوم الطلاب</span><span style="flex:{DEFICIT}">العجز</span></div>
<div class="bx"><div><h3>رسوم الطالب</h3><b>{int(FEE):,} ريال</b><p>هذي اللي على كل طالب.</p></div><div><h3>مجموع رسوم الطلاب</h3><b>{FEES:,} ريال</b><p>من كل الطلاب مع بعض.</p></div><div class="df"><h3>العجز</h3><b><bdi dir="ltr">+{DEFICIT:,}</bdi> ريال</b><p>ما هو من رسوم الطلاب. يتغطى بالدعم.</p></div></div>
<p class="dua">ومن زاد زاد الله عليه<span>ودعمك يرفع جودة السفرة</span></p>
<div class="sum2"><b>جمعنا {GOT:,} ريال</b><span>من {TOTAL:,}</span></div><div class="whole" role="img" aria-label="جمعنا {GOT:,} من {TOTAL:,} ريال"><i style="width:{min(100,GOT/TOTAL*100):.1f}%"></i></div>
<ul id="road">{road}</ul></div></section>
'''
ROADJS='''<script>
{const r=document.getElementById('road');if(r&&'IntersectionObserver' in window){const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){r.classList.add('go');io.disconnect()}},{threshold:.2});io.observe(r)}}
</script>'''
# رأس التدشين: الاسم ثم الشعار. launch.html يبقى برأسه القديم لأن النسخة الثانية تاخذ منه
PAGES='''<style>
.pg body{display:flex;flex-direction:column;min-height:100vh;min-height:100dvh}.pg #top{flex:none}
.pg .band:not(.on),.pg .poster:not(.on),.pg:not([data-g="4"]) footer,.pg:not([data-g="4"]) #notify{display:none}
.pg .band.on{flex:1 0 auto}.pg .band.on:has(+.band.on){flex:none}
.pg .poster.on{flex:1 0 auto}.pg .poster img{aspect-ratio:864/1040;object-fit:cover;object-position:bottom}
.pg:not([data-g="0"]) #top .top{padding-block:10px}.pg:not([data-g="0"]) #top .top::after{display:none}.pg:not([data-g="0"]) #top img{height:84px}
#nav{display:none}.pg #nav{display:flex;gap:10px;position:sticky;bottom:0;z-index:5;background:#042a34;padding:12px max(4vw,14px) calc(12px + env(safe-area-inset-bottom,0px))}
#next{flex:1;min-height:62px;font-size:24px;border-radius:12px}#prev{background:none;color:#fff;border:1px solid #7fc4c2;border-radius:12px;font-size:17px}
#mine{display:grid;place-items:center;padding:0 18px;min-height:54px;background:#0b6e7c;color:#fff;text-decoration:none;font-weight:600;font-size:18px;border-radius:12px}.pg[data-g="4"] #mine{flex:1;background:var(--sun);color:#0b2a31;font-size:21px}
#nav [hidden]{display:none}
</style><script>document.documentElement.classList.add('pg');document.documentElement.dataset.g=0</script>'''
NAV='''<div id="nav"><button type="button" id="prev" hidden>السابق</button><button type="button" id="next">التالي</button><a id="mine" href="./">جداولي</a></div>
<script>
{
const G=[['.poster'],['#front','.need'],['.act.sea'],['.act.land'],['#budget']],E=document.documentElement;
const go=n=>{n=Math.max(0,Math.min(G.length-1,n));E.dataset.g=n;
 document.querySelectorAll('.poster,.band').forEach(e=>e.classList.toggle('on',G[n].some(q=>e.matches(q))));
 document.getElementById('prev').hidden=n===0;document.getElementById('next').hidden=n===G.length-1;scrollTo(0,0)};
const at=()=>+(location.hash.match(/^#p([2-6])$/)||[0,1])[1]-1;
document.getElementById('next').onclick=()=>{location.hash='p'+(+E.dataset.g+2)};
document.getElementById('prev').onclick=()=>{location.hash='p'+(+E.dataset.g)};
addEventListener('hashchange',()=>go(at()));
// كل فتحة تبدأ من الشعار
if('scrollRestoration' in history)history.scrollRestoration='manual';
try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}
go(0);
}
</script>'''
TOP='''<style>
#top{min-height:0;background:#fff}.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#top .top::after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='12'%3E%3Cpath fill='%23fff' d='M0 12V9c6 0 6-7 12-7s6 7 12 7v3z'/%3E%3Cpath fill='none' stroke='%237fd0ca' stroke-width='2' d='M0 9c6 0 6-7 12-7s6 7 12 7'/%3E%3C/svg%3E")}
.poster{background:#fff}.poster img{display:block;width:100%;max-width:620px;height:auto;margin:auto}
@media(min-width:621px){.poster img{-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}}
</style>'''
from urllib.parse import quote
WA='https://wa.me/'+PHONE+'?text='+quote('أنا معكم بالسفرة\nالاسم: \nالكنية: ')
html=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>رحلة {NAME}</title>
<meta name="claude:search" content="Arabic announcement page for a study circle's group trip from Qassim to the Eastern Province. Opens on the trip poster with a large Next button that steps through six pages. Shows the Thursday to Monday dates, a sign-up form, the trip name and poster, goals and packing list, picture circles for what to pack and for the sea and land activities, and a budget road that fills up as people pay; also how to join and what will be revealed soon, plus a short sign-up form with a confirmation step. Gulf-coast illustration in teal and sand. Also: trip invitation, group travel launch page.">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="icon-192.png"><meta name="apple-mobile-web-app-title" content="رحلة حسان"><meta name="theme-color" content="#073f4c">
<meta name="description" content="{desc}">
<meta property="og:title" content="رحلة {NAME} | حلقة حسان بن ثابت"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}cover.jpg">
{fonts}
<style>{css}</style>
</head>
<body>
{hcss}
<style>
header{{min-height:640px;background:#0a5f70}}header>svg{{top:auto;bottom:0;height:540px}}
.top{{justify-content:space-between;align-items:center;background:#073f4c;padding:14px max(5vw,20px) 24px}}
.top::after{{content:"";position:absolute;inset:auto 0 0;height:12px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='12'%3E%3Cpath fill='%230a5f70' d='M0 12V9c6 0 6-7 12-7s6 7 12 7v3z'/%3E%3Cpath fill='none' stroke='%237fd0ca' stroke-width='2' d='M0 9c6 0 6-7 12-7s6 7 12 7'/%3E%3C/svg%3E") repeat-x center/24px 12px}}
.top img{{display:block;height:clamp(118px,32vw,150px);width:auto}}.top img+img{{height:clamp(104px,28vw,132px)}}
.title{{margin-top:26px}}
</style>
<header>
{svg}
<div class="top"><img src="{img('logo-hassan')}" width="400" height="567" alt="حلقة حسان بن ثابت رضي الله عنه"><img src="{img('logo-aimmah')}" width="355" height="500" alt="أئمة"></div>
<div class="frame title"><h1>{NAME}</h1><p>من القصيم إلى {DEST}</p></div>
{path}</header>
{front}<style>
#trip{{background:var(--deep)}}
.ticket{{background:#fff;color:#0b2a31;border-radius:14px;max-width:820px;margin:auto;overflow:hidden}}
.way{{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:center;padding:24px clamp(18px,5vw,44px);background:#ffb23e}}
.way b{{display:block;font:700 clamp(28px,8vw,44px)/1.2 "Reem Kufi",Tahoma,sans-serif}}.way div:last-child{{text-align:end}}
.way svg{{width:clamp(56px,16vw,110px)}}
.when{{display:grid;grid-template-columns:1fr 1fr;padding:22px 0}}
.when div{{padding-inline:clamp(18px,5vw,44px)}}.when div+div{{border-inline-start:2px dashed #9cc9c6}}
.when b{{display:block;font:700 28px/1.3 "Reem Kufi",Tahoma,sans-serif;color:#0b6e7c}}.ticket span{{color:#43636a;font-size:15px}}.way span{{color:#0b2a31}}
.meet{{border-top:2px dashed #9cc9c6;padding:18px clamp(18px,5vw,44px) 22px}}.meet b{{display:block;font-size:19px}}
.two{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:36px}}
.big{{font:700 60px/1.25 "Reem Kufi",Tahoma,sans-serif;color:var(--link)}}.big small{{font-size:21px}}
.two ol,#how ol{{counter-reset:n;margin-top:12px}}.two li,#how li{{counter-increment:n;display:flex;gap:14px;align-items:center;padding:9px 0}}
.two li::before,#how li::before{{content:counter(n,arabic-indic);flex:0 0 40px;height:40px;border-radius:50%;background:var(--red);color:#fff;display:grid;place-items:center;font-weight:600}}
#soon li{{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}}#soon li p{{color:var(--mute)}}
#soon li>span{{flex:none;background:var(--sun);color:#0b2a31;font-weight:600;border-radius:5px;padding:3px 12px}}
footer{{background:var(--deep);color:#fff;text-align:center;padding:30px 16px}}
</style>
<section class="band" id="trip"><div class="ticket">
<div class="way"><div><span>من</span><b>القصيم</b></div><svg viewBox="0 0 110 40" aria-hidden="true"><path d="M4 36h102" stroke="#0b2a31" stroke-width="3" stroke-dasharray="7 6"/><path fill="#0b6e7c" d="M20 27V17l12-3 11-10h26l12 11h9v12z"/><path fill="#fff" d="M38 14l8-7h9v7zM59 7h8l8 7H59z"/><circle cx="36" cy="28" r="7" fill="#0b2a31"/><circle cx="74" cy="28" r="7" fill="#0b2a31"/></svg><div><span>إلى</span><b>{DEST}</b></div></div>
<div class="when"><div><span>المشية</span><b>الخميس</b>29 رجب، بعد الظهر</div><div><span>الرجعة</span><b>الاثنين</b>3 شعبان، بعد الظهر</div></div>
<div class="meet"><span>التجمع</span><b>جامع ابن القيم</b></div>
</div></section>
<style>
#join{{background:var(--red);color:#fff}}#join .in{{max-width:820px}}
#jf{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px;margin-top:18px}}
#jf label b{{display:block;margin-bottom:5px}}#jf input[type=text]{{width:100%;border:0;background:#fff;color:#0b2a31;padding:0 14px;font-size:17px;min-height:50px}}
#send{{grid-column:1/-1;background:var(--sun);color:#0b2a31;font-weight:600;font-size:20px;text-align:center;text-decoration:none;border-radius:8px;padding:13px}}
#jerr{{grid-column:1/-1;color:#ffdf9e;min-height:1.6em}}
</style>
<section class="band" id="join"><div class="in"><h2>معنا بالسفرة؟</h2><p>{'اكتب اسمك وكنيتك، وتنفتح لك رسالة واتساب جاهزة. اضغط إرسال.' if PHONE else 'اكتب اسمك وكنيتك، وتنفتح لك رسالة واتساب جاهزة. اختر محادثة مسؤول الرحلة وأرسلها.'}</p>
<form id="jf"><label><b>الاسم</b><input type="text" id="jname" autocomplete="name" maxlength="40"></label><label><b>الكنية</b><input type="text" id="jkunya" placeholder="أبو ..." autocomplete="off" maxlength="40"></label>
<a id="send" href="{WA}">أنا معكم</a><p id="jerr" role="alert"></p></form></div></section>
<section class="band soft" id="how"><div class="in"><div><h2>كيف تنضم؟</h2><ol><li>اضغط «أنا معكم» وأرسل الرسالة.</li><li>حوّل المبلغ اللي كتبته لمسؤول الرحلة.</li><li>ادخل الموقع بكنيتك إذا نزلت الجداول.</li></ol></div></div></section>
<section class="band" id="soon"><div class="in"><h2>ينزل هنا قريبًا</h2><p class="lead">إذا اكتمل العدد نوزع كل شي، وتلقاه على نفس هالرابط.</p><ul>{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div><span>قريبًا</span></li>' for a,b in soon)}</ul></div></section>
<div id="notify" hidden></div>
<footer>حلقة حسان بن ثابت</footer>
<script src="notify.js" defer></script>
<script>
{{
const $=i=>document.getElementById(i),send=$('send'),base='https://wa.me/{PHONE}?text=';
const val=i=>$(i).value.trim();
const upd=()=>{{send.href=base+encodeURIComponent('أنا معكم بالسفرة\\nالاسم: '+val('jname')+'\\nالكنية: '+val('jkunya'))}};
const ok=()=>{{const m=!val('jname')?'jname':!val('jkunya')?'jkunya':!pay()?'jpay':'';$('jerr').textContent=m?(m==='jname'?'اكتب اسمك أول.':'اكتب كنيتك، لأنك بتدخل فيها الموقع بعدين.'):'';if(m)$(m).focus();return !m}};
$('jf').addEventListener('input',()=>{{upd();$('jerr').textContent=''}});
send.addEventListener('click',e=>{{upd();if(!ok())e.preventDefault()}});
$('jf').addEventListener('submit',e=>{{e.preventDefault();upd();if(ok())send.click()}});
}}
</script>
</body>
</html>
'''
if FORM:
    a=html.index('<section class="band" id="join">');b=html.index('</section>',a)
    html=html[:a]+'''<style>#join button{width:100%;font-size:20px;min-height:54px;margin-top:14px}#join button.alt{background:none;color:#fff;border:1px solid #9cc9c6;font-size:17px}#jc dl{margin:16px 0;font-size:22px}#jc dt{font-size:15px;color:#cdeae7}#jc dd{font-weight:600;margin-bottom:8px;overflow-wrap:anywhere}#jf button{grid-column:1/-1;margin:0}#join [hidden]{display:none!important}</style>
<section class="band" id="join"><div class="in">
<div id="ja"><h2>معنا بالسفرة؟</h2><p>رسوم الطالب 500 ريال، وأي زيادة منك تروح لتغطية العجز.</p><form id="jf"><label><b>الاسم</b><input type="text" id="jname" autocomplete="name" maxlength="40"></label><label><b>الكنية</b><input type="text" id="jkunya" placeholder="أبو ..." autocomplete="off" maxlength="40"></label><label><b>كم بتحوّل؟ (ريال)</b><input type="text" id="jpay" inputmode="numeric" autocomplete="off" maxlength="7" placeholder="500"></label><button>أنا معكم</button><p id="jerr" role="alert"></p></form></div>
<div id="jc" hidden><h2 tabindex="-1">متأكد إنك معنا؟</h2><dl><dt>الاسم</dt><dd id="cn"></dd><dt>الكنية</dt><dd id="ck"></dd><dt>المبلغ</dt><dd id="cp"></dd></dl><button type="button" id="yes">تأكيد، أنا معكم</button><button type="button" class="alt" id="no">رجوع وتعديل</button><p id="cerr" role="alert"></p></div>
<div id="jd" hidden><h2 tabindex="-1" id="dn"></h2><p>وصل اسمك لمسؤول الرحلة. احفظ كنيتك، بتدخل فيها الموقع إذا نزلت الجداول.</p><button type="button" class="alt" id="again">تسجيل شخص ثاني</button></div>
</div>'''+html[b:]
    a=html.index('<script>',html.index('<footer>'));b=html.index('</script>',a)
    html=html[:a]+'''<script>
{
const $=i=>document.getElementById(i),val=i=>$(i).value.trim().replace(/\\s+/g,' ');
const URL_='https://docs.google.com/forms/d/e/%s/formResponse',EN='%s',EK='%s';
const pay=()=>{const t=val('jpay').replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632).replace(/[^0-9]/g,'');return +t||0};
const step=(i,quiet)=>{['ja','jc','jd'].forEach(x=>$(x).hidden=x!==i);const h=$(i).querySelector('h2');if(i!=='ja'&&!quiet)h.focus()};
const done=(n,quiet)=>{$('dn').textContent='تم تسجيلك يا '+n;step('jd',quiet)};
$('jf').addEventListener('submit',e=>{e.preventDefault();const m=!val('jname')?'jname':!val('jkunya')?'jkunya':!pay()?'jpay':'';$('jerr').textContent=m==='jname'?'اكتب اسمك أول.':m==='jpay'?'اكتب كم بتحوّل بالأرقام.':m?'اكتب كنيتك، لأنك بتدخل فيها الموقع بعدين.':'';if(m)return $(m).focus();$('cn').textContent=val('jname');$('ck').textContent=val('jkunya');$('cp').textContent=pay()+' ريال';$('cerr').textContent='';step('jc')});
$('no').onclick=()=>step('ja');
$('yes').onclick=async()=>{const b=$('yes');if(b.disabled)return;b.disabled=true;b.textContent='جاري التسجيل...';
 try{await fetch(URL_,{method:'POST',mode:'no-cors',body:new URLSearchParams({[EN]:val('jname'),[EK]:val('jkunya')+' | '+pay()+' ريال'})});try{localStorage.setItem('joined',val('jname'))}catch(e){}done(val('jname'))}
 catch(e){$('cerr').textContent='ما انرسل. تأكد من النت وجرّب مرة ثانية.'}
 b.disabled=false;b.textContent='تأكيد، أنا معكم'};
$('again').onclick=()=>{$('jname').value=$('jkunya').value=$('jpay').value='';step('ja')};
try{const j=localStorage.getItem('joined');if(j)done(j,true)}catch(e){}
}
'''%FORM+html[b:]
    html=html.replace('اضغط «أنا معكم» وأرسل الرسالة.','اضغط «أنا معكم» ثم أكّد.')
open(B+'/launch.html','w',encoding='utf8').write(html)
import re as _r
html=_r.sub(r'<header>\s*<svg.*?</svg>',lambda m:TOP+PAGES+'<header id="top">',html,count=1,flags=_r.S)
html=_r.sub(r'<div class="frame title">.*?</div>\n','<h1 class="vh">رحلة أُوال</h1>\n',html,count=1,flags=_r.S)
html=html.replace('</header>','</header>\n<div class="poster on"><img src="awal.webp" width="1296" height="1728" alt="شعار رحلة أُوال: ﴿والذين جاهدوا فينا لنهدينهم سبلنا﴾، الشرقية - الدمام، من 29 / 7 إلى 3 / 8 / 1448 هـ"></div>',1).replace('</body>',NAV+'\n'+ROADJS+'\n</body>')
# التذكرة تبقى في نسخة السفرة بس
html,_n=_r.subn(r'<style>\s*#trip\{.*?</style>\s*',lambda m:m[0].replace('#trip{background:var(--deep)}',''),html,count=1,flags=_r.S)
html,_n=_r.subn(r'<section class="band" id="trip">.*?</section>\n?','',html,count=1,flags=_r.S);assert _n==1
# التسجيل انقفل: نشيل خانته وخطواتها و«ينزل قريبًا»
for _i in('join','how','soon'):
    html,_n=_r.subn(r'<section class="[^"]*" id="%s">.*?</section>\n?'%_i,'',html,count=1,flags=_r.S);assert _n==1,_i
html,_n=_r.subn(r'<script>(?:(?!</script>).)*?jname.*?</script>\n?','',html,count=1,flags=_r.S);assert _n==1
open(B+'/awal.html','w',encoding='utf8').write(html)
with P() as p:
    b=p.chromium.launch();F='file://'+B+'/awal.html'
    from PIL import Image
    c=Image.open(B+'/awal.webp').convert('RGB');k=c.width/864;c=c.crop((0,int(98*k),c.width,int(626*k)));c=c.resize((round(c.width*630/c.height),630),Image.LANCZOS);o=Image.new('RGB',(1200,630),(254,254,254));o.paste(c,((1200-c.width)//2,0));o.save(B+'/cover.jpg',quality=88)
    g=b.new_page(viewport={'width':430,'height':900});g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(600);g.emulate_media(media='screen');g.evaluate("document.documentElement.classList.remove('pg')")
    H=g.evaluate('Math.ceil(document.querySelector("footer").getBoundingClientRect().bottom)')+2
    g.pdf(path=B+'/trip.pdf',width='430px',height=f'{H}px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
    for n,w,d in(('l',360,'light'),('d',390,'dark'),('w',820,'light')):
        g=b.new_page(viewport={'width':w,'height':844},color_scheme=d);g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path=f'/tmp/{n}.png');print(w,g.evaluate('document.documentElement.scrollWidth'))
