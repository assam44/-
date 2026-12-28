# يبني نسخة التدشين: index.html و trip.pdf و cover.jpg. غيّر القيم هنا فقط
import re,os,base64
from playwright.sync_api import sync_playwright as P
NAME='أُوال'
DEST='الشرقية'
DATE=''          # مثال: '8 يناير' (تاريخ جمعة المشية)
DATE_BACK=''     # مثال: '12 يناير'
PHONE=''        # اختياري: رقم المسؤول مثل 9665xxxxxxxx (بيكون ظاهر للكل). فاضي = يختار هو المحادثة
FORM=('1FAIpQLSeF6o8dwxQJUiNPedyQBPvBk8zSBAW5d2PznmtY3RBlWpS63g','entry.43130840','entry.306637025')         # نموذج قوقل: ('معرف النموذج','entry.رقم الاسم','entry.رقم الكنية'). فاضي = رسالة واتساب
# عدد اللي دفعوا: زد الرقم كل ما دفع واحد، والبار يمشي لحاله
PAID=0
COSTS=[('السكن',3200),('البنزين',2000),('الغذاء',2000),('المفرحات',400),('اللانش',800),('الشراع',2000),('الفعاليات',1000)]
FEE='600'           # مثال: '350'
B=os.path.dirname(os.path.abspath(__file__));URL='https://assam44.github.io/-/'
s=open(B+'/src.html',encoding='utf8').read()
css=re.search(r'<style>(.*?)</style>',s,re.S)[1]
hcss=re.search(r'<style>\s*header\{.*?</style>',s,re.S)[0]
svg=re.search(r'<svg viewBox="0 0 1200 640".*?</svg>',s,re.S)[0]
fonts=re.search(r'<link rel="stylesheet"[^>]*>',s)[0]
img=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'{B}/{n}.webp','rb').read()).decode()
fee=f'<p class="big">{FEE} <small>ريال</small></p><p>حوّلها لمسؤول الرحلة عشان يتأكد مكانك.</p>' if FEE else '<p class="big">قريبًا</p><p>بنعلن المبلغ هنا، وبالتحويل يتأكد مكانك.</p>'
desc=f'من القصيم إلى {DEST}. المشية بعد صلاة الجمعة والرجعة الثلاثاء بعد الظهر.'
soon=[('جداول المهام الأربعة','الغداء والعشاء والتسبيع، القهوة والشاهي والحلى، الصلاة والأذان، وكلمات بعد الصلاة'),('تقسيم السيارات','مين يركب مع مين'),('برنامج كل يوم','من الجمعة إلى الثلاثاء'),('صفحتك الخاصة','تدخل بكنيتك وتشوف المطلوب منك')]
# الفقرات: دوائر بينها خط متعرج أعلى الصفحة. #path ينشال من النسخة الثانية في full.py
V='<svg viewBox="0 0 64 64" aria-hidden="true">'
PATH=[('اللانش',V+'<path fill="#0b6e7c" d="M4 36h56l-9 15H14z"/><path fill="#ffb23e" d="M7 41h50l-2 4H9z"/><path fill="#9cc9c6" d="M20 24h20l8 12H20z"/><path fill="#0b2a31" d="M18 21h24v4H18z"/><path fill="none" stroke="#2f9fa6" stroke-width="3.5" d="M4 56q7-5 14 0t14 0 14 0 14 0"/></svg>'),
('الشراع',V+'<path fill="#0b6e7c" d="M30 6v36H8C12 26 20 14 30 6z"/><path fill="#ffb23e" d="M34 12c10 8 16 18 18 30H34z"/><path fill="#7a3d1e" d="M6 45h52l-8 10H14z"/></svg>'),
('الدونات',V+'<ellipse cx="32" cy="35" rx="28" ry="19" fill="#ffb23e"/><path fill="#0b6e7c" d="M12 21.500l9 7-7 5-10-2c1-4 4-7 8-10zM52 21.500l-9 7 7 5 10-2c-1-4-4-7-8-10zM26 53.500l2-10h8l2 10z"/><ellipse cx="32" cy="33" rx="12" ry="7" fill="#fff"/><path fill="none" stroke="#0b2a31" stroke-width="3" d="M32 16V5"/></svg>'),
('الدبابات',V+'<path fill="#0b6e7c" d="M8 32c6-8 14-9 20-5h10l6-8h6l4 9c4 1 6 4 6 8l-14 3H22z"/><path fill="none" stroke="#0b2a31" stroke-width="4" stroke-linecap="round" d="M44 20l-7-6"/><path fill="#ffb23e" d="M18 22h20v6H18z"/><circle cx="16" cy="45" r="11" fill="#0b2a31"/><circle cx="16" cy="45" r="4.500" fill="#ffb23e"/><circle cx="49" cy="45" r="11" fill="#0b2a31"/><circle cx="49" cy="45" r="4.500" fill="#ffb23e"/></svg>'),
('الاستضافات',V+'<path fill="#0b6e7c" d="M17 22h20l-4 11c10 6 10 14 6 22H15c-5-8-4-17 6-22z"/><path fill="#ffb23e" d="M17 22L27 8l10 14z"/><path fill="none" stroke="#0b6e7c" stroke-width="4.500" d="M36 30c13-5 14 12 3 17"/><path fill="#0b6e7c" d="M19 33L4 24l3-5 15 8z"/><path fill="#ffb23e" d="M48 48h12l-2 9h-8z"/></svg>'),
('المسابقات<br>اليومية',V+'<path fill="#ffb23e" d="M18 6h28v16c0 10-6 17-14 17s-14-7-14-17z"/><path fill="none" stroke="#ffb23e" stroke-width="4" d="M18 12H8c0 10 5 15 11 15M46 12h10c0 10-5 15-11 15"/><path fill="#0b6e7c" d="M29 38h6v9h-6zM20 47h24v9H20z"/></svg>')]
IC=dict((n.replace('<br>',' '),c) for n,c in PATH)
IC.update({'طائرة بحرية':V+'<path fill="#0b6e7c" d="M6 27h40c8 0 12 3 12 7s-4 7-12 7H22c-9 0-15-6-16-14z"/><path fill="#ffb23e" d="M14 14h36v6H14zM6 16h7l4 11H7z"/><path stroke="#0b2a31" stroke-width="3" d="M24 20v8M42 20v8M26 41l-3 8M44 41v8"/><path fill="#0b2a31" d="M14 49h42l-5 6H20z"/></svg>',
'زيارة علمية':V+'<path fill="#9cc9c6" d="M25 8h14v16l16 26c2 4 0 7-4 7H13c-4 0-6-3-4-7l16-26z"/><path fill="#0b6e7c" d="M19 36h26l9 14c1 3 0 5-3 5H13c-3 0-4-2-3-5z"/><path fill="#0b2a31" d="M22 5h20v5H22z"/><circle cx="27" cy="46" r="3" fill="#ffb23e"/><circle cx="37" cy="42" r="2.500" fill="#fff"/></svg>',
'زيارة تاريخية':V+'<path fill="#c08a33" d="M8 20h5v5h5v-5h5v5h18v-5h5v5h5v-5h5v36H8z"/><path fill="#ffb23e" d="M8 14h15v14H8zM41 14h15v14H41z"/><path fill="#0b2a31" d="M26 56V42a6 6 0 0 1 12 0v14zM13 34h5v7h-5zM46 34h5v7h-5z"/></svg>',
'زيارة صناعية':V+'<path fill="#0b6e7c" d="M6 56V32l14 8v-8l14 8v-8l14 8V14h9v42z"/><path fill="#ffb23e" d="M13 45h7v6h-7zM26 45h7v6h-7zM39 45h7v6h-7z"/><path fill="none" stroke="#9cc9c6" stroke-width="4" stroke-linecap="round" d="M52 9c-4-5-9 0-13-4"/></svg>',
'كارتنق':V+'<path fill="#0b6e7c" d="M4 42l12-6 8-11h12l4 11h12l8 6v5H4z"/><path fill="none" stroke="#0b2a31" stroke-width="4" stroke-linecap="round" d="M44 36l-5-9"/><circle cx="29" cy="16" r="8" fill="#ffb23e"/><path fill="#0b2a31" d="M29 14h9v5h-9z"/><circle cx="15" cy="47" r="8" fill="#0b2a31"/><circle cx="49" cy="47" r="8" fill="#0b2a31"/><circle cx="15" cy="47" r="3" fill="#ffb23e"/><circle cx="49" cy="47" r="3" fill="#ffb23e"/></svg>',
'ترامبولين':V+'<ellipse cx="32" cy="42" rx="27" ry="8" fill="#0b6e7c"/><ellipse cx="32" cy="41" rx="20" ry="4.500" fill="#9cc9c6"/><path stroke="#0b2a31" stroke-width="4" stroke-linecap="round" d="M10 45v13M54 45v13M32 50v9"/><circle cx="32" cy="8" r="5" fill="#ffb23e"/><path fill="none" stroke="#ffb23e" stroke-width="5" stroke-linecap="round" d="M32 15v10l-7 8M32 25l7 8M20 13l12 5 12-5"/></svg>',
'الرايات':V+'<path stroke="#0b2a31" stroke-width="4" stroke-linecap="round" d="M14 8v50M50 8v50"/><path fill="#ffb23e" d="M16 9l17 8-17 8z"/><path fill="#0b6e7c" d="M48 9l-17 8 17 8z" transform="translate(0 18)"/></svg>'})
IC['بولينق']=V+'<path fill="#ffb23e" d="M36 5c5 0 8 4 7 9l-2 8c0 4 5 8 5 18 0 7-2 13-4 16H30c-2-3-4-9-4-16 0-10 5-14 5-18l-2-8c-1-5 2-9 7-9z"/><path fill="#0b6e7c" d="M30.500 17h11l-1 5h-9z"/><circle cx="20" cy="44" r="14" fill="#0b2a31"/><circle cx="16" cy="38" r="2.200" fill="#fff"/><circle cx="22" cy="37" r="2.200" fill="#fff"/><circle cx="20" cy="43" r="2.200" fill="#fff"/></svg>'
SEA=['اللانش','الدونات','الشراع','طائرة بحرية']
LAND=['الدبابات','الاستضافات','المسابقات اليومية','زيارة علمية','زيارة تاريخية','زيارة صناعية','كارتنق','ترامبولين','الرايات','بولينق']
def wave(P,v):
    import math
    d=[]
    for (x,y),(X,Y) in zip(P,P[1:]):
        L=math.hypot(X-x,Y-y);ux,uy=(X-x)/L,(Y-y)/L;m=max(1,round(L/46));N=m*12
        for k in range(N+1):
            t=k/N*L;w=13*math.sin(2*math.pi*m*k/N);d.append(f'{x+ux*t-uy*w:.1f} {y+uy*t+ux*w:.1f}')
    return 'M'+'L'.join(d)
