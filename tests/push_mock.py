"""إشعارات التذكير: بطاقة الإعدادات، التفعيل (اشتراك مزيّف)، حفظ الوقت، التعطيل، إشعار تجريبي."""
import json,subprocess,sys,time,os,base64
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8793','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
PUB=base64.urlsafe_b64encode(b'\x04'+bytes(range(64))).decode().rstrip('=')
calls=[]
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(status=200,content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if '/functions/v1/push/pubkey' in u: return route.fulfill(content_type='application/json',body=json.dumps({'pub':PUB}),headers={'access-control-allow-origin':'*'})
    if '/functions/v1/push/send' in u:
        calls.append(('send',req.post_data));return route.fulfill(content_type='application/json',body='{"ok":true}',headers={'access-control-allow-origin':'*'})
    if req.method!='GET': calls.append((u.split('/v1/')[-1].split('?')[0],req.post_data))
    if req.method=='GET' or 'rpc' in u: return route.fulfill(content_type='application/json',body='[]')
    return route.fulfill(status=201,content_type='application/json',body='')
INIT="""
window.Notification=function(){};Notification.permission='granted';Notification.requestPermission=function(){return Promise.resolve('granted')};
(function(){var sub={endpoint:'https://push.example/abc123',toJSON:function(){return {endpoint:this.endpoint,keys:{p256dh:'P256',auth:'AUTH'}}},unsubscribe:function(){window.__unsub=1;cur=null;return Promise.resolve(true)}},cur=null;
 var reg={pushManager:{getSubscription:function(){return Promise.resolve(cur)},subscribe:function(o){window.__key=o.applicationServerKey.length;cur=sub;return Promise.resolve(sub)}}};
 Object.defineProperty(navigator,'serviceWorker',{value:{ready:Promise.resolve(reg),register:function(){return Promise.resolve(reg)},addEventListener:function(){}},configurable:true});
})();"""
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block',permissions=['notifications'])
    ctx.add_init_script(INIT)
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8793/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    dismiss(pg);pg.wait_for_timeout(900);dismiss(pg);pg.wait_for_timeout(700);dismiss(pg);pg.wait_for_timeout(300)
    pg.evaluate("window.dispatchEvent(new Event('appinstalled'))");pg.wait_for_timeout(2500)
    check('عرض الإشعارات بعد التثبيت',pg.locator('#pushOv #pushGo').count()==1)
    pg.fill('#pushOvT','20:15');pg.click('#pushGo');pg.wait_for_timeout(1500)
    sv0=[json.loads(c[1]) for c in calls if c[0]=='rpc/push_save']
    check('التفعيل من النافذة حفظ الاشتراك والوقت',bool(sv0) and sv0[-1]['rm']==1215 and pg.locator('#pushOv').count()==0)
    pg.evaluate("(function(){var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='set';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(600)
    check('بطاقة الإشعارات بالإعدادات',pg.locator('#sPush [data-a=pushtog]').count()==1)
    pg.fill('#pushT','19:30');pg.dispatch_event('#pushT','change');pg.wait_for_timeout(300)
    sv=[json.loads(c[1]) for c in calls if c[0]=='rpc/push_save']
    check('الاشتراك انحفظ',bool(sv) and sv[-1]['ep']=='https://push.example/abc123' and sv[-1]['p1']=='P256' and sv[-1]['au']=='AUTH')
    check('الوقت 19:30 = 1170 دقيقة',bool(sv) and sv[-1]['rm']==1170 and sv[-1]['en'] is True)
    check('المنطقة الزمنية انرسلت',bool(sv) and isinstance(sv[-1]['tz'],int))
    check('مفتاح VAPID صحيح الطول (65)',pg.evaluate('window.__key')==65)
    check('زر التجربة ظهر',pg.locator('#sPush [data-a=pushtest]').count()==1)
    pg.click('#sPush [data-a=pushtest]');pg.wait_for_timeout(800)
    check('طلب إشعار تجريبي',any(c[0]=='send' and 'abc123' in (c[1] or '') for c in calls))
    st=[json.loads(c[1]) for c in calls if c[0]=='rpc/push_state']
    check('حالة الإشعارات انرسلت (مواقيت صلاة 3 أيام)',bool(st) and len(st[-1]['pt'])==3 and all(k in list(st[-1]['pt'].values())[0] for k in ['fajr','dhuhr','asr','maghrib','isha']))
    check('المواقيت بالدقائق منطقية',20<list(st[-1]['pt'].values())[0]['fajr']<420 and 600<list(st[-1]['pt'].values())[0]['isha']<1380)
    check('مفاتيح الصلاة والمهام مفعّلة',st[-1]['po']=={'prayer':True,'tasks':True})
    check('عدد المهام انرسل',isinstance(st[-1]['tn'],int))
    pg.click('#sPush [data-a=pushpr]');pg.wait_for_timeout(600)
    st=[json.loads(c[1]) for c in calls if c[0]=='rpc/push_state']
    check('تعطيل الصلاة انرسل',st[-1]['po']['prayer'] is False)
    pg.click('#sPush [data-a=pushtog]');pg.wait_for_timeout(1000)
    check('التعطيل: push_off + unsubscribe',any(c[0]=='rpc/push_off' for c in calls) and pg.evaluate('window.__unsub')==1)
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
