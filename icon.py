# أيقونة الشاشة الرئيسية: خط شعار حسان بن ثابت على بحر الخليج
import base64,io,os
from PIL import Image
from playwright.sync_api import sync_playwright as P
B=os.path.dirname(os.path.abspath(__file__))
i=Image.open(B+'/logo-hassan.webp');i=i.crop((0,0,i.width,441));i=i.crop(i.getchannel('A').point(lambda v:255*(v>60)).getbbox());f=io.BytesIO();i.save(f,'PNG')
d=base64.b64encode(f.getvalue()).decode()
def page(h,top):return f'''<body style="margin:0"><div style="position:relative;width:512px;height:512px;overflow:hidden;background:linear-gradient(#073f4c,#0b6e7c 80%)">
<svg viewBox="0 0 512 512" style="position:absolute;inset:0"><path fill="#ffb23e" d="M0 448c43 0 43-22 86-22s43 22 85 22 43-22 85-22 43 22 86 22 42-22 85-22 43 22 85 22v64H0z"/><path fill="#2f9fa6" d="M0 462c43 0 43-22 86-22s43 22 85 22 43-22 85-22 43 22 86 22 42-22 85-22 43 22 85 22v50H0z"/></svg>
<img src="data:image/png;base64,{d}" style="position:absolute;left:50%;top:{top}px;height:{h}px;transform:translateX(-50%)"></div>'''
with P() as p:
    b=p.chromium.launch()
    for n,s,k in(('icon-512',512,(376,34)),('icon-192',192,(376,34)),('apple-touch-icon',180,(376,34)),('icon-maskable',512,(310,82))):
        g=b.new_page(viewport={'width':512,'height':512});g.set_content(page(*k));g.wait_for_timeout(150);g.screenshot(path=f'{B}/{n}.png')
        Image.open(f'{B}/{n}.png').convert('RGB').resize((s,s),Image.LANCZOS).save(f'{B}/{n}.png')