line=lambda P,v,w,h,c:f'<svg class="{c}" viewBox="0 0 {w} {h}" aria-hidden="true"><path d="{wave(P,v)}" fill="none" stroke="#073f4c" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><path d="{wave(P,v)}" fill="none" stroke="#ffb23e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
path=''
def circles(L):
    n=len(L);h=104*(n-1)+136;st=1200/n
    p1=[(284 if i%2==0 else 106,68+104*i) for i in range(n)];p2=[(1200-st*(i+.5),92 if i%2==0 else 198) for i in range(n)]
    return f'<div class="path n{n}" style="--h:{h}">'+line(p1,1,390,h,'tall')+line(p2,0,1200,290,'wide')+'<ul>'+''.join(f'<li style="--x:{p1[i][0]};--y:{p1[i][1]};--a:{p2[i][0]:.0f};--b:{p2[i][1]}">{IC[x]}<span>{"<br>".join(x.rsplit(" ",1))}</span></li>' for i,x in enumerate(L))+'</ul></div>'
GOALS=['الأذكار والمحافظة عليها','مجاهدة النفس','عدم التساهل بالحلف','الانضباط بالوقت']
NEEDS=[('شنطة ملابس','تكفيك من الجمعة إلى الثلاثاء.'),('ملابس شتوية','خذ حذرك من البرد.'),('قميص نوم','')]
li=lambda L:''.join(f'<li><h3>{a}</h3>'+(f'<p>{b}</p>' if b else '')+'</li>' for a,b in L)
CARDS=[('الأهداف','<ul class="ls">'+li([(g,'') for g in GOALS])+'</ul>'),('المتطلبات',f'<ul class="ls">{li(NEEDS)}</ul>')]
TOTAL=sum(c for _,c in COSTS);GOT=PAID*int(FEE);left=GOT;st=[]
for n,c in COSTS:
    g=min(left,c);left-=g;st.append((n,c,g))
