"""مزامنة الأجهزة + أبلغ عن مشكلة + رسالة عدم وجود إنترنت."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8820','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
POSTS=[];OFF={'v':False}
REM={'tasks':[{'id':'zz1','t':'مهمة من اللابتوب','done':False,'subject':'','ts':1}],'_ts':9999999999999,'user':{'name':'اختبار','stream':'العلمي'}}
def h(route,req):
    u=req.url
    if OFF['v']: return route.abort()
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if req.method=='POST' and '/feedback' in u: POSTS.append(req.post_data); return route.fulfill(status=201,content_type='application/json',body='')
    if 'user_data?select=data' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'data':REM}]))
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
    pg.on('dialog',lambda d:d.accept('التطبيق يعلق عندي'))
    pg.goto('http://localhost:8820/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    pg.evaluate("(()=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='set';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(800)
    check('بطاقة المزامنة',pg.locator('[data-a=syncnow]').count()==1)
    pg.evaluate("document.querySelector('[data-a=syncnow]').click()");pg.wait_for_timeout(1200)
    st=pg.evaluate("JSON.stringify(Object.keys(localStorage).filter(k=>k.indexOf('ahd')===0).map(k=>localStorage[k]).join(''))")
    check('المهمة من الجهاز الآخر انضمّت','مهمة من اللابتوب' in st)
    pg.evaluate("document.querySelector('[data-a=bugrep]').click()");pg.wait_for_timeout(800)
    check('أُرسل بلاغ مع معلومات الجهاز',len(POSTS)==1 and 'bug' in POSTS[0] and 'الجهاز' in POSTS[0])
    OFF['v']=True;pg.evaluate("Object.defineProperty(navigator,'onLine',{get:function(){return false}})");pg.evaluate("document.querySelector('[data-a=syncnow]').click()");pg.wait_for_timeout(900)
    check('رسالة لا يوجد إنترنت','ما في إنترنت' in pg.inner_text('#toast'))
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
