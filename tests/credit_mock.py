"""حفظ وقت المذاكرة أول بأول: إيقاف مؤقت قبل نهاية الجلسة لازم يحسب الوقت (ستريك وورود)."""
import json,subprocess,sys,time,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8815','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    if '/auth/v1/' in req.url: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in req.url else route.fulfill(status=201,content_type='application/json',body='')
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def clk(pg,s): pg.evaluate("(s)=>{var e=document.querySelector(s);if(e)e.click()}",s)
INIT="""window.__osc=0;window.__vib=0;
(function(){var C=window.AudioContext||window.webkitAudioContext;if(!C)return;var co=C.prototype.createOscillator;C.prototype.createOscillator=function(){window.__osc++;return co.apply(this,arguments)}})();
navigator.vibrate=function(){window.__vib++;return true};"""
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    ctx.add_init_script(INIT)
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.install()
    pg.goto('http://localhost:8815/index.html');pg.clock.run_for(3000)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.clock.run_for(2500)
    for i in range(3): dismiss(pg);pg.clock.run_for(600)
    pg.evaluate("(()=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='timer';document.body.appendChild(x);x.click();x.remove()})()");pg.clock.run_for(1500)
    clk(pg,'[data-a=tstart]');pg.clock.run_for(22*60*1000)
    clk(pg,'[data-a=tstart]');pg.clock.run_for(1500)
    txt=pg.locator('#tToday b').first.inner_text()
    check('إيقاف مؤقت بعد 22 دقيقة بيحسب الوقت ('+txt+')',('22' in txt) or ('21' in txt))
    clk(pg,'[data-a=tstart]');pg.clock.run_for(3*60*1000)
    clk(pg,'[data-a=tstart]');pg.clock.run_for(1500)
    txt2=pg.locator('#tToday b').first.inner_text()
    check('الاستكمال بيزيد الوقت ('+txt2+')',('25' in txt2) or ('24' in txt2))
    b.close()
except Exception as e:
  errs.append(repr(e))
srv.terminate()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
