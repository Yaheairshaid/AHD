"""ترتيب المزيد: الطالب يرى الأسماء والترتيب والإخفاء كما ضبطها المالك."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8817','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
LAY=json.dumps({'o':['tasbih','dua'],'n':{'dua':'أذكاري','g:الروح والمواقيت':'روحي'},'h':['share']})
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='false')
    if 'app_config' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'key':'layout','value':LAY}]))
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
    pg.goto('http://localhost:8817/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    pg.click('.tab[data-v=more],[data-a=nav][data-v=more]');pg.wait_for_timeout(1500)
    t=pg.inner_text('#v-more')
    check('الاسم الجديد',('أذكاري' in t) and ('الأذكار والأدعية' not in t))
    check('اسم القسم',('روحي' in t))
    check('إخفاء عن الطالب',('بطاقة إنجازي' not in t))
    check('الترتيب',t.index('المسبحة')<t.index('أذكاري'))
    check('لا يرى ميزات المالك','للمالك فقط' not in t)
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
