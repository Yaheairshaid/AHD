"""رأيك يهمنا: إرسال رأي مع صورة، وعرضه للأدمن."""
import json,subprocess,sys,time,os,base64
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8797','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
posted=[];admin={'on':False}
IMG='data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEASABIAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wgALCAABAAEBAREA/8QAFBABAAAAAAAAAAAAAAAAAAAAAP/aAAgBAQABPxA='
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(status=200,content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='true' if admin['on'] else 'false')
    if 'rpc/admin_stats' in u: return route.fulfill(content_type='application/json',body=json.dumps({'total':22,'online':3,'today':9,'week':15,'new_today':2,'new_week':8,'users':[{'name':'ليان','joined':'2026-12-17T00:00:00Z','seen':'2026-12-19T10:00:00Z','points':120},{'name':None,'joined':'2026-12-18T00:00:00Z','seen':'2026-12-18T10:00:00Z','points':None}]}))
    if 'rpc/admin_feedback_set' in u: return route.fulfill(content_type='application/json',body='null')
    if 'rpc/admin_feedback' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'id':'a1','nick':'سارة','kind':'idea','msg':'اقتراح تجريبي للتطبيق','img':IMG,'status':'new','created_at':'2026-12-19T05:00:00Z'}]))
    if req.method=='POST' and u.endswith('/rest/v1/feedback'):
        posted.append(json.loads(req.post_data));return route.fulfill(status=201,content_type='application/json',body='')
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
    pg.goto('http://localhost:8797/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    dismiss(pg);pg.wait_for_timeout(900);dismiss(pg);pg.wait_for_timeout(700);dismiss(pg);pg.wait_for_timeout(300)
    check('زر الرأي بأعلى الرئيسية',pg.locator('#hdrFb').is_visible())
    pg.evaluate("document.querySelector('#hdrFb').click()");pg.wait_for_timeout(700)
    check('نموذج الرأي ظهر',pg.locator('#v-fb #fbMsg').count()==1)
    pg.evaluate("document.querySelector('#v-fb [data-v=bug]').click()");pg.wait_for_timeout(300)
    pg.fill('#fbMsg','الزر ما بشتغل عندي بالصفحة')
    # صورة حقيقية صغيرة
    from PIL import Image
    Image.new('RGB',(1600,1200),(40,120,200)).save('/tmp/fbtest.png')
    pg.set_input_files('#fbImg','/tmp/fbtest.png');pg.wait_for_timeout(1200)
    check('معاينة الصورة',pg.locator('#v-fb form img').count()==1)
    check('الرسالة بقيت بعد اختيار الصورة',pg.input_value('#fbMsg')=='الزر ما بشتغل عندي بالصفحة')
    pg.evaluate("document.querySelector('#v-fb form button[type=submit]').click()");pg.wait_for_timeout(1000)
    check('انبعث الرأي',len(posted)==1 and posted[0]['kind']=='bug' and 'الزر' in posted[0]['msg'])
    check('الصورة JPEG وصغيرة',posted and posted[0]['img'].startswith('data:image/jpeg;base64,') and len(posted[0]['img'])<440000)
    check('رجع للرئيسية بعد الإرسال',pg.locator('#v-home').is_visible())
    check('ما بيظهر قسم الأدمن للطالب',pg.locator('#v-fb #fbAdm .card').count()==0)
    admin['on']=True
    pg.reload();pg.wait_for_timeout(3000);dismiss(pg);pg.wait_for_timeout(500)
    pg.evaluate("document.querySelector('#hdrFb').click()");pg.wait_for_timeout(1200)
    check('الأدمن بيشوف الآراء',pg.locator('#v-fb #fbAdm').inner_text().find('اقتراح تجريبي')>=0)
    check('صورة الرأي ظاهرة للأدمن',pg.locator('#v-fb #fbAdm img').count()==1)
    t=pg.locator('#v-fb #fbAdm').inner_text()
    check('إحصائيات الأدمن (أرقام)',('22' in t) and ('إجمالي المسجلين' in t))
    t2=pg.locator('#v-fb #fbAdm').text_content()
    check('أسماء الداخلين وغير الظاهر',('ليان' in t2) and ('اسم غير ظاهر' in t2))
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
