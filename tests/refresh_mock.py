"""تجديد الجلسة: عشرة طلبات متزامنة بتوكن منتهي = تجديد واحد فقط وبدون تسجيل خروج."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8818','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
N={'ref':0};errs=[];fails=[]
def h(route,req):
    u=req.url
    if 'grant_type=refresh_token' in u:
        N['ref']+=1
        if N['ref']>1: return route.fulfill(status=400,content_type='application/json',body=json.dumps({'error':'invalid_grant','error_description':'Invalid Refresh Token: Already Used'}))
        return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t2','refresh_token':'r2','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in u else route.fulfill(status=201,content_type='application/json',body='')
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8818/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    N['ref']=0
    # اجعل التوكن منتهياً
    pg.evaluate("(function(){var o=JSON.parse(localStorage['ahd-cloud-v1']);o.exp=1;localStorage['ahd-cloud-v1']=JSON.stringify(o)})()")
    pg.reload();pg.wait_for_timeout(3500)
    print('refresh calls',N['ref']);check('تجديد واحد فقط للتوكن',N['ref']==1)
    check('بقي مسجلاً الدخول',pg.locator('#aGo').count()==0 or not pg.locator('#aGo').is_visible())
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
