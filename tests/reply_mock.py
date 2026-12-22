"""الرد على رسالة محددة + التفاعلات + قائمة المالك (ينتظر ردّك)."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8823','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
A='aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa'
CHAT=[{'id':A,'user_id':'22222222-2222-4222-8222-222222222222','nick':'سالم','body':'مرحبا بالجميع','is_admin':False,'status':'ok','created_at':'2026-12-22T10:00:00Z','rt':None}]
CALLS=[]
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='false')
    if 'chat_msgs?select' in u: return route.fulfill(content_type='application/json',body=json.dumps(CHAT))
    if 'perks?select' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'title':'شكراً','body':'هدية'}]))
    if 'rpc/react_load' in u: return route.fulfill(content_type='application/json',body=json.dumps({A:{'c':{'👍':2},'m':[]}}))
    if 'rpc/react_toggle' in u: return route.fulfill(content_type='application/json',body=json.dumps({'👍':3}))
    if 'rpc/chat_send_r' in u: CALLS.append(req.post_data); return route.fulfill(content_type='application/json',body='')
    if req.method=='GET' or 'rpc' in u: return route.fulfill(content_type='application/json',body='[]')
    return route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8823/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    pg.evaluate("(()=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='chat';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(1200)
    check('زر رد على كل رسالة',pg.locator('#chList [data-a=qr]').count()==1)
    check('تفاعل 👍 مع العدد',pg.locator('#chList [data-a=rx][data-v$="|👍"]').inner_text().strip().endswith('2'))
    pg.evaluate("document.querySelector('#chList [data-a=qr]').click()");pg.wait_for_timeout(300)
    check('شريط الرد يظهر',pg.locator('#qbarC').inner_text().find('مرحبا')>=0)
    pg.fill('#chIn','ردّي على الكلام');pg.evaluate("document.querySelector('#v-chat form[data-f=chsend]').dispatchEvent(new Event('submit',{cancelable:true,bubbles:true}))");pg.wait_for_timeout(900)
    check('أُرسل الرد بالمعرّف الصحيح', len(CALLS)==1 and A in CALLS[0])
    check('الشريط انمسح بعد الإرسال',pg.locator('#qbarC').inner_text().strip()=='')
    check('لا تظهر كل التفاعلات، بس الموجودة',pg.locator('#chList [data-a=rx]').count()==1)
    box=pg.locator('#chList .chm[data-mid]').first.bounding_box()
    pg.mouse.move(box['x']+20,box['y']+10);pg.mouse.down();pg.wait_for_timeout(700);pg.mouse.up();pg.wait_for_timeout(200)
    check('الضغط المطوّل يفتح كل التفاعلات',pg.locator('.rxpick [data-a=rx]').count()==5)
    pg.evaluate("document.querySelector('.rxpick [data-a=rx]').click()");pg.wait_for_timeout(400)
    check('اختيار تفاعل يسكّر القائمة',pg.locator('.rxpick').count()==0)
    pg.evaluate("document.querySelector('#v-chat [data-a=nav]') && 0");
    pg.evaluate("(()=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='home';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(1200)
    check('الهدية الخاصة تظهر بالرئيسية',pg.locator('#perkCard').count()==1)
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