cur=next((k for k,(n,c,g) in enumerate(st) if g<c),None)
CAR='<svg class="mv" viewBox="0 0 74 36" aria-hidden="true"><path fill="#fff" d="M0 26l6-15 12-11h34l10 11h12v15z"/><path fill="#0b6e7c" d="M12 11l8-7h12v7zM36 4h14l6 7H36z"/><circle cx="16" cy="28" r="7" fill="#ffb23e"/><circle cx="58" cy="28" r="7" fill="#ffb23e"/></svg>'
road=''.join(f'<li class="{"ok" if g==c else "now" if k==cur else ""}" style="--p:{g/c*100:.1f}%;--k:{k}"><i><u></u>{CAR if k==cur else ""}</i><div><h3>{n}</h3><b>{c:,} ريال</b><p>{"اكتمل" if g==c else f"وصلنا {g:,}، وباقي {c-g:,}" if g else "ما اكتمل للحين"}</p></div></li>' for k,(n,c,g) in enumerate(st))
front='''<style>
#front{background:var(--deep);color:#fff}#front .in{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:18px}
.pn{background:#fff;color:#0b2a31;border-radius:16px;padding:22px clamp(18px,5vw,30px)}.pn h2{font-size:28px}.pn p{color:#43636a}
.ls>li{padding:12px 0;border-bottom:1px solid #d5dccb}.ls>li:last-child{border:0;padding-bottom:0}
.act{text-align:center;color:#fff;background:#0b6e7c}.act.land{background:#f0d6a0;color:#0b2a31}.act h2{margin-bottom:4px}
.path{position:relative;width:min(100%,430px);aspect-ratio:390/var(--h);margin:14px auto 0}.path>svg{position:absolute;inset:0;width:100%;height:100%}.path .wide{display:none}
.path li{position:absolute;left:calc(var(--x)/390*100%);top:calc(var(--y)/var(--h)*100%);width:30.500%;aspect-ratio:1;transform:translate(-50%,-50%);background:#fff;color:#0b2a31;border:5px solid #ffb23e;border-radius:50%;box-shadow:0 0 0 5px #073f4c;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font:700 16px/1.15 "Reem Kufi",Tahoma,sans-serif}
.path li svg{width:40%}
@media(min-width:900px){.path{width:100%;max-width:1100px;aspect-ratio:1200/290}.path .tall{display:none}.path .wide{display:block}.path li{left:calc(var(--a)/1200*100%);top:calc(var(--b)/290*100%);width:12.500%}.path.n10 li{width:10.500%;font-size:13px}}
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
<section class="band" id="front"><div class="in">'''+''.join(f'<div class="pn"><h2>{n}</h2>{b}</div>' for n,b in CARDS)+f'''</div></section>
<section class="band act"><h2>الفقرات البحرية</h2>{circles(SEA)}</section>
<section class="band act land"><h2>الفقرات البرية</h2>{circles(LAND)}</section>
<section class="band" id="budget"><div class="in"><h2>الميزانية</h2><p class="big">{int(FEE):,} <small>ريال</small></p><p>على كل شخص، تحوّلها لمسؤول الرحلة. وكل ما دفع واحد يمشي الخط ونغلق شي من تكاليف الرحلة.</p>
<div class="sum2"><b>جمعنا {GOT:,} ريال</b><span>من {TOTAL:,}</span></div><div class="whole" role="img" aria-label="جمعنا {GOT:,} من {TOTAL:,} ريال"><i style="width:{min(100,GOT/TOTAL*100):.1f}%"></i></div>
<ul id="road">{road}</ul></div></section>
'''
ROADJS='''<script>
{const r=document.getElementById('road');if(r&&'IntersectionObserver' in window){const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){r.classList.add('go');io.disconnect()}},{threshold:.2});io.observe(r)}}
</script>'''
# رأس التدشين: الاسم ثم الشعار. launch.html يبقى برأسه القديم لأن النسخة الثانية تاخذ منه
TOP='''<style>
#top{min-height:0;background:#0a5f70;padding-bottom:26px}#top .title{margin-top:20px;padding:16px 12px 8px;width:min(80vw,380px)}#top h1{font-size:clamp(44px,13vw,60px)}#top .title p{margin-top:0}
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
<meta name="claude:search" content="Arabic announcement page for a study circle's group trip from Qassim to the Eastern Province. Shows a boarding-pass style ticket with the meeting point, Friday departure and Tuesday return, a sign-up form, the trip name and poster, goals and packing list, winding paths of circles naming the sea and land activities, and a budget road that fills up as people pay; also how to join and what will be revealed soon, plus a short sign-up form with a confirmation step. Gulf-coast illustration in teal and sand. Also: trip invitation, group travel launch page.">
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
<div class="when"><div><span>المشية</span><b>الجمعة{' '+DATE if DATE else ''}</b>بعد صلاة الجمعة</div><div><span>الرجعة</span><b>الثلاثاء{' '+DATE_BACK if DATE_BACK else ''}</b>بعد الظهر</div></div>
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
<section class="band soft" id="how"><div class="in"><div><h2>كيف تنضم؟</h2><ol><li>اضغط «أنا معكم» وأرسل الرسالة.</li><li>حوّل الـ600 ريال لمسؤول الرحلة.</li><li>ادخل الموقع بكنيتك إذا نزلت الجداول.</li></ol></div></div></section>
<section class="band" id="soon"><div class="in"><h2>ينزل هنا قريبًا</h2><p class="lead">إذا اكتمل العدد نوزع كل شي، وتلقاه على نفس هالرابط.</p><ul>{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div><span>قريبًا</span></li>' for a,b in soon)}</ul></div></section>
<div id="notify" hidden></div>
<footer>حلقة حسان بن ثابت</footer>
<script src="notify.js" defer></script>
<script>
{{
const $=i=>document.getElementById(i),send=$('send'),base='https://wa.me/{PHONE}?text=';
const val=i=>$(i).value.trim();
const upd=()=>{{send.href=base+encodeURIComponent('أنا معكم بالسفرة\\nالاسم: '+val('jname')+'\\nالكنية: '+val('jkunya'))}};
const ok=()=>{{const m=!val('jname')?'jname':!val('jkunya')?'jkunya':'';$('jerr').textContent=m?(m==='jname'?'اكتب اسمك أول.':'اكتب كنيتك، لأنك بتدخل فيها الموقع بعدين.'):'';if(m)$(m).focus();return !m}};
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
<div id="ja"><h2>معنا بالسفرة؟</h2><p>اكتب اسمك وكنيتك وسجّل.</p><form id="jf"><label><b>الاسم</b><input type="text" id="jname" autocomplete="name" maxlength="40"></label><label><b>الكنية</b><input type="text" id="jkunya" placeholder="أبو ..." autocomplete="off" maxlength="40"></label><button>أنا معكم</button><p id="jerr" role="alert"></p></form></div>
<div id="jc" hidden><h2 tabindex="-1">متأكد إنك معنا؟</h2><dl><dt>الاسم</dt><dd id="cn"></dd><dt>الكنية</dt><dd id="ck"></dd></dl><button type="button" id="yes">تأكيد، أنا معكم</button><button type="button" class="alt" id="no">رجوع وتعديل</button><p id="cerr" role="alert"></p></div>
<div id="jd" hidden><h2 tabindex="-1" id="dn"></h2><p>وصل اسمك لمسؤول الرحلة. احفظ كنيتك، بتدخل فيها الموقع إذا نزلت الجداول.</p><button type="button" class="alt" id="again">تسجيل شخص ثاني</button></div>
</div>'''+html[b:]
    a=html.index('<script>',html.index('<footer>'));b=html.index('</script>',a)
    html=html[:a]+'''<script>
{
const $=i=>document.getElementById(i),val=i=>$(i).value.trim().replace(/\\s+/g,' ');
const URL_='https://docs.google.com/forms/d/e/%s/formResponse',EN='%s',EK='%s';
const step=i=>{['ja','jc','jd'].forEach(x=>$(x).hidden=x!==i);const h=$(i).querySelector('h2');if(i!=='ja')h.focus()};
const done=n=>{$('dn').textContent='تم تسجيلك يا '+n;step('jd')};
$('jf').addEventListener('submit',e=>{e.preventDefault();const m=!val('jname')?'jname':!val('jkunya')?'jkunya':'';$('jerr').textContent=m==='jname'?'اكتب اسمك أول.':m?'اكتب كنيتك، لأنك بتدخل فيها الموقع بعدين.':'';if(m)return $(m).focus();$('cn').textContent=val('jname');$('ck').textContent=val('jkunya');$('cerr').textContent='';step('jc')});
$('no').onclick=()=>step('ja');
$('yes').onclick=async()=>{const b=$('yes');if(b.disabled)return;b.disabled=true;b.textContent='جاري التسجيل...';
 try{await fetch(URL_,{method:'POST',mode:'no-cors',body:new URLSearchParams({[EN]:val('jname'),[EK]:val('jkunya')})});try{localStorage.setItem('joined',val('jname'))}catch(e){}done(val('jname'))}
 catch(e){$('cerr').textContent='ما انرسل. تأكد من النت وجرّب مرة ثانية.'}
 b.disabled=false;b.textContent='تأكيد، أنا معكم'};
$('again').onclick=()=>{$('jname').value=$('jkunya').value='';step('ja')};
try{const j=localStorage.getItem('joined');if(j)done(j)}catch(e){}
}
'''%FORM+html[b:]
    html=html.replace('اضغط «أنا معكم» وأرسل الرسالة.','اضغط «أنا معكم» ثم أكّد.')
