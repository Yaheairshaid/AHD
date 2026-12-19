"""معدل أحلامي: بطاقة بارزة بأعلى الرئيسية."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8803','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    if '/auth/v1/' in req.url: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in req.url else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def clk(pg,s): pg.evaluate("(s)=>{var e=document.querySelector(s);if(e)e.click()}",s);pg.wait_for_timeout(500)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8803/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    check('بطاقة السؤال أول شي بالرئيسية',pg.evaluate("document.querySelector('#v-home').children[0].id")=='avgc' and pg.locator('#avV').count()==1)
    pg.fill('#avV','150');clk(pg,'#avgc button[type=submit]')
    check('رفض معدل غير منطقي',pg.locator('#avV').count()==1)
    pg.fill('#avV','٩٥٫٥');clk(pg,'#avgc button[type=submit]')
    t=pg.locator('#avgc').inner_text()
    check('عرض المعدل بالخط الكبير',('95.5' in t) and pg.locator('#avgc .num').count()==1)
    check('حجم الخط كبير',pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#avgc .num')).fontSize)")>=48)
    pg.reload();pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(400)
    check('المعدل بقي بعد إعادة التحميل','95.5' in pg.locator('#avgc').inner_text())
    clk(pg,'[data-a=avgedit]');pg.fill('#avV','97');clk(pg,'#avgc button[type=submit]')
    check('التعديل',pg.locator('#avgc').inner_text().find('97.0')>=0)
    clk(pg,'[data-a=avgedit]');clk(pg,'[data-a=avgdel]')
    check('المسح يرجّع السؤال',pg.locator('#avV').count()==1)
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
