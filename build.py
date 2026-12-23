import re,os
BASE='file://'+os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright as P
s=open('src.html',encoding='utf8').read()
if 'id="all"' not in s:
    # colours without light-dark(), for older phones
    m=re.search(r':root\{color-scheme:light dark;(.*?)\}\n:root\[data-theme=light\].*?\n',s,re.S)
    body=m[1]
    L=re.sub(r'light-dark\((#\w+),(#\w+)\)',r'\1',body)
    D=';'.join(re.sub(r'light-dark\((#\w+),(#\w+)\)',r'\2',x) for x in body.split(';') if 'light-dark' in x)
    s=s.replace(m[0],f':root{{color-scheme:light;{L}}}\n@media(prefers-color-scheme:dark){{:root:not([data-theme=light]){{color-scheme:dark;{D}}}}}\n:root[data-theme=dark]{{color-scheme:dark;{D}}}\n')
    s=s.replace('<div id="login">','''<div id="all"><h2>مهام كل شخص</h2><p>دوّر اسمك وشف اللي عليك.</p><div id="cards"></div></div>
<div id="login" hidden>''')
    s=s.replace('nav{background','''#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:0 30px;margin-top:14px}
#cards>div{padding:16px 0;border-bottom:1px solid #8d3346;break-inside:avoid}#cards p{color:#f2c3bd}#cards li{margin-top:7px}#cards li b{background:#ffb23e;color:#2a0a0f;border-radius:4px;padding:2px 8px}
nav{background''',1)
    s=s.replace("me=byHash()||","""window.tripCards=()=>PEOPLE.map((p,q)=>{const n=q+1,c=CARS.findIndex(x=>x.includes(n));return `<div><h3>${esc(p.name)}</h3><p>سيارة ${c+1}${CARS[c][0]===n?' (السائق)':''} · يجيب: ${esc(p.bring)} · ${total} ريال</p><ul>${PLAN.flatMap((d,i)=>d.flatMap(x=>Object.entries(x[3]||{}).filter(e=>e[1].includes(n)).map(([r])=>`<li><b>${esc(r)}</b> ${DAYS[i]} ${tm(x[0])}، ${esc(x[1])}</li>`))).join('')}</ul></div>`}).join('');
$('all').remove();
me=byHash()||""",1)
    open('src.html','w',encoding='utf8').write(s)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844})
    g.on('pageerror',lambda e:print('ERR',e))
    g.goto(''+BASE+'/src.html',wait_until='domcontentloaded')
    ids=['tname','tdate','due','total','stops','days','bars','q','roster','carlist']
    h=g.evaluate("ids=>Object.fromEntries(ids.map(i=>[i,document.getElementById(i).innerHTML]))",ids)
    h['cards']=g.evaluate('tripCards()')
    for i,v in h.items():
        s,n=re.subn(r'(<(\w+)[^>]*\bid="%s"[^>]*>)(</\2>)'%i,lambda m:m[1]+v+m[3],s,count=1); assert n==1,i
    open('index.html','w',encoding='utf8').write(s)
    # with script: login, welcome, menu, section
    U=BASE+'/index.html';g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(400);g.screenshot(path='/tmp/1.png')
    g.fill('#traveller','99');g.click('#lf button');assert g.inner_text('#err')
    g.fill('#traveller','h05');g.click('#lf button');g.wait_for_timeout(200);print(g.inner_text('#hi h2'));g.screenshot(path='/tmp/2.png')
    g.click('#go');g.wait_for_timeout(200);print(g.inner_text('#todo'));g.screenshot(path='/tmp/3.png',full_page=True)
    g.click('[data-go=plan]');g.wait_for_timeout(200);g.screenshot(path='/tmp/4.png');assert g.locator('section.band:visible').count()==1
    g.go_back();g.wait_for_timeout(200);assert g.is_visible('#menu');g.click('#out');g.wait_for_timeout(200);assert g.is_visible('#login')
    g.goto(U+'#h12',wait_until='domcontentloaded');g.reload(wait_until='domcontentloaded');print(g.inner_text('#hi h2'))
    # without script
    c=b.new_context(java_script_enabled=False,viewport={'width':430,'height':900});g=c.new_page()
    t=re.sub(r'<script>.*?</script>','',s,flags=re.S).replace('<details','<details open').replace('<details open open','<details open')
    t=t.replace('</head>','<style>nav{display:none}*{-webkit-print-color-adjust:exact}</style></head>')
    open('/tmp/st.html','w',encoding='utf8').write(t)
    g.goto('file:///tmp/st.html',wait_until='domcontentloaded');g.wait_for_timeout(800)
    g.emulate_media(media='screen')
    H=int(g.locator('footer').bounding_box()['y']+g.locator('footer').bounding_box()['height'])+2;print(H)
    g.screenshot(path='/tmp/b.png',full_page=True)
    g.pdf(path='trip.pdf',width='430px',height=f'{H}px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
