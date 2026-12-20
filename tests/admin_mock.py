"""لوحة المعرّف، الدردشة، الرسائل الخاصة، بطاقة التواصل، اختيار جهاز التثبيت."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8809','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
POSTS=[]
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if 'rpc/is_admin' in u: return route.fulfill(content_type='application/json',body='true')
    if 'rpc/dm_unread' in u: return route.fulfill(content_type='application/json',body='2')
    if 'rpc/admin_dm_threads' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'student_id':'22222222-2222-2222-2222-222222222222','nick':'ليان','last_body':'مرحبا','last_at':'2026-12-20T10:00:00Z','unread':3}]))
    if 'rpc/admin_users' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'user_id':'22222222-2222-2222-2222-222222222222','nick':'ليان','last_seen':'2026-12-20T10:00:00Z','banned':False}]))
    if 'rpc/chat_send' in u:
        POSTS.append(json.loads(req.post_data)['b']);return route.fulfill(status=204,body='')
    if 'chat_msgs' in u and req.method=='GET': return route.fulfill(content_type='application/json',body=json.dumps([{'id':'a1','user_id':'33333333-3333-3333-3333-333333333333','nick':'سجى','body':'صباح الخير','is_admin':False,'status':'ok','created_at':'2026-12-20T09:00:00Z'}]))
    if 'app_config' in u: return route.fulfill(content_type='application/json',body=json.dumps([{'key':'phone','value':'0599123456'},{'key':'pinned_title','value':'إعلان مهم'}]))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in u else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def nav(pg,v): pg.evaluate("(v)=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v=v;document.body.appendChild(x);x.click();x.remove()}",v)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8809/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    nav(pg,'home');pg.wait_for_timeout(2500)
    check('بطاقة لوحة المعرّف بالرئيسية',pg.locator('#adc').count()==1)
    check('بطاقة رد المعرّف الجديد',pg.locator('#dmc').count()==1)
    check('الإعلان المثبّت',pg.locator('#pinc').count()==1)
    check('رقم التواصل ظاهر',('0599123456' in pg.locator('#cc2').inner_text()))
    nav(pg,'chat');pg.wait_for_timeout(1500)
    check('رسائل الدردشة',('صباح الخير' in pg.locator('#chList').inner_text()))
    check('أزرار الإشراف للمعرّف',pg.locator('[data-a=chban]').count()==1)
    pg.fill('#chIn','أهلا');pg.click('#v-chat button[type=submit]');pg.wait_for_timeout(800)
    check('إرسال رسالة الدردشة',POSTS==['أهلا'])
    nav(pg,'dm');pg.wait_for_timeout(1200)
    check('صفحة الرسائل الخاصة',pg.locator('#dmIn').count()==1)
    nav(pg,'admin');pg.wait_for_timeout(1500)
    check('محادثات اللوحة',('ليان' in pg.locator('#adBody').inner_text()))
    pg.click('[data-a=adopen]');pg.wait_for_timeout(1000)
    check('فتح محادثة طالب',pg.locator('#dmIn').count()==1)
    pg.click('[data-a=adclose]');pg.wait_for_timeout(600)
    pg.click('[data-a=adtab][data-v=us]');pg.wait_for_timeout(900)
    check('بحث المستخدمين',pg.locator('[data-a=adopen]').count()==1)
    pg.click('[data-a=adtab][data-v=cf]');pg.wait_for_timeout(500)
    check('نموذج الإعدادات',pg.locator('#cf_phone').count()==1)
    pg.screenshot(path='/tmp/admin_cf.png')
    pg.evaluate("(function(){var x=document.createElement('button');x.dataset.a='inst';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(500)
    check('فيديو التثبيت واختيار الجهاز',pg.locator('#instVid').count()==1 and pg.locator('#instDev .chip').count()==2)
    pg.click('#instDev .chip[data-d=ios]');pg.wait_for_timeout(300)
    check('تبديل الفيديو لآيفون',('install-ios.mp4' in pg.locator('#instVid').get_attribute('src')))
    pg.screenshot(path='/tmp/inst_ov.png')
    b.close()
except Exception as e:
  errs.append(repr(e))
srv.terminate()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