open(B+'/launch.html','w',encoding='utf8').write(html)
import re as _r
html=_r.sub(r'<header>\s*<svg.*?</svg>',lambda m:TOP+'<header id="top">',html,count=1,flags=_r.S)
html=html.replace('</header>','</header>\n<div class="poster"><img src="awal.webp" width="1296" height="1728" alt="شعار رحلة أُوال: ﴿والذين جاهدوا فينا لنهدينهم سبلنا﴾، الشرقية - الدمام، 29 / 7 / 1448 هـ"></div>',1).replace('</body>',ROADJS+'\n</body>')
open(B+'/index.html','w',encoding='utf8').write(html)
with P() as p:
    b=p.chromium.launch();F='file://'+B+'/index.html'
    from PIL import Image
    c=Image.open(B+'/awal.webp').convert('RGB');k=c.width/864;c=c.crop((0,int(98*k),c.width,int(626*k)));c=c.resize((round(c.width*630/c.height),630),Image.LANCZOS);o=Image.new('RGB',(1200,630),(254,254,254));o.paste(c,((1200-c.width)//2,0));o.save(B+'/cover.jpg',quality=88)
    g=b.new_page(viewport={'width':430,'height':900});g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(600);g.emulate_media(media='screen')
    H=g.evaluate('Math.ceil(document.querySelector("footer").getBoundingClientRect().bottom)')+2
    g.pdf(path=B+'/trip.pdf',width='430px',height=f'{H}px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
    for n,w,d in(('l',360,'light'),('d',390,'dark'),('w',820,'light')):
        g=b.new_page(viewport={'width':w,'height':844},color_scheme=d);g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path=f'/tmp/{n}.png');print(w,g.evaluate('document.documentElement.scrollWidth'))
