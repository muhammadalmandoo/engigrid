import os
import sys, time, subprocess
from cdp import B
srv=subprocess.Popen(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'serve.js'),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))],stdout=subprocess.DEVNULL); time.sleep(.8)
b=B(); H='http://localhost:8099'; fails=0
def ok(name,cond,info=''):
    global fails
    if not cond: fails+=1
    print(('PASS ' if cond else 'FAIL ')+name+('' if cond else '  -> '+str(info)))
def set(i,v): b.ev("(function(){var e=document.getElementById('%s');e.value=%s;e.dispatchEvent(new Event('input'))})()"%(i,repr(v)))
def click(i): b.ev("document.getElementById('%s').click()"%i)
def txt(i): return b.ev("document.getElementById('%s').innerText"%i)
def lp(path,lang): return path if lang=='en' else ('/ar/' if path=='/' else '/ar'+path)
def fresh(path,lang='en'):
    b.nav(H+lp(path,lang))
try:
    # ---- asphalt
    fresh('/asphalt'); click('go'); t=txt('out')
    ok('asphalt default 822.50 t', '822.50' in t and '7,000.00' in t, t)
    ok('asphalt copy/print buttons', b.ev("document.querySelectorAll('#out .actions button').length")==2)
    set('len',''); click('go'); ok('asphalt empty err', 'Enter a value' in txt('e_len'), txt('e_len'))
    ok('asphalt err summary', 'Fix' in txt('out'))
    set('len','abc'); click('go'); ok('asphalt nan err', 'Not a valid number' in txt('e_len'))
    set('len','-5'); click('go'); ok('asphalt neg err', 'greater than 0' in txt('e_len'))
    set('len','1000'); set('waste','150'); click('go'); ok('asphalt waste range', 'Out of range' in txt('e_waste'), txt('e_waste'))
    set('waste','5'); set('wid','7,5'); click('go'); ok('asphalt comma decimal', '882' in txt('out') or 'Weight' in txt('out'), txt('out')); ok('asphalt err cleared', txt('e_wid')=='' and txt('e_waste')=='')
    set('thk','40'); click('go'); ok('asphalt thick warning', 'unusual' in txt('out'))
    set('thk','5'); set('wid','7'); set('waste','0'); set('den','2.4'); click('go'); ok('asphalt 840', '840.00' in txt('out'), txt('out'))
    ok('asphalt report text', '840.00' in b.ev("UI.report('out')") and 'Inputs' in b.ev("UI.report('out')"))
    ok('asphalt no NaN shown', 'NaN' not in txt('out') and 'Infinity' not in txt('out'))
    # ---- concrete
    fresh('/concrete'); click('go'); ok('concrete default 4', '4.000' in txt('out'), txt('out'))
    set('cnt','1.5'); click('go'); ok('concrete count int err', 'whole number' in txt('e_cnt'))
    set('cnt','0'); click('go'); ok('concrete count 0 err', txt('e_cnt')!='')
    set('cnt','8'); set('a','1.2'); set('b','1.2'); set('c','0.4'); click('go'); ok('concrete footings 4.608', '4.608' in txt('out'), txt('out'))
    b.ev("var s=document.getElementById('type');s.value='round';s.dispatchEvent(new Event('change'))"); set('dia','0.4'); set('h','3.2'); set('cnt','1'); click('go'); ok('concrete round 0.402', '0.402' in txt('out'), txt('out'))
    ok('concrete page has FAQ and mistakes', 'Frequently asked' in b.ev('document.body.innerText') and 'Common mistakes' in b.ev('document.body.innerText'))
    set('dia','0'); click('go'); ok('concrete dia zero err', 'greater than 0' in txt('e_dia'))
    # ---- survey
    fresh('/survey'); click('go1'); t=txt('out1')
    for s in ['36.8699','50','40.9666','36° 52′ 11.63″','216.8699','N 36° 52′ 11.63″ E']: ok('inverse has '+s, s in t, t)
    set('e2',''); click('go1'); ok('inverse empty err', 'Enter a value' in txt('e_e2'))
    set('e2','1000'); set('n2','2000'); click('go1'); ok('inverse same point', 'identical' in txt('out1'))
    click('tf'); click('go3'); t=txt('out3'); ok('forward 1050', '1,050.0000' in t and '2,000.0000' in t, t)
    set('faz','100'); b.ev("var s=document.getElementById('fazu');s.value='gon';"); click('go3'); ok('forward 100 gon = east', '1,050.0000' in txt('out3'), txt('out3'))
    set('faz','401'); click('go3'); ok('forward gon range err', '0 to 400' in txt('e_faz'))
    b.ev("var s=document.getElementById('fazu');s.value='dms';"); set('faz','90 0 0'); click('go3'); ok('forward dms 90', '1,050.0000' in txt('out3'))
    set('faz','10 70 0'); click('go3'); ok('forward dms minutes>=60 err', txt('e_faz')!='')
    set('faz','-5'); b.ev("document.getElementById('fazu').value='deg'"); click('go3'); ok('forward negative az err', '0 to 360' in txt('e_faz'))
    set('faz','abc'); click('go3'); ok('forward junk az err', txt('e_faz')!='')
    click('tp'); click('go2'); t=txt('out2'); ok('polygon 50 / 30', '50' in t and '30' in t and '0.0050' in t, t)
    b.ev("document.getElementById('pts').value='0,0\\n1,x\\n2,2'"); click('go2'); ok('polygon bad line 2', 'Line 2' in txt('e_pts'), txt('e_pts'))
    b.ev("document.getElementById('pts').value='0,0\\n5,5'"); click('go2'); ok('polygon <3', 'at least 3' in txt('e_pts'))
    b.ev("document.getElementById('pts').value='0,0\\n4,4\\n4,0\\n0,3'"); click('go2'); ok('polygon bowtie warns', 'cross' in txt('out2'), txt('out2'))
    b.ev("document.getElementById('pts').value='0,0\\n1,1\\n2,2'"); click('go2'); ok('polygon collinear err', 'no area' in txt('e_pts'))
    b.ev("document.getElementById('pts').value='0,0\\n10,0\\n10,5\\n0,5\\n0,0'"); click('go2'); ok('polygon closing note', 'ignored' in txt('out2') and 'Number of points' in txt('out2'))
    click('ta'); click('go4'); t=txt('out4'); ok('angle 36.8699 deg', '36° 52′ 11.64″' in t or '36° 52′ 11.6' in t, t)
    set('av','100'); b.ev("document.getElementById('avu').value='gon'"); click('go4'); t=txt('out4'); ok('angle 100 gon = 90', '90°' in t and '90° 0′ 0.00″' in t, t)
    b.ev("document.getElementById('avu').value='dms'"); set('av','12 30 0'); click('go4'); ok('angle dms 12.5', '12.5°' in txt('out4'), txt('out4'))
    set('av','12 75 0'); click('go4'); ok('angle dms invalid err', txt('e_av')!='')
    # ---- units
    fresh('/units'); t=txt('out'); ok('units 1 ft = 0.3048 m', '0.3048' in t, t)
    set('val','2,5'); ok('units comma', '0.762' in txt('out'), txt('out'))
    set('val','x'); ok('units junk err', 'Not a valid number' in txt('e_val'))
    set('val','1'); b.ev("var s=document.getElementById('cat');s.value='angle';s.dispatchEvent(new Event('change'))"); ok('units angle 1 gon = 0.9 deg', '0.9' in txt('out'), txt('out'))
    click('swap'); ok('units swap', 'deg =' in txt('out') and '1.111111 gon' in txt('out'), txt('out'))
    # ---- leveling
    fresh('/leveling'); click('go'); t=txt('out')
    for s in ['100.124','101.879','100.314','OK','2.864','2.740']: ok('leveling default has '+s, s in t, t)
    set('rlc','100.124'); click('go'); ok('leveling misclosure 0', '0.000 m' in txt('out') and 'does not match' not in txt('out'), txt('out'))
    set('rlc','100.200'); click('go'); ok('leveling misclosure warns', 'does not match' in txt('out'), txt('out'))
    b.ev("var s=document.getElementById('lm');s.value='rf';"); click('go'); ok('leveling rise/fall view', 'rise' in txt('out') and 'fall' in txt('out') and '100.124' in txt('out'), txt('out'))
    set('lv','FS 1\nBS 2'); click('go'); ok('leveling bad order err', 'first reading' in txt('e_lv'), txt('e_lv'))
    set('lv','BS 1\nBS 2\nFS 1'); click('go'); ok('leveling bad order line', 'Line 2' in txt('e_lv'), txt('e_lv'))
    set('rl0','x'); click('go'); ok('leveling start err', 'Not a valid number' in txt('e_rl0'))
    fresh('/leveling','ar'); click('go'); ok('ar leveling result', '100.124' in txt('out') and 'سليم' in txt('out'), txt('out'))
    # ---- rebar, slope, earthwork
    fresh('/rebar'); click('go'); t=txt('out')
    for s in ['0.888','1,200.00','1,065.3']: ok('rebar default has '+s, s in t, t)
    set('rn','2.5'); click('go'); ok('rebar count int err', 'whole number' in txt('e_rn'), txt('e_rn'))
    set('rn','10'); set('rd','0'); click('go'); ok('rebar dia zero err', 'greater than 0' in txt('e_rd'), txt('e_rd'))
    set('rd','60'); click('go'); ok('rebar dia warning', 'normally between' in txt('out'), txt('out'))
    fresh('/slope'); click('go1'); t=txt('out1')
    for s in ['2.500','1.4321','1 : 40','100.031']: ok('slope A has '+s, s in t, t)
    click('go2'); t=txt('out2'); ok('slope B rise 1.000', '1.000' in t and '1 : 50' in t, t)
    set('sv','-2'); set('sr','100'); click('go1'); ok('slope falling', 'falling' in txt('out1') and '-2.000' in txt('out1'), txt('out1'))
    set('sr','0'); click('go1'); ok('slope run zero err', 'greater than 0' in txt('e_sr'), txt('e_sr'))
    fresh('/earthwork'); click('go'); t=txt('out')
    for s in ['240.00','110.00','130.00','surplus']: ok('earthwork default has '+s, s in t, t)
    set('ew','0 1 1\n0 2 2'); click('go'); ok('earthwork order err', 'Line 2' in txt('e_ew') and 'larger' in txt('e_ew'), txt('e_ew'))
    set('ew','0 1'); click('go'); ok('earthwork cols err', 'Line 1' in txt('e_ew'), txt('e_ew'))
    fresh('/earthwork','ar'); click('go'); ok('ar earthwork result', '240.00' in txt('out') and 'فائض' in txt('out'), txt('out'))
    fresh('/rebar','ar'); click('go'); ok('ar rebar result', '1,065.3' in txt('out'), txt('out'))
    # ---- Arabic RTL
    fresh('/asphalt','ar'); ok('ar dir rtl', b.ev("document.documentElement.dir")=='rtl' and b.ev("document.documentElement.lang")=='ar')
    set('len',''); click('go'); ok('ar error text', 'أدخل قيمة' in txt('e_len'), txt('e_len')); set('len','1000'); click('go'); ok('ar result', '822.50' in txt('out') and 'الوزن' in txt('out'))
    ok('ar page lang link -> english same tool', b.ev("document.getElementById('langBtn').getAttribute('href')")=='/asphalt', b.ev("document.getElementById('langBtn').getAttribute('href')"))
    fresh('/asphalt','en'); ok('en page lang link -> arabic same tool', b.ev("document.getElementById('langBtn').getAttribute('href')")=='/ar/asphalt')
    fresh('/','en'); ok('en home lang link -> /ar/', b.ev("document.getElementById('langBtn').getAttribute('href')")=='/ar/')
    # ---- metadata and SEO
    for lang in ['en','ar']:
        for p in ['/','/asphalt','/concrete','/survey','/leveling','/rebar','/slope','/earthwork','/units','/methodology','/changelog','/about','/contact','/privacy','/terms']:
            fresh(p,lang)
            q=lambda x: b.ev(x)
            ok('page %s %s meta'%(lang,p), len(q('document.title'))>8 and len(q("document.querySelector('meta[name=description]').content"))>50 and q("document.querySelector('link[rel=canonical]').href")=='https://engigrid.pages.dev'+lp(p,lang) and q("document.documentElement.lang")==lang and q("document.documentElement.dir")==('rtl' if lang=='ar' else 'ltr') and q("document.querySelectorAll('link[rel=alternate][hreflang]').length")==3 and q("!!document.querySelector('meta[property=\"og:image\"]')"), (q('document.title'),q("document.querySelector('link[rel=canonical]').href")))
            ok('page %s %s has prefilled body text (no JS needed)'%(lang,p), q("document.querySelector('h1').textContent.length")>2)
    # Arabic text really in static HTML
    import urllib.request
    UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/120 Safari/537.36'}
    g=lambda u: urllib.request.urlopen(urllib.request.Request(H+u,headers=UA)).read().decode()
    h=g('/ar/survey')
    ok('ar static html has Arabic h1 and no English-only title', 'المساحة والإحداثيات' in h and '<html lang="ar" dir="rtl">' in h)
    sm=g('/sitemap.xml')
    ok('sitemap has 30 urls with hreflang', sm.count('<loc>')==30 and 'hreflang="ar"' in sm)
    # ---- horizontal overflow on phone, both languages
    for lang in ['en','ar']:
        for p in ['/','/asphalt','/concrete','/survey','/leveling','/rebar','/slope','/earthwork','/units','/methodology','/changelog','/about','/contact']:
            fresh(p,lang); b.nav(H+p,390,844,True); ov=b.ev("document.documentElement.scrollWidth>document.documentElement.clientWidth+1"); ok('no h-scroll phone %s %s'%(lang,p), not ov)
    ok('no JS errors', not b.errors, b.errors[:3])
finally:
    b.close(); srv.terminate()
print('FAILS',fails); sys.exit(1 if fails else 0)
