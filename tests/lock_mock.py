"""قفل التركيز: ما بتقدر تتنقل، غيابك بينحسب، وبينفتح بانتهاء الوقت."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8807','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    if '/auth/v1/' in req.url: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in req.url else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def clk(pg,s): pg.evaluate("(s)=>{var e=document.querySelector(s);if(e)e.click()}",s)
def nav(pg,v): pg.evaluate("(v)=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v=v;document.body.appendChild(x);x.click();x.remove()}",v)
def vis(pg,hidden):
    pg.evaluate("(h)=>{Object.defineProperty(document,'hidden',{value:h,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}",hidden)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install()
    pg.goto('http://localhost:8807/index.html');pg.clock.run_for(3000)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.clock.run_for(2500)
    for i in range(3): dismiss(pg);pg.clock.run_for(600)
    nav(pg,'room');pg.clock.run_for(1200)
    pg.evaluate("document.querySelector('#rLen').value='15'");clk(pg,'[data-a=roomlock]');pg.clock.run_for(1500)
    check('انقفلت الشاشة بعدّاد',pg.locator('#frOv[data-lock]').count()==1 and pg.locator('#frT').inner_text().startswith('14:'))
    check('ما في زر خروج عادي',pg.locator('[data-a=roomend]').count()==0)
    nav(pg,'home');pg.clock.run_for(800)
    check('التنقل محجوب',pg.locator('#frOv[data-lock]').count()==1 and pg.locator('#v-home').evaluate("e=>e.hidden")==True)
    pg.clock.fast_forward(5*60*1000);pg.clock.run_for(1500)
    check('العدّاد بينزل',pg.locator('#frT').inner_text().startswith('09:'))
    vis(pg,True);pg.clock.fast_forward(60*1000);vis(pg,False);pg.clock.run_for(500)
    check('الغياب بينحسب',('طلعت 1 مرة' in pg.locator('#lkAway').inner_text()))
    # خروج طارئ
    pg.evaluate("document.getElementById('lkQ').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");pg.clock.fast_forward(3000);pg.clock.run_for(500)
    check('الخروج الطارئ ما بيشتغل بضغطة قصيرة',pg.locator('#frOv[data-lock]').count()==1)
    pg.evaluate("document.getElementById('lkQ').dispatchEvent(new PointerEvent('pointerup',{bubbles:true}))")
    pg.evaluate("document.getElementById('lkQ').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))");pg.clock.fast_forward(8500);pg.clock.run_for(1500)
    check('الخروج الطارئ بعد 8 ثواني',pg.locator('#frOv').count()==0)
    # قفل كامل
    nav(pg,'room');pg.clock.run_for(1200);pg.evaluate("document.querySelector('#rLen').value='15'");clk(pg,'[data-a=roomlock]');pg.clock.run_for(1000)
    pg.clock.fast_forward(15*60*1000+3000);pg.clock.run_for(2500)
    check('بالنهاية بينفتح وبيطلع بانر',pg.locator('#frOv').count()==0 and 'خلص قفل التركيز' in pg.locator('#tmOv').inner_text())
    nav(pg,'home');pg.clock.run_for(800)
    check('التنقل رجع',pg.locator('#v-home').evaluate("e=>e.hidden")==False)
    nav(pg,'room');pg.clock.run_for(1200);pg.evaluate("document.querySelector('#rLen').value='45'");clk(pg,'[data-a=roomlock]');pg.clock.run_for(1500)
    pg.evaluate("window.onbeforeunload=null");pg.reload();pg.clock.run_for(3000)
    for i in range(2): dismiss(pg);pg.clock.run_for(600)
    check('القفل بيرجع بعد إعادة فتح التطبيق',pg.locator('#frOv[data-lock]').count()==1)
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
