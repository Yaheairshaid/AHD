import os,json,random,string
from playwright.sync_api import sync_playwright
CHROME=os.environ.get('CHROME')  # محلياً: /usr/bin/google-chrome
def launch(pw):
    return pw.chromium.launch(executable_path=CHROME,args=['--no-sandbox']) if CHROME else pw.chromium.launch(args=['--no-sandbox'])
def rnd(n=6): return ''.join(random.choice(string.ascii_lowercase+string.digits) for _ in range(n))
def dismiss(pg):
    pg.evaluate("(function(){var g=document.getElementById('socGate');if(g)g.remove();var h=document.getElementById('socSheet');if(h)h.remove();var c=document.getElementById('chOv');if(c)c.remove()})()")
    pg.evaluate("(function(){['recOk','iNo','instLater'].forEach(function(i){var b=document.getElementById(i);if(b)b.click()})})()")
