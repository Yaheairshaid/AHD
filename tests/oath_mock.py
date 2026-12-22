"""الحلفان بالإنجاز: تسجيل عادي، رفض الميكروفون برسالة واضحة، وبديل ملف الصوت."""
import json,subprocess,sys,time,os,base64
sys.path.insert(0,os.path.dirname(__file__))
from common import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8819','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
SB='https://rtzpkzjubwkcpllildms.supabase.co'
def h(route,req):
    u=req.url
    if '/auth/v1/' in u: return route.fulfill(content_type='application/json',body=json.dumps({'access_token':'t','refresh_token':'r','expires_in':3600,'user':{'id':'11111111-1111-1111-1111-111111111111'}}))
    return route.fulfill(content_type='application/json',body='[]') if req.method=='GET' or 'rpc' in u else route.fulfill(status=201,content_type='application/json',body='')
INIT="""window.__deny=false;
navigator.mediaDevices.getUserMedia=function(){if(window.__deny){var e=new Error('x');e.name='NotAllowedError';return Promise.reject(e)}return Promise.resolve({getTracks:function(){return [{stop:function(){}}]}})};
window.MediaRecorder=function(st,o){this.state='inactive';this.mimeType=(o&&o.mimeType)||'audio/webm'};
window.MediaRecorder.isTypeSupported=function(t){return t==='audio/webm'};
window.MediaRecorder.prototype.start=function(){this.state='recording';var t=this;setTimeout(function(){t.ondataavailable&&t.ondataavailable({data:new Blob(['abc'],{type:'audio/webm'})})},100)};
window.MediaRecorder.prototype.stop=function(){this.state='inactive';this.onstop&&this.onstop()};"""
errs=[];fails=[]
def check(n,ok):
    print(('PASS ' if ok else 'FAIL ')+n)
    if not ok: fails.append(n)
def toast(pg): return pg.evaluate("(document.querySelector('#toast,.toast')||{}).textContent||''")
try:
  with sync_playwright() as pw:
    b=launch(pw);ctx=b.new_context(viewport={'width':390,'height':844},service_workers='block')
    ctx.route('**/*',lambda r,q: r.abort() if 'fonts.g' in q.url else (h(r,q) if SB in q.url else r.continue_()))
    ctx.add_init_script(INIT)
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8819/index.html');pg.wait_for_timeout(2500)
    pg.fill('#aNick','اختبار');pg.fill('#aPass','Xk9-test-77');pg.click('#aGo');pg.wait_for_timeout(2500)
    for i in range(3): dismiss(pg);pg.wait_for_timeout(500)
    pg.evaluate("(()=>{var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='oath';document.body.appendChild(x);x.click();x.remove()})()");pg.wait_for_timeout(800)
    check('زر بديل الملف موجود',pg.locator('#oFile').count()==1)
    pg.click('[data-a=ostart]');pg.wait_for_timeout(600)
    check('بدأ التسجيل',pg.locator('#oTime').count()==1)
    pg.evaluate("document.querySelector('[data-a=ostop]').click()");pg.wait_for_timeout(900)
    check('انحفظ العهد',pg.locator('[data-a=oplay]').count()==1)
    pg.evaluate("window.__deny=true");pg.evaluate("document.querySelector('[data-a=ostart]').click()");pg.wait_for_timeout(500)
    t=toast(pg);check('رسالة رفض الميكروفون واضحة','مقفول' in t)
    pg.set_input_files('#oFile',files=[{'name':'a.m4a','mimeType':'audio/mp4','buffer':b'abcdef'}]);pg.wait_for_timeout(900)
    check('البديل حفظ عهداً ثانياً',pg.locator('[data-a=oplay]').count()==2)
    b.close()
finally: srv.kill()
check('بدون أخطاء JS '+str(errs),not errs)
sys.exit(1 if fails else 0)
