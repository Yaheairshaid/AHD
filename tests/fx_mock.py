"""أجواء: كل أشكال زر الطقس ترسم بدون أخطاء."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8816','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    if '/auth/v1/' in req.url: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in req.url else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8816/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    seen=[]
    for i in range(12):
        pg.evaluate("document.querySelector('#hdrFx').click()");pg.wait_for_timeout(700)
        k=pg.evaluate("document.documentElement.getAttribute('data-fx')");seen.append(k)
        if k in('aurora','bubbles','embers','meteor'): pg.screenshot(path='/tmp/fx_%s.png'%k)
    print(seen)
    ok=all(x in seen for x in('bubbles','embers','aurora','meteor'))
    print(('PASS' if ok else 'FAIL')+' الأشكال الجديدة'); ok or fails.append('kinds')
    print(('PASS' if not errs else 'FAIL')+' بدون أخطاء JS',errs)
    b.close()
finally: srv.kill()
sys.exit(1 if fails or errs else 0)
