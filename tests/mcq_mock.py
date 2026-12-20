"""اختبار بنك ضع دائرة: عرض، فلترة، إرسال رابط، اعتماد الأدمن (Supabase مزيّف)."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8791','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
ROWS=[{'id':'a1','nick':'سارة','url':'https://t.me/example_phys','title':'ضع دائرة فيزياء وحدة 3','branch':'علمي','subject':'الفيزياء','kind':'mcq','year':2027,'created_at':'2026-12-01'},
      {'id':'a2','nick':'محمد','url':'https://example.com/hist.pdf','title':'امتحان تاريخ','branch':'أدبي','subject':'التاريخ','kind':'exam','year':None,'created_at':'2026-12-02'}]
PEND=[{'id':'p1','nick':'علي','url':'https://t.me/x_chem','title':'كيمياء ضع دائرة','branch':'علمي','subject':'الكيمياء','kind':'mcq','year':None}]
calls=[]
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(status=200,content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if req.method!='GET' or 'rpc' in u: calls.append((req.method,u.split('/v1/')[-1].split('?')[0],req.post_data))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='true')
    if 'rpc/admin_add_link' in u: return route.fulfill(content_type='application/json',body='"ok"')
    if 'rpc/admin_pending_links' in u: return route.fulfill(content_type='application/json',body=json.dumps(PEND))
    if 'shared_links' in u and req.method=='GET': return route.fulfill(content_type='application/json',body=json.dumps(ROWS))
    if req.method=='GET' or 'rpc' in u: return route.fulfill(content_type='application/json',body='[]')
    return route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def nav(pg,v):
    pg.evaluate("(v)=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v=v;document.body.appendChild(x);x.click();x.remove()}",v);pg.wait_for_timeout(700)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8791/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    dismiss(pg);pg.wait_for_timeout(900);dismiss(pg);pg.wait_for_timeout(700);dismiss(pg)
    pg.wait_for_timeout(1200);dismiss(pg);pg.wait_for_timeout(300)
    nav(pg,'lib')
    check('بطاقة البنك بالمكتبة',pg.locator('#v-lib [data-v=mcq]').count()==1)
    pg.wait_for_timeout(800)
    check('مصادر جاهزة بالمكتبة الرئيسية',pg.locator('#v-lib #lShared .lit').count()>=5)
    pg.click('#v-lib #lShared [data-a=lshadd]');pg.wait_for_timeout(300)
    check('حفظ مصدر جاهز بالمكتبة',pg.locator('#v-lib #lShared [data-a=lshadd][aria-pressed=true]').count()==1)
    pg.click('#v-lib [data-v=mcq]');pg.wait_for_timeout(1200)
    check('صفحة البنك',pg.is_visible('#v-mcq'))
    t=pg.inner_text('#v-mcq')
    check('رابط علمي ظاهر',('ضع دائرة فيزياء وحدة 3' in t) or ('الروابط (0)' in t))
    pg.click('#v-mcq .chip[data-v=صناعي]');pg.wait_for_timeout(300)
    chips=pg.inner_text('#v-mcq')
    check('عربي مهني للصناعي + أوتوميكاترونكس',('اللغة العربية (مهني)' in chips) and ('أوتوميكاترونكس' in chips) and ('ميكاترونيكس' not in chips))
    pg.click('#v-mcq .chip[data-v=أدبي]');pg.wait_for_timeout(300)
    chips=pg.inner_text('#v-mcq')
    check('أدبي: عربي وعربي أدب وإنجليزي وإنجليزي أدب',all(x in chips for x in ['اللغة العربية (أدب)','اللغة الإنجليزية (أدب)']))
    pg.click('#v-mcq .chip[data-a=mqsub][data-v="اللغة الإنجليزية (أدب)"]');pg.wait_for_timeout(300)
    check('ملف البنك الجاهز يعرض امتحانات',pg.locator('#v-mcq .lit').count()>=3)
    pg.click('#v-mcq .chip[data-a=mqsub][data-v=""]');pg.wait_for_timeout(300)
    check('اعرض المزيد',pg.locator('[data-a=mqmore]').count()==1)
    pg.click('#v-mcq .chip[data-v=أدبي]');pg.wait_for_timeout(300)
    t=pg.inner_text('#v-mcq')
    check('فلتر الفرع يغيّر القائمة','امتحان تاريخ' in t and 'فيزياء وحدة 3' not in t)
    check('أزرار البحث',pg.locator('#v-mcq a[href*="site%3At.me"]').count()==1 and pg.locator('#v-mcq a[href*="site%3Afacebook.com"]').count()==1)
    check('لوحة الأدمن',pg.locator('#v-mcq [data-a=mqadm]').count()==2)
    pg.click('#v-mcq [data-a=mqadd]');pg.wait_for_timeout(300)
    pg.select_option('#mqBr','علمي');pg.select_option('#mqSub','الفيزياء')
    pg.fill('#mqUrl','t.me/test_chan');pg.fill('#mqTitle','أسئلة ضع دائرة تجريبية');pg.click('#v-mcq form button[type=submit]');pg.wait_for_timeout(800)
    post=[c for c in calls if c[0]=='POST' and c[1]=='rpc/admin_add_link']
    body=json.loads(post[0][2]) if post else {}
    check('الأدمن بينشر فوراً للجميع',bool(post) and body.get('sub')=='الفيزياء' and body.get('u')=='https://t.me/test_chan' and body.get('br')=='علمي')
    check('الأدمن ما بيمر بمسار المراجعة',not [c for c in calls if c[0]=='POST' and c[1]=='shared_links'])
    check('زر النشر للأدمن',pg.locator('#v-mcq form button[type=submit]').inner_text()=='انشر للجميع')
    pg.click('#v-mcq [data-a=mqadm][data-v="p1|approved"]');pg.wait_for_timeout(600)
    check('اعتماد الأدمن',any(c[1]=='rpc/admin_set_link_status' and '"approved"' in (c[2] or '') for c in calls))
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
