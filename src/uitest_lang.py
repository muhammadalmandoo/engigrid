import sys,time,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cdp import B
srv=subprocess.Popen(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'serve.js'),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))],stdout=subprocess.DEVNULL); time.sleep(.8)
b=B(); H='http://localhost:8099'; fails=0
def ok(n,c,i=''):
    global fails
    if not c: fails+=1
    print(('PASS ' if c else 'FAIL ')+n+('' if c else ' -> '+str(i)))
def setlang(l):
    b.send('Emulation.setUserAgentOverride',{'userAgent':'Mozilla/5.0 (Linux; Android 13) Chrome/120 Mobile Safari/537.36','acceptLanguage':l})
def path(): return b.ev("location.pathname")
def clear(): b.nav(H+'/robots.txt'); b.ev("localStorage.clear()")
try:
    setlang('ar-SA,ar;q=0.9,en;q=0.8'); b.nav(H+'/robots.txt'); ok('navigator.language is ar', b.ev("navigator.languages[0]").startswith('ar'), b.ev("navigator.languages[0]"))
    clear(); b.nav(H+'/'); time.sleep(.5); ok('ar browser root -> /ar/', path()=='/ar/', path())
    clear(); b.nav(H+'/asphalt'); time.sleep(.5); ok('ar browser /asphalt -> /ar/asphalt', path()=='/ar/asphalt', path())
    clear(); b.nav(H+'/voltage-drop'); time.sleep(.5); ok('ar browser /voltage-drop -> /ar/voltage-drop', path()=='/ar/voltage-drop', path())
    ok('ar page is rtl', b.ev("document.documentElement.dir")=='rtl')
    # user presses English button -> stored, stays English
    b.ev("document.getElementById('langBtn').click()"); time.sleep(.6); ok('manual EN click goes to English', path()=='/voltage-drop', path())
    ok('stored choice en', b.ev("localStorage.getItem('eg-lang')")=='en')
    b.nav(H+'/'); time.sleep(.5); ok('after manual EN, root stays English for ar browser', path()=='/', path())
    b.nav(H+'/asphalt?x=1'); time.sleep(.5); ok('after manual EN, page stays English', path()=='/asphalt', path())
    # direct Arabic link works regardless
    b.nav(H+'/ar/rebar'); time.sleep(.4); ok('direct /ar link stays Arabic even when EN stored', path()=='/ar/rebar')
    # manual AR choice from English browser
    setlang('en-US,en;q=0.9'); clear(); b.nav(H+'/slope'); time.sleep(.4); ok('en browser stays English', path()=='/slope', path())
    b.nav(H+'/'); time.sleep(.4); ok('en browser root stays English', path()=='/')
    b.nav(H+'/slope'); time.sleep(.3)
    b.ev("document.getElementById('langBtn').click()"); time.sleep(.6); ok('manual AR click goes to Arabic', path()=='/ar/slope', path())
    ok('stored choice ar', b.ev("localStorage.getItem('eg-lang')")=='ar')
    # no cookies
    ok('no cookies set', b.ev("document.cookie")=='')
    # no language header (bot-like)
    setlang(''); clear(); b.nav(H+'/'); time.sleep(.4); ok('empty language stays English', path()=='/', path())
    # other languages
    setlang('fr-FR,fr;q=0.9'); clear(); b.nav(H+'/'); time.sleep(.4); ok('fr browser stays English', path()=='/')
    # storage blocked-safe: ar browser, hash and query preserved
    setlang('ar'); clear(); b.nav(H+'/units?a=1#x'); time.sleep(.5); ok('query kept', b.ev("location.search")=='?a=1' and path()=='/ar/units', b.ev("location.href"))
    # phone viewport
    clear(); b.nav(H+'/',390,844,True); time.sleep(.6); ok('phone ar browser lands /ar/', path()=='/ar/', path())
    # SEO: static html has hreflang + canonical and no meta refresh
    import urllib.request
    h=urllib.request.urlopen(urllib.request.Request(H+'/asphalt',headers={'User-Agent':'Googlebot/2.1','Accept-Language':'ar'})).read().decode()
    ok('crawler gets 200 English html with hreflang ar+en+canonical, no meta refresh', 'hreflang="ar"' in h and 'rel="canonical" href="https://engigrid.pages.dev/asphalt"' in h and 'http-equiv="refresh"' not in h.lower() and '<html lang="en"' in h)
    ar=urllib.request.urlopen(urllib.request.Request(H+'/ar/asphalt')).read().decode()
    ok('arabic html has no redirect script', 'eg-lang' not in ar and 'canonical" href="https://engigrid.pages.dev/ar/asphalt"' in ar)
    ok('no JS errors', not [e for e in b.errors if 'favicon.ico' not in e], b.errors[:3])
finally:
    b.close(); srv.terminate()
print('FAILS',fails); sys.exit(1 if fails else 0)
