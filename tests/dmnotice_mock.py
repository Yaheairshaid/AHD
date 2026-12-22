"""رد المالك: نقطة حمراء على المزيد + نافذة مرة واحدة للطالب."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8821','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='false')
    if 'dms?select=id,body,created_at&from_admin=eq.true' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'id':'m1','body':'مرحباً، رديت على سؤالك','created_at':'2026-12-22T10:00:00Z'}]))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in u else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8821/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    pg.wait_for_function("document.getElementById('dmOv')||document.querySelector('.tab.hasdot')",timeout=15000)
    check('نقطة حمراء على المزيد',pg.locator('.tab[data-v=more].hasdot').count()==1)
    check('نافذة رد المالك',pg.locator('#dmOv').count()==1 and 'رديت على سؤالك' in pg.inner_text('#dmOv'))
    pg.evaluate("document.querySelector('#dmGo').click()");pg.wait_for_timeout(800)
    check('فتح محادثة المالك',pg.evaluate("document.getElementById('v-dm').innerText.indexOf('محادثة مع مالك التطبيق')>=0"))
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
