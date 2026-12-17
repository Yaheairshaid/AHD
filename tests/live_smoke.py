"""اختبار على الموقع الحقيقي: تسجيل حساب، حفظ بالسيرفر، دخول من جهاز ثاني، استرجاع بالرمز.
BASE_URL=https://ahdtoj.vercel.app python tests/live_smoke.py"""
import json,os,sys,time,urllib.request
sys.path.insert(0,os.path.dirname(__file__))
from common import *
BASE=os.environ.get('BASE_URL','https://ahdtoj.vercel.app').rstrip('/')
SBU='https://rtzpkzjubwkcpllildms.supabase.co'
fails=[];errs=[]
def check(name,ok,extra=''):
    print(('PASS ' if ok else 'FAIL ')+name+(' '+str(extra) if (not ok and extra) else ''))
    if not ok: fails.append(name)
def login(pw,ctx,nick,password):
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(BASE+'/index.html');pg.wait_for_timeout(3000)
    pg.evaluate("document.querySelector('#authForm .seg button[data-v=login]').click()")
    pg.fill('#aNick',nick);pg.fill('#aPass',password);pg.click('#aGo');pg.wait_for_timeout(4000)
    return pg
nick='smoke'+rnd(5);pw1='Xk9-'+rnd(8);pw2='Zq4-'+rnd(8)
with sync_playwright() as pw:
    b=launch(pw)
    # 1) تسجيل
    c1=b.new_context(viewport={'width':390,'height':844});pg=c1.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(BASE+'/index.html');pg.wait_for_timeout(3500)
    pg.fill('#aNick',nick);pg.fill('#aPass',pw1);pg.click('#aGo');pg.wait_for_timeout(5000)
    err=pg.inner_text('#aErr') if pg.locator('#aErr').count() else ''
    check('التسجيل نجح',pg.locator('#recCode').count()==1 or pg.is_visible('#v-feat'),err)
    code=pg.inner_text('#recCode') if pg.locator('#recCode').count() else ''
    check('رمز الاسترجاع صحيح الشكل',len(code)==14,code)
    dismiss(pg);pg.wait_for_timeout(1200);dismiss(pg);pg.wait_for_timeout(900);dismiss(pg)
    # 2) حفظ بالسيرفر
    tok=pg.evaluate("(function(){try{var k=Object.keys(localStorage).filter(function(x){return /cloud|sess/i.test(x)});for(var i=0;i<k.length;i++){var j=JSON.parse(localStorage[k[i]]);if(j&&j.tok)return j.tok+'|'+j.uid}}catch(e){}return ''})()")
    pg.wait_for_timeout(7000)
    ok=False
    if tok:
        t,uid=tok.split('|');key=pg.evaluate("CLOUD&&CLOUD.key") if False else None
        req=urllib.request.Request(SBU+'/rest/v1/user_data?select=user_id&user_id=eq.'+uid,headers={'Authorization':'Bearer '+t,'apikey':os.environ.get('SB_KEY','sb_publishable_iIr7vKv7O70DEC6_rHj4Sw_ng_zigG6')})
        try: ok=len(json.load(urllib.request.urlopen(req,timeout=20)))==1
        except Exception as e: print(e)
    check('التقدم انحفظ على السيرفر',ok)
    c1.close()
    # 3) دخول من جهاز ثاني
    c2=b.new_context(viewport={'width':390,'height':844});pg2=login(pw,c2,nick,pw1)
    check('الدخول من جهاز ثاني',pg2.is_visible('#v-home') or pg2.is_visible('#v-feat'))
    # بنك ضع دائرة على السيرفر الحقيقي: التحميل + إرسال رابط (بينحذف مع الحساب التجريبي)
    pg2.wait_for_timeout(1500);dismiss(pg2)
    pg2.evaluate("(function(){var x=document.createElement('button');x.dataset.a='nav';x.dataset.v='mcq';document.body.appendChild(x);x.click();x.remove()})()");pg2.wait_for_timeout(3500)
    check('بنك ضع دائرة تحمّل',pg2.is_visible('#v-mcq') and 'تعذر تحميل' not in pg2.inner_text('#v-mcq'),pg2.inner_text('#v-mcq')[:120])
    pg2.click('#v-mcq [data-a=mqadd]');pg2.wait_for_timeout(300)
    pg2.fill('#mqUrl','https://t.me/smoke_'+rnd(6));pg2.fill('#mqTitle','smoke test link');pg2.click('#v-mcq form button[type=submit]');pg2.wait_for_timeout(3000)
    check('إرسال رابط للبنك نجح',pg2.locator('#mqUrl').count()==0,pg2.inner_text('#toast')[:80])
    # دالة الإشعارات: المفتاح العام + مسار الإرسال (ما في اشتراكات مستحقة بالفحص)
    try:
        rq=urllib.request.Request(SBU+'/functions/v1/push/pubkey',headers={'apikey':os.environ.get('SB_KEY','sb_publishable_iIr7vKv7O70DEC6_rHj4Sw_')})
        pj=json.load(urllib.request.urlopen(rq,timeout=30));check('مفتاح الإشعارات يرد',len(pj.get('pub',''))>80,pj)
        rq=urllib.request.Request(SBU+'/functions/v1/push/send',data=b'{}',method='POST',headers={'apikey':os.environ.get('SB_KEY','sb_publishable_iIr7vKv7O70DEC6_rHj4Sw_'),'Content-Type':'application/json'})
        sj=json.load(urllib.request.urlopen(rq,timeout=30));check('مسار الإرسال شغّال',sj.get('ok') is True,sj)
    except Exception as e: check('دالة الإشعارات',False,e)
    c2.close()
    # 4) استرجاع بالرمز
    c3=b.new_context(viewport={'width':390,'height':844});pg3=c3.new_page();pg3.on('pageerror',lambda e:errs.append(str(e)))
    pg3.goto(BASE+'/index.html');pg3.wait_for_timeout(3000)
    pg3.evaluate("document.querySelector('#authForm .seg button[data-v=login]').click()");pg3.click('#aForgot')
    pg3.fill('#rNick',nick);pg3.fill('#rCode',code);pg3.fill('#rPass',pw2);pg3.click('#rGo');pg3.wait_for_timeout(5000)
    check('الاسترجاع بالرمز',pg3.input_value('#aPass')==pw2,pg3.inner_text('#rErr') if pg3.locator('#rErr').count() else '')
    pg3.click('#aGo');pg3.wait_for_timeout(4000)
    check('الدخول بالكلمة الجديدة',pg3.is_visible('#v-home') or pg3.is_visible('#v-feat'))
    c3.close();b.close()
check('بدون أخطاء JS',not errs)
print('الحساب التجريبي:',nick)
sys.exit(1 if fails else 0)
