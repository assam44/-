# يبني نسخة التدشين: index.html و trip.pdf و cover.jpg. غيّر القيم هنا فقط
import re,os,base64
from playwright.sync_api import sync_playwright as P
NAME='اسم الرحلة يُعلن قريبًا'
DEST='الشرقية'
DATE=''          # مثال: '8 يناير' (تاريخ جمعة المشية)
DATE_BACK=''     # مثال: '12 يناير'
PHONE=''        # اختياري: رقم المسؤول مثل 9665xxxxxxxx (بيكون ظاهر للكل). فاضي = يختار هو المحادثة
FORM=('1FAIpQLSeF6o8dwxQJUiNPedyQBPvBk8zSBAW5d2PznmtY3RBlWpS63g','entry.43130840','entry.306637025')         # نموذج قوقل: ('معرف النموذج','entry.رقم الاسم','entry.رقم الكنية'). فاضي = رسالة واتساب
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
P1=[(284 if i%2==0 else 106,68+104*i) for i in range(6)];P2=[(1100-200*i,90 if i%2==0 else 200) for i in range(6)]
def wave(P,v):
    import math
    d=[]
    for (x,y),(X,Y) in zip(P,P[1:]):
        L=math.hypot(X-x,Y-y);ux,uy=(X-x)/L,(Y-y)/L;m=max(1,round(L/46));N=m*12
        for k in range(N+1):
            t=k/N*L;w=13*math.sin(2*math.pi*m*k/N);d.append(f'{x+ux*t-uy*w:.1f} {y+uy*t+ux*w:.1f}')
    return 'M'+'L'.join(d)
line=lambda P,v,w,h,c:f'<svg class="{c}" viewBox="0 0 {w} {h}" aria-hidden="true"><path d="{wave(P,v)}" fill="none" stroke="#073f4c" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><path d="{wave(P,v)}" fill="none" stroke="#ffb23e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
path='''<!--path--><style>
.title{margin-top:18px;padding:4px 12px 8px;width:min(86vw,440px)}.title h1{font-size:clamp(25px,6.500vw,34px)}.title p{margin-top:0}
header>svg{-webkit-mask-image:linear-gradient(transparent,#000 130px);mask-image:linear-gradient(transparent,#000 130px)}
#path{position:relative;width:min(100%,430px);aspect-ratio:390/648;margin:16px auto 215px}
#path h2{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
#path>svg{position:absolute;inset:0;width:100%;height:100%}#path .wide{display:none}
#path li{position:absolute;left:calc(var(--x)/390*100%);top:calc(var(--y)/648*100%);width:30.5%;aspect-ratio:1;transform:translate(-50%,-50%);background:#fff;color:#0b2a31;border:5px solid #ffb23e;border-radius:50%;box-shadow:0 0 0 5px #073f4c;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:2px;font:700 17px/1.2 "Reem Kufi",Tahoma,sans-serif}
#path li svg{width:44%}#path li:last-child svg{width:36%}#path li:last-child{font-size:16px}
@media(min-width:760px){#path{width:min(94%,1100px);aspect-ratio:1200/290;margin-bottom:240px}#path .tall{display:none}#path .wide{display:block}#path li{left:calc(var(--a)/1200*100%);top:calc(var(--b)/290*100%);width:14%;font-size:clamp(15px,1.700vw,20px)}#path li:last-child{font-size:clamp(14px,1.500vw,18px)}}
</style>
<div id="path"><h2>فقرات الرحلة</h2>'''+line(P1,1,390,648,'tall')+line(P2,0,1200,290,'wide')+'<ul>'+''.join(f'<li style="--x:{P1[i][0]};--y:{P1[i][1]};--a:{P2[i][0]};--b:{P2[i][1]}">{c}<span>{n}</span></li>' for i,(n,c) in enumerate(PATH))+'</ul></div><!--/path-->\n'
GOALS=['الأذكار والمحافظة عليها','مجاهدة النفس','عدم التساهل بالحلف','الانضباط بالوقت']
NEEDS=[('شنطة ملابس','تكفيك من الجمعة إلى الثلاثاء.'),('ملابس شتوية','خذ حذرك من البرد.'),('قميص نوم','')]
li=lambda L:''.join(f'<li><h3>{a}</h3>'+(f'<p>{b}</p>' if b else '')+'</li>' for a,b in L)
CARDS=[('الرسوم',fee),('المتطلبات',f'<ul class="ls">{li(NEEDS)}</ul>'),('الأهداف','<ul class="ls">'+li([(g,'') for g in GOALS])+'</ul>')]
front='''<style>
#front{background:var(--deep);color:#fff}#front .in{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:18px}
.pn{background:#fff;color:#0b2a31;border-radius:16px;padding:22px clamp(18px,5vw,30px)}
.pn h2{font-size:28px}.pn p{color:#43636a}.pn .big{color:#0b6e7c}
.ls>li{padding:12px 0;border-bottom:1px solid #d5dccb}.ls>li:last-child{border:0;padding-bottom:0}
</style>
<section class="band" id="front"><div class="in">'''+''.join(f'<div class="pn"><h2>{n}</h2>{b}</div>' for n,b in CARDS)+'''</div></section>
'''
from urllib.parse import quote
WA='https://wa.me/'+PHONE+'?text='+quote('أنا معكم بالسفرة\nالاسم: \nالكنية: ')
html=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>رحلة حلقة حسان بن ثابت</title>
<meta name="claude:search" content="Arabic announcement page for a study circle's group trip from Qassim to the Eastern Province. Shows a boarding-pass style ticket with the meeting point, Friday departure and Tuesday return, a sign-up form, a winding path of six circles naming the activities (boats, sailing, tow ring, quad bikes, hosting, daily contests), then the fee, packing list and goals; also how to join and what will be revealed soon, plus a short sign-up form with a confirmation step. Gulf-coast illustration in teal and sand. Also: trip invitation, group travel launch page.">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="icon-192.png"><meta name="apple-mobile-web-app-title" content="رحلة حسان"><meta name="theme-color" content="#073f4c">
<meta name="description" content="{desc}">
<meta property="og:title" content="رحلة حلقة حسان بن ثابت"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}cover.jpg">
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
open(B+'/launch.html','w',encoding='utf8').write(html);open(B+'/index.html','w',encoding='utf8').write(html)
with P() as p:
    b=p.chromium.launch();F='file://'+B+'/index.html'
    g=b.new_page(viewport={'width':1200,'height':630});g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(600)
    g.add_style_tag(content='#path{display:none!important}header{min-height:630px!important}.title{margin-top:18px!important}')
    g.screenshot(path=B+'/cover.jpg',type='jpeg',quality=82)
    g=b.new_page(viewport={'width':430,'height':900});g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(600);g.emulate_media(media='screen')
    H=g.evaluate('Math.ceil(document.querySelector("footer").getBoundingClientRect().bottom)')+2
    g.pdf(path=B+'/trip.pdf',width='430px',height=f'{H}px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
    for n,w,d in(('l',360,'light'),('d',390,'dark'),('w',820,'light')):
        g=b.new_page(viewport={'width':w,'height':844},color_scheme=d);g.goto(F,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path=f'/tmp/{n}.png');print(w,g.evaluate('document.documentElement.scrollWidth'))
