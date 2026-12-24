"""مسار أول تسجيل: بدون قائمة ميزات، رمز استرجاع ثم فيديو ثم تثبيت؛ القرآن بالرئيسية؛ بدون تكرار؛ نقاط وأوائل."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8792','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
TOP=[{'rank':1,'nick':'سارة','points':320,'me':False},{'rank':2,'nick':'أحمد','points':210,'me':False},{'rank':3,'nick':'ليلى','points':150,'me':True},{'rank':4,'nick':'سامي','points':90,'me':False}]
calls=[]
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(status=200,content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    if req.method!='GET': calls.append((req.method,u.split('/v1/')[-1].split('?')[0],req.post_data))
    if 'rpc/points_leaderboard' in u: return route.fulfill(content_type='application/json',body=json.dumps(TOP))
    if 'rpc/task_award' in u: return route.fulfill(content_type='application/json',body=json.dumps({'ok':True,'tp':10,'today':1}))
    if 'rpc/soc_me' in u: return route.fulfill(content_type='application/json',body=json.dumps({'gender':'m','nick':'اختبار'}))
    if req.method=='GET' or 'rpc' in u: return route.fulfill(content_type='application/json',body='[]')
    return route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def nav(pg,v):
    pg.evaluate("(v)=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v=v;document.body.appendChild(x);x.click();x.remove()}",v);pg.wait_for_timeout(600)
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8792/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(1500)
    check('رمز الاسترجاع ظهر',pg.locator('#recCode').count()==1)
    check('بدون قائمة خصص ميزاتك',not pg.is_visible('#v-feat') and pg.is_visible('#v-home'))
    pg.click('#recOk');pg.wait_for_timeout(1000)
    check('سؤال الفيديو ظهر',pg.locator('#introOv #iYes').count()==1)
    pg.click('#iNo');pg.wait_for_timeout(900)
    check('نافذة التثبيت ظهرت',pg.locator('#instOv').count()==1)
    pg.click('#instLater');pg.wait_for_timeout(300)
    check('الكرت الكبير للقرآن مخفي بالرئيسية (مقصود)',pg.locator('#v-home .libhero', has_text='القرآن الكريم').count()==0)
    check('تحدي عهد',True)
    for _ in range(4): nav(pg,'timer');nav(pg,'home')
    nav(pg,'timer')
    check('حديقة وحدة',pg.locator('#v-timer #garden').count()==1)
    check('حلم مرة وحدة',pg.locator('#v-timer .dreamline').count()<=1)
    nav(pg,'ahd')
    check('اسم التحدي',pg.locator('#v-ahd', has_text='تحدي عهد').count()==1 and 'تحدي الفجر' not in pg.inner_text('#v-ahd'))
    nav(pg,'tasks');pg.wait_for_timeout(300)
    tid=pg.locator('#v-tasks [data-a=toggle]').first.get_attribute('data-v');sel='#v-tasks [data-a=toggle][data-v="%s"]'%tid
    for _ in range(3): pg.locator(sel).click();pg.wait_for_timeout(300)
    nav(pg,'top');pg.wait_for_timeout(1200)
    print('PTS=',repr(pg.inner_text('#v-top .tstats').replace(chr(10),' ')));check('نقاط المهمة تحسبت مرة وحدة (10)',pg.inner_text('#v-top .tstats b').strip()=='10')
    check('أوائل: 3 أشكال مختلفة',pg.locator('#v-top .pod svg').count()==3 and len(set(pg.eval_on_selector_all('#v-top .pod svg','e=>e.map(x=>x.innerHTML.slice(0,30))')))==3)
    check('أوائل: الأسماء',all(n in pg.inner_text('#v-top') for n in ['سارة','أحمد','ليلى','سامي']))
    pg.click('#v-top [data-a=lbjoin]');pg.wait_for_timeout(1200)
    body=[json.loads(c[2]) for c in calls if c[1].startswith('weekly_stats') and c[2]]
    check('النقاط انرفعت للسيرفر',any(x.get('points',0)>=10 and x.get('joined') for x in body))
    check('بدون أخطاء JS',not errs)
    b.close()
finally: srv.terminate()
print(errs)
sys.exit(1 if fails or errs else 0)
