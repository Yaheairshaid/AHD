"""رفيقي: اختيار الحيوان، الظهور بكل الشاشات، المهام، الصلاة على النبي، المستويات."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8795','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(status=200,content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if req.method=='GET' or 'rpc' in u: return route.fulfill(content_type='application/json',body='[]')
    return route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def nav(pg,v):
    pg.evaluate("(v)=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v=v;document.body.appendChild(x);x.click();x.remove()}",v);pg.wait_for_timeout(600)
def clk(pg,sel):
    pg.evaluate("(s)=>document.querySelector(s).click()",sel);pg.wait_for_timeout(350)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8795/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    dismiss(pg);pg.wait_for_timeout(900);dismiss(pg);pg.wait_for_timeout(700);dismiss(pg);pg.wait_for_timeout(300)
    check('بطاقة اختر رفيقك بالرئيسية',pg.locator('#v-home [data-v=pet]').count()==1)
    check('ما في رفيق عائم قبل الاختيار',pg.evaluate("(function(){var w=document.getElementById('petWrap');return !w||w.hidden})()"))
    nav(pg,'pet')
    check('18 حيوان للاختيار',pg.locator('#v-pet .pk').count()==18)
    clk(pg,'#v-pet .pk[data-v=fox]')
    check('الثعلب انختار',pg.locator('#v-pet .pk[data-v=fox][aria-pressed=true]').count()==1)
    check('صورة الرفيق انحمّلت',pg.evaluate("(function(){var i=document.querySelector('#v-pet .petsh img');return !!i&&i.complete&&i.naturalWidth>50})()"))
    # مهمة
    nav(pg,'tasks')
    pg.evaluate("S0=null")
    nav(pg,'home')
    check('الرفيق عائم بالرئيسية',pg.locator('#petBtn .pw img').count()==1)
    for v in ['timer','lib','more']:
        nav(pg,v);check('الرفيق ظاهر بـ '+v,pg.evaluate("(function(){var w=document.getElementById('petWrap');return !!w&&!w.hidden})()"))
    # أضف مهمة عبر واجهة المهام
    nav(pg,'tasks')
    inp=pg.locator('#v-tasks input[type=text], #v-tasks input:not([type])').first
    inp.fill('حل أسئلة فيزياء');inp.press('Enter');pg.wait_for_timeout(500)
    clk(pg,'#petBtn')
    check('اللوحة تعرض المهمة',pg.locator('#petPanel .pt').count()>=1 and 'حل أسئلة فيزياء' in pg.inner_text('#petPanel'))
    clk(pg,'#petPanel [data-a=petsal]');clk(pg,'#petPanel [data-a=petsal]')
    check('عداد الصلاة على النبي 2',pg.locator('#petPanel .psal .num').inner_text().strip()=='2')
    clk(pg,'#petPanel [data-a=ptog]')
    check('المهمة انتهت ونقاطها +10','باقي 90' in pg.inner_text('#petPanel'))
    check('مستوى 1: بدون قبعة',pg.locator('#petBtn .ph').count()==0)
    # رفع المستوى
    pg.evaluate("(function(){var x=document.createElement('button');x.dataset.a='petpick';x.dataset.v='lion';document.body.appendChild(x);x.click();x.remove()})()")
    nav(pg,'pet')
    check('الأسد',pg.locator('#v-pet .pk[data-v=lion][aria-pressed=true]').count()==1)
    nav(pg,'home')
    bb=pg.locator('#petBtn').bounding_box()
    pg.mouse.move(bb['x']+30,bb['y']+30);pg.mouse.down();pg.mouse.move(bb['x']+60,bb['y']-120,steps=6);pg.mouse.move(bb['x']+120,bb['y']-300,steps=6);pg.mouse.up();pg.wait_for_timeout(400)
    b2=pg.locator('#petBtn').bounding_box()
    check('السحب حرّك الرفيق',abs(b2['y']-bb['y'])>150)
    check('السحب ما فتح اللوحة',pg.locator('#petPanel').is_hidden())
    nav(pg,'timer');b3=pg.locator('#petBtn').bounding_box()
    check('المكان انحفظ عبر الشاشات',abs(b3['y']-b2['y'])<4 and abs(b3['x']-b2['x'])<4)
    pg.reload();pg.wait_for_timeout(3000);dismiss(pg);pg.wait_for_timeout(600)
    b4=pg.locator('#petBtn').bounding_box()
    check('المكان انحفظ بعد إعادة التحميل',b4 is not None and abs(b4['y']-b2['y'])<6)
    pg.evaluate("document.querySelector('#petBtn').click()");pg.wait_for_timeout(300)
    check('الضغط العادي يفتح اللوحة',pg.locator('#petPanel').is_visible())
    r=pg.locator('#petPanel').bounding_box()
    check('اللوحة داخل الشاشة',r['y']>=0 and r['x']>=0 and r['x']+r['width']<=392)
    # حجم + اختصارات + ديني ودنياي
    nav(pg,'home')
    w0=pg.locator('#petBtn .pw').bounding_box()['width']
    nav(pg,'pet')
    pg.evaluate("(function(){var r=document.getElementById('petSz');r.value=140;r.dispatchEvent(new Event('input',{bubbles:true}));r.dispatchEvent(new Event('change',{bubbles:true}))})()");pg.wait_for_timeout(400)
    nav(pg,'home')
    w1=pg.locator('#petBtn .pw').bounding_box()['width']
    check('تكبير الرفيق',w1>w0*1.5)
    nav(pg,'pet')
    clk(pg,'#v-pet [data-a=petlink][data-v=quran]');clk(pg,'#v-pet [data-a=petlink][data-v=tasbih]')
    check('اختصارات انختارت',pg.locator('#v-pet [data-a=petlink][aria-pressed=true]').count()==2)
    nav(pg,'home');clk(pg,'#petBtn')
    check('الاختصارات بلوحة الرفيق',pg.locator('#petPanel [data-a=petgo]').count()==2)
    clk(pg,'#petPanel [data-a=petgo][data-v=quran]')
    check('الاختصار بيفتح القرآن وبيسكّر اللوحة',pg.locator('#v-quran').is_visible() and pg.locator('#petPanel').is_hidden())
    nav(pg,'home')
    check('خيار ديني ودنياي بأول الرئيسية',pg.evaluate("document.querySelector('#v-home').firstElementChild.id")=='hub' and pg.locator('#hub .hubb').count()==4)
    clk(pg,'#hub [data-a=hubdua]')
    check('أذكار الصباح/المساء تفتح',pg.locator('#v-dua').is_visible())
    nav(pg,'home');clk(pg,'#hub [data-v=tasbih]')
    check('المسبحة تفتح',pg.locator('#v-tasbih').is_visible())
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
