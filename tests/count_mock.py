"""عدّاد رحلة التوجيهي بالرئيسية وعدّاد التواريخ بالمزيد."""
import json,subprocess,sys,time,os,datetime
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8794','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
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
today=datetime.date.today()
def d(n): return (today+datetime.timedelta(days=n)).isoformat()
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8794/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    dismiss(pg);pg.wait_for_timeout(900);dismiss(pg);pg.wait_for_timeout(700);dismiss(pg);pg.wait_for_timeout(300)
    t0=pg.inner_text('#journey')
    y=today.year+(1 if today>datetime.date(today.year,6,30) else 0);exp=(datetime.date(y,6,30)-today).days
    check('الافتراضي 30/6 وتقديري',('تقديري' in t0) and str(exp) in t0 and '30/6/%d'%y in t0)
    check('رسالة تحفيزية',pg.locator('#jmsg').count()==1 and len(pg.inner_text('#jmsg'))>10)
    check('الرحلة بطاقة الرحلة بعد المعدل وديني ودنياي والوصول السريع',pg.evaluate("document.querySelector('#v-home').children[3].id")=='journey')
    pg.click('#journey [data-a=jedit]');pg.wait_for_timeout(300)
    pg.fill('#jEnd',d(100));pg.click('#journey button[type=submit]');pg.wait_for_timeout(600)
    t=pg.inner_text('#journey')
    check('باقي 100 يوم',' 100' in t.replace('\n',' ') or '100' in t)
    check('نسبة التقدم موجودة','%' in t)
    pg.click('#journey [data-a=jedit]');pg.wait_for_timeout(300)
    check('التعديل يفتح النموذج',pg.locator('#journey #jEnd').count()==1)
    pg.click('#journey [data-a=jedit]');pg.wait_for_timeout(300)
    nav(pg,'more')
    check('خيار عدّاد التواريخ بالمزيد',pg.locator('#v-more [data-v=cdn]').count()==1)
    nav(pg,'cdn')
    pg.fill('#cdT','امتحان الفيزياء');pg.fill('#cdD',d(10));pg.click('#v-cdn form button[type=submit]');pg.wait_for_timeout(400)
    pg.fill('#cdT','أول يوم مذاكرة');pg.fill('#cdD',d(-5));pg.click('#v-cdn form button[type=submit]');pg.wait_for_timeout(400)
    t=pg.inner_text('#v-cdn')
    check('باقي 10 يوم',('باقي 10 يوم' in t))
    check('مرّ 5 يوم',('مرّ 5 يوم' in t))
    check('الأقرب أول',t.index('امتحان الفيزياء')<t.index('أول يوم مذاكرة'))
    pg.on('dialog',lambda dlg:dlg.accept())
    pg.locator('#v-cdn [data-a=cdndel]').first.click();pg.wait_for_timeout(400)
    check('الحذف',pg.locator('#v-cdn [data-a=cdndel]').count()==1)
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
