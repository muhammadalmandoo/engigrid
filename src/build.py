import json, html, os, re, math
SRC=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(SRC); os.chdir(ROOT)   # run from anywhere: reads src/, writes the site files to the repo root
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from strings_new import EN, AR
from articles import ARTICLES
from learn_strings import LEARN_EN, LEARN_AR
EN=dict(EN); AR=dict(AR); EN.update(LEARN_EN); AR.update(LEARN_AR)
for _s,_a in ARTICLES.items():
    for _lg,_D in (('en',EN),('ar',AR)):
        _D['art_'+_s+'_h']=_a[_lg]['h1']; _D['art_'+_s+'_c']=_a[_lg]['card']; _D['art_'+_s+'_title']=_a[_lg]['title']; _D['art_'+_s+'_desc']=_a[_lg]['desc']
NAME_A,NAME_B='Engi','Grid'   # site name = NAME_A + NAME_B (logo colors the second part). Change here to rename.
NAME=NAME_A+NAME_B
SITE='https://engigrid.pages.dev'   # change here if a custom domain is added later
# Cloudflare Web Analytics token (cookie-less, privacy-friendly). Leave '' to inject nothing.
# How to enable: see README "Analytics (optional)". Paste the token from the Cloudflare dashboard here, rebuild and deploy.
ANALYTICS_TOKEN=''
T=json.load(open(os.path.join(SRC,'strings0.json'),encoding='utf-8'))
T['en'].update(EN); T['ar'].update(AR)
for _l in T:
    for _k in T[_l]: T[_l][_k]=T[_l][_k].replace('EngiKit',NAME)
    T[_l]['site_name']=NAME
assert set(T['en'])==set(T['ar']), set(T['en'])^set(T['ar'])
def ex(l): return html.escape(l, quote=True)

# ---- i18n.js ----
RUNTIME = r'''
var lang=document.documentElement.lang==='ar'?'ar':'en';
function setMeta(sel,attr,val){var m=document.querySelector(sel);if(m&&val)m.setAttribute(attr,val)}
function apply(){
 var d=T[lang];document.documentElement.lang=lang;document.documentElement.dir=d.dir;
 var els=document.querySelectorAll('[data-i18n]');
 for(var i=0;i<els.length;i++){var k=els[i].getAttribute('data-i18n');if(d[k]!==undefined)els[i].textContent=d[k]}
 var t=document.body.getAttribute('data-title');if(t&&d[t]){document.title=d[t];setMeta('meta[property="og:title"]','content',d[t])}
 var ds=document.body.getAttribute('data-desc');if(ds&&d[ds]){setMeta('meta[name="description"]','content',d[ds]);setMeta('meta[property="og:description"]','content',d[ds])}
 var b=document.getElementById('langBtn');if(b)b.textContent=d.langBtn;
 document.dispatchEvent(new CustomEvent('ek-lang',{detail:lang}));
}
window.EKI={t:function(k){return T[lang][k]||k},lang:function(){return lang}};
document.addEventListener('DOMContentLoaded',function(){apply()});
})();
'''
for _lg in ('en','ar'):
    js='(function(){\n\'use strict\';\nvar T='+json.dumps({_lg:T[_lg]},ensure_ascii=False,indent=0)+';'+RUNTIME
    open(f'i18n-{_lg}.js','w',encoding='utf-8').write(js)
if os.path.exists('i18n.js'): os.remove('i18n.js')

# ---- pages ----
L='en'
def t(k): return T[L][k]
def LP(p): return p if L=='en' else ('/ar/' if p=='/' else '/ar'+p)
OTHER={'en':'ar','ar':'en'}
NAV=[('/','nav_home'),('/asphalt','nav_asphalt'),('/concrete','nav_concrete'),('/survey','nav_survey'),('/leveling','nav_leveling'),('/rebar','nav_rebar'),('/slope','nav_slope'),('/earthwork','nav_earthwork'),('/coordinates','nav_coords'),('/geo-area','nav_geoarea'),('/pipe-slope','nav_pipe'),('/concrete-mix','nav_cmix'),('/block','nav_blk'),('/tile','nav_tl'),('/plaster','nav_pl'),('/stairs','nav_stair'),('/stirrups','nav_str'),('/voltage-drop','nav_vd'),('/electrical-power','nav_ep'),('/pf-correction','nav_pf'),('/transformer-sizing','nav_tx'),('/generator','nav_gn'),('/motor-current','nav_mf'),('/conduit-fill','nav_cf'),('/earthing-conductor','nav_ec'),('/short-circuit','nav_sc'),('/lighting-lux','nav_lx'),('/pipe-pressure-drop','nav_pd'),('/pump-power','nav_pp'),('/motor','nav_mt'),('/pump-tdh','nav_tdh'),('/fan-laws','nav_fan'),('/belt-drive','nav_belt'),('/chain-drive','nav_chain'),('/bearing-life','nav_brg'),('/lmtd','nav_lmtd'),('/cooling-load','nav_cool'),('/duct-size','nav_duct'),('/air-changes','nav_ach'),('/chilled-water','nav_chw'),('/pipe-reynolds','nav_re'),('/valve-cv','nav_cv'),('/residence-time','nav_res'),('/dilution','nav_dil'),('/conveyor-capacity','nav_cvc'),('/takt-time','nav_tk'),('/silo-volume','nav_sv'),('/pv-yield','nav_pv'),('/off-grid','nav_og'),('/wind-power','nav_wp'),('/boiler-fuel','nav_bf'),('/steel-weight','nav_sw'),('/thermal-expansion','nav_te'),('/stress-fos','nav_st'),('/beam-deflection','nav_bd'),('/bod-load','nav_bl'),('/runoff','nav_ro'),('/ppm-mg','nav_pm'),('/far','nav_fa'),('/ramp-slope','nav_rs'),('/rt60','nav_rt'),('/paint','nav_pt'),('/units','nav_units'),('/about','nav_about')]
NAVG=[('nav_g_civil','/civil',['/asphalt','/concrete','/concrete-mix','/block','/tile','/plaster','/stairs','/stirrups','/rebar','/earthwork','/slope','/pipe-slope']),('nav_g_survey','/surveying',['/survey','/leveling','/coordinates','/geo-area']),('nav_g_mech','/mechanical',['/pipe-pressure-drop','/pump-power','/motor','/pump-tdh','/fan-laws','/belt-drive','/chain-drive','/bearing-life','/lmtd']),('nav_g_elec','/electrical',['/voltage-drop','/electrical-power','/pf-correction','/transformer-sizing','/generator','/motor-current','/conduit-fill','/earthing-conductor','/short-circuit','/lighting-lux']),('nav_g_hvac','/hvac',['/cooling-load','/duct-size','/air-changes','/chilled-water']),('nav_g_chem','/chem',['/pipe-reynolds','/valve-cv','/residence-time','/dilution']),('nav_g_ind','/industrial',['/conveyor-capacity','/takt-time','/silo-volume']),('nav_g_energy','/energy',['/pv-yield','/off-grid','/wind-power','/boiler-fuel']),('nav_g_material','/materials',['/steel-weight','/thermal-expansion','/stress-fos','/beam-deflection']),('nav_g_env','/environment',['/bod-load','/runoff','/ppm-mg']),('nav_g_arch','/architecture',['/far','/ramp-slope','/rt60','/paint']),('nav_g_general',None,['/units'])]
NAVK=dict(NAV); NAVK['/learn']='nav_g_learn'; NAVK['/books']='nav_books'; NAVK['/civil']='nav_g_civil'; NAVK['/surveying']='nav_g_survey'; NAVK['/mechanical']='nav_g_mech'; NAVK['/electrical']='nav_g_elec'; NAVK['/hvac']='nav_g_hvac'; NAVK['/chem']='nav_g_chem'; NAVK['/industrial']='nav_g_ind'; NAVK['/energy']='nav_g_energy'; NAVK['/materials']='nav_g_material'; NAVK['/environment']='nav_g_env'; NAVK['/architecture']='nav_g_arch'
TOOLCARD={'/asphalt':('t_asphalt','t_asphalt_d'),'/concrete':('t_concrete','t_concrete_d'),'/survey':('t_survey','t_survey_d'),'/leveling':('t_leveling','t_leveling_d'),'/rebar':('t_rebar','t_rebar_d'),'/slope':('t_slope','t_slope_d'),'/earthwork':('t_earthwork','t_earthwork_d'),'/coordinates':('t_coords','t_coords_d'),'/geo-area':('t_geoarea','t_geoarea_d'),'/pipe-slope':('t_pipe','t_pipe_d'),'/concrete-mix':('t_cmix','t_cmix_d'),'/block':('t_blk','t_blk_d'),'/tile':('t_tl','t_tl_d'),'/plaster':('t_pl','t_pl_d'),'/stairs':('t_stair','t_stair_d'),'/stirrups':('t_str','t_str_d'),'/units':('t_units','t_units_d'),'/voltage-drop':('t_vd','t_vd_d'),'/electrical-power':('t_ep','t_ep_d'),'/pipe-pressure-drop':('t_pd','t_pd_d'),'/pump-power':('t_pp','t_pp_d'),'/motor':('t_mt','t_mt_d'),'/pump-tdh':('t_tdh','t_tdh_d'),'/fan-laws':('t_fan','t_fan_d'),'/belt-drive':('t_belt','t_belt_d'),'/chain-drive':('t_chain','t_chain_d'),'/bearing-life':('t_brg','t_brg_d'),'/lmtd':('t_lmtd','t_lmtd_d'),'/cooling-load':('t_cool','t_cool_d'),'/duct-size':('t_duct','t_duct_d'),'/air-changes':('t_ach','t_ach_d'),'/chilled-water':('t_chw','t_chw_d'),'/pipe-reynolds':('t_re','t_re_d'),'/valve-cv':('t_cv','t_cv_d'),'/residence-time':('t_res','t_res_d'),'/dilution':('t_dil','t_dil_d'),'/conveyor-capacity':('t_cvc','t_cvc_d'),'/takt-time':('t_tk','t_tk_d'),'/silo-volume':('t_sv','t_sv_d'),'/pv-yield':('t_pv','t_pv_d'),'/off-grid':('t_og','t_og_d'),'/wind-power':('t_wp','t_wp_d'),'/boiler-fuel':('t_bf','t_bf_d'),'/steel-weight':('t_sw','t_sw_d'),'/thermal-expansion':('t_te','t_te_d'),'/stress-fos':('t_st','t_st_d'),'/beam-deflection':('t_bd','t_bd_d'),'/bod-load':('t_bl','t_bl_d'),'/runoff':('t_ro','t_ro_d'),'/ppm-mg':('t_pm','t_pm_d'),'/far':('t_fa','t_fa_d'),'/ramp-slope':('t_rs','t_rs_d'),'/rt60':('t_rt','t_rt_d'),'/paint':('t_pt','t_pt_d'),'/pf-correction':('t_pf','t_pf_d'),'/transformer-sizing':('t_tx','t_tx_d'),'/generator':('t_gn','t_gn_d'),'/motor-current':('t_mf','t_mf_d'),'/conduit-fill':('t_cf','t_cf_d'),'/earthing-conductor':('t_ec','t_ec_d'),'/short-circuit':('t_sc','t_sc_d'),'/lighting-lux':('t_lx','t_lx_d')}
assert sorted(h for _,_,hs in NAVG for h in hs)==sorted(TOOLCARD)
GROUP_OF={h:(g,l) for g,l,hs in NAVG for h in hs}
def fill(k, tag_attrs=''): return f'data-i18n="{k}"'
def I(k):  # element attribute + prefilled text helper
    return f'data-i18n="{k}"', ex(t(k))
def el(tag,k,extra=''):
    return f'<{tag}{(" "+extra) if extra else ""} data-i18n="{k}">{ex(t(k))}</{tag}>'

def cards_for(hs):
    return ''.join(f'<div class="card tool"><h3 data-i18n="{TOOLCARD[h][0]}">{ex(t(TOOLCARD[h][0]))}</h3><p data-i18n="{TOOLCARD[h][1]}">{ex(t(TOOLCARD[h][1]))}</p><a class="btn" href="{LP(h)}" data-i18n="open">{ex(t("open"))}</a></div>' for h in hs)

TOOL_ART={}
for _s0,_a0 in ARTICLES.items(): TOOL_ART.setdefault(_a0['tool'],_s0)   # first article of a tool is its guide link
# Article JSON-LD on every guide (trial on generator-sizing verified live 2026-12-22 morning; generalized same day).
# Value = first-publish date documented in git history (first-add commit of articles/<slug>.html, Asia/Damascus); never invent dates.
ARTICLE_LD={'air-changes-per-hour-ach':'2026-12-16','architectural-engineering-calculations':'2026-12-10','asphalt-quantity':'2026-12-08','axial-stress-factor-of-safety':'2026-12-19','azimuth-and-back-azimuth':'2026-12-09','beam-deflection-simply-supported':'2026-12-12','bearing-rating-life-l10':'2026-12-16','belt-drive-pulleys-belt-length':'2026-12-17','block-wall-quantity':'2026-12-09','bod-load-kg-per-day-removal':'2026-12-21','boiler-fuel-consumption':'2026-12-17','chain-drive-sprockets-chain-length':'2026-12-17','chemical-engineering-calculations':'2026-12-10','chilled-water-flow':'2026-12-13','column-stirrups':'2026-12-09','concrete-footings-volume':'2026-12-09','concrete-mix-materials':'2026-12-10','concrete-slab-volume':'2026-12-09','conduit-fill-how-many-wires':'2026-12-15','conveyor-belt-capacity-tonnes-per-hour':'2026-12-21','cooling-load-room':'2026-12-10','cut-and-fill':'2026-12-08','dilution-ratio-clean-water':'2026-12-19','drain-pipe-slope-manning':'2026-12-09','duct-size-velocity':'2026-12-10','earthing-conductor-size':'2026-12-15','electrical-engineering-calculations':'2026-12-09','energy-engineering-calculations':'2026-12-10','environmental-engineering-calculations':'2026-12-10','fan-laws-speed-power':'2026-12-15','far-floor-area-ratio-coverage':'2026-12-20','generator-sizing-kva':'2026-12-13','hi-leveling':'2026-12-09','hi-vs-rise-fall':'2026-12-09','hvac-engineering-calculations':'2026-12-10','industrial-engineering-calculations':'2026-12-10','kw-to-amps':'2026-12-09','land-area-from-coordinates':'2026-12-09','latlon-to-utm':'2026-12-09','lighting-lux-lumen-method':'2026-12-14','lmtd-heat-exchanger':'2026-12-18','materials-engineering-calculations':'2026-12-10','mechanical-engineering-calculations':'2026-12-09','motor-full-load-current-amps':'2026-12-14','motor-torque-kw-rpm':'2026-12-09','off-grid-solar-system-sizing':'2026-12-16','paint-quantity-litres-cans':'2026-12-16','pipe-pressure-drop':'2026-12-09','plaster-quantity-cement-sand':'2026-12-14','plot-area-from-latitude-longitude':'2026-12-20','power-factor-correction-kvar':'2026-12-14','ppm-to-mgm3-gas-concentration':'2026-12-21','pump-power-motor-size':'2026-12-08','pump-total-dynamic-head':'2026-12-12','pv-yield-peak-sun-hours':'2026-12-13','ramp-slope-percent-ratio':'2026-12-20','rebar-weight':'2026-12-08','residence-time-tank-volume-flow':'2026-12-19','reynolds-number-pipe-flow':'2026-12-19','rt60-reverberation-time-sabine':'2026-12-20','runoff-volume-peak-flow':'2026-12-18','short-circuit-current':'2026-12-12','silo-volume-capacity-tonnes':'2026-12-21','slope-percent-gradient':'2026-12-09','stair-steps':'2026-12-09','steel-weight-members':'2026-12-10','takt-time-seconds-per-unit':'2026-12-22','thermal-expansion-length-change':'2026-12-18','tile-quantity-tiles-boxes':'2026-12-13','transformer-sizing-kva':'2026-12-10','valve-flow-coefficient-cv-kv':'2026-12-18','voltage-drop-cable-size':'2026-12-08','wind-turbine-power-calculation':'2026-12-17'}
def page(path, titlekey, desckey, body, extra_js='', nojs_tool=False, extra_head='', faq=None):
    # faq: list of (question_key, answer_key) rendered on the page; emitted as FAQPage JSON-LD. Add a pair here only when the page really shows that Q&A.
    canon=SITE+LP(path); alt_en=SITE+path; alt_ar=SITE+('/ar/' if path in ('/','/404') else '/ar'+path)  # no Arabic 404 page exists; point its alternate at the Arabic home
    other_url=(alt_ar if L=='en' else alt_en)[len(SITE):]
    AUTOLANG=('<script>(function(){try{if(localStorage.getItem("eg-lang"))return;var l=(navigator.languages&&navigator.languages[0])||navigator.language||"";if(/^ar/i.test(l))location.replace("'+other_url+'"+location.search+location.hash)}catch(e){}})()</script>') if L=='en' else ''
    def na(h,cls=''):
        on=' on' if h==path else ''
        c=(cls+on).strip()
        return f'<a href="{LP(h)}"{(" class="+chr(34)+c+chr(34)) if c else ""} data-i18n="{NAVK[h]}">{ex(t(NAVK[h]))}</a>'
    def ngrp(g,land,hs):
        inpath = path==land or path in hs or (land=='/learn' and path.startswith('/articles/'))
        if land: head=f'<a class="gh{" on" if inpath else ""}" href="{LP(land)}" data-i18n="{g}">{ex(t(g))}</a>'
        else: head=f'<span class="gh" data-i18n="{g}">{ex(t(g))}</span>'
        return f'<div class="ng {"l" if land else "nl"}">'+head+''.join(na(h) for h in hs)+'</div>'
    n=na('/')+''.join(ngrp(*g) for g in NAVG)+ngrp('nav_g_learn','/learn',['/books'])+na('/about','ab')
    crumb=''
    if path in GROUP_OF and GROUP_OF[path][1]:
        _g,_l=GROUP_OF[path]
        _cur=TOOLCARD[path][0] if path in TOOLCARD else None
        crumb=f'<p class="crumb"><a href="{LP("/")}" data-i18n="nav_home">{ex(t("nav_home"))}</a> › <a href="{LP(_l)}" data-i18n="{_g}">{ex(t(_g))}</a>'+(f' › <span data-i18n="{_cur}">{ex(t(_cur))}</span>' if _cur else '')+'</p>'
    if path.startswith('/articles/'):
        _s=path[len('/articles/'):]
        crumb=f'<p class="crumb"><a href="{LP("/")}" data-i18n="nav_home">{ex(t("nav_home"))}</a> › <a href="{LP("/learn")}" data-i18n="nav_g_learn">{ex(t("nav_g_learn"))}</a> › <span data-i18n="art_{_s}_h">{ex(t("art_"+_s+"_h"))}</span></p>'
    rel=''
    if path in GROUP_OF:
        _g,_l,_hs=next((g,l,hs) for g,l,hs in NAVG if path in hs)
        _others=[h for h in _hs if h!=path]
        if _others:
            rel=el('h2','rel_h')+'<div class="grid">'+cards_for(_others)+'</div>'
    guide=''
    if path in TOOL_ART:
        _s=TOOL_ART[path]; guide=f'<p class="rep"><span data-i18n="guide_l">{ex(t("guide_l"))}</span> <a href="{LP("/articles/"+_s)}" data-i18n="art_{_s}_h">{ex(t("art_"+_s+"_h"))}</a></p>'
    # defer: downloads run in parallel with HTML parsing; execution keeps document order
    # (i18n -> calc -> ui -> page script) and still completes before DOMContentLoaded.
    scripts=f'<script defer src="/i18n-{L}.js"></script><script defer src="/calc.js"></script><script defer src="/ui.js"></script>'+(f'<script defer src="/{extra_js}"></script>' if extra_js else '')
    if ANALYTICS_TOKEN:
        scripts+=f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon={json.dumps({"token":ANALYTICS_TOKEN},ensure_ascii=False)}></script>'
    title=ex(t(titlekey)); desc=ex(t(desckey))
    def _ld(obj):
        return '<script type="application/ld+json">'+json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('</','<'+chr(92)+'/')+'</script>'
    _lds=[]
    if path=='/':
        _lds.append({"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE,"inLanguage":["en","ar"],"description":t(desckey)})
    if path in TOOLCARD:
        _lds.append({"@context":"https://schema.org","@type":"SoftwareApplication","name":t(TOOLCARD[path][0]),"description":t(desckey),"url":canon,"applicationCategory":"EngineeringApplication","operatingSystem":"Any","isAccessibleForFree":True,"inLanguage":L,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}})
    if path.startswith('/articles/') and path[len('/articles/'):] in ARTICLE_LD:
        _slug=path[len('/articles/'):]
        _lds.append({"@context":"https://schema.org","@type":"Article","headline":t('art_'+_slug+'_h'),"description":t(desckey),"inLanguage":L,"url":canon,"mainEntityOfPage":{"@type":"WebPage","@id":canon},"image":SITE+('/og-ar.png' if L=='ar' else '/og.png'),"datePublished":ARTICLE_LD[_slug],"author":{"@type":"Organization","name":NAME,"url":SITE},"publisher":{"@type":"Organization","name":NAME,"url":SITE,"logo":{"@type":"ImageObject","url":SITE+'/icon-512.png'}}})
    # BreadcrumbList mirroring the visible crumb (articles: Home > Learn > guide; tools: Home > group > tool).
    _crumbs=None
    if path.startswith('/articles/'):
        _s=path[len('/articles/'):]
        _crumbs=[(t('nav_home'),SITE+LP('/')),(t('nav_g_learn'),SITE+LP('/learn')),(t('art_'+_s+'_h'),canon)]
    elif path in GROUP_OF and GROUP_OF[path][1] and path in TOOLCARD:
        _g,_l=GROUP_OF[path]
        _crumbs=[(t('nav_home'),SITE+LP('/')),(t(_g),SITE+LP(_l)),(t(TOOLCARD[path][0]),canon)]
    if _crumbs:
        _lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":_i+1,"name":_n,"item":_u} for _i,(_n,_u) in enumerate(_crumbs)]})
    # ItemList mirroring the visible card list (learn: every guide card; category landings: that field's tool cards).
    _items=None; _list_name=None
    if path=='/learn':
        _list_name=t('learn_h1')
        _items=[(t('art_'+_s+'_h'),SITE+LP('/articles/'+_s)) for _s in ARTICLES]
    else:
        for _g,_land,_hs in NAVG:
            if _land and path==_land:
                _list_name=t(_g)
                _items=[(t(TOOLCARD[_h][0]),SITE+LP(_h)) for _h in _hs]
                break
    if _items:
        _lds.append({"@context":"https://schema.org","@type":"ItemList","name":_list_name,"inLanguage":L,"numberOfItems":len(_items),"itemListElement":[{"@type":"ListItem","position":_i+1,"name":_n,"url":_u} for _i,(_n,_u) in enumerate(_items)]})
    # Info pages: page-type JSON-LD mirroring the visible heading/description (no owner details).
    _info={'/about':('AboutPage','ab_h1'),'/contact':('ContactPage','ct_h1'),'/books':('CollectionPage','books_h1'),'/methodology':('WebPage','m_h1'),'/changelog':('WebPage','cl_h1'),'/privacy':('WebPage','pv_h1'),'/terms':('WebPage','tm_h1')}
    if path in _info:
        _type,_h1=_info[path]
        _lds.append({"@context":"https://schema.org","@type":_type,"name":t(_h1),"description":t(desckey),"url":canon,"inLanguage":L,"isPartOf":{"@type":"WebSite","name":NAME,"url":SITE}})
        if path=='/books':
            _lds.append({"@context":"https://schema.org","@type":"ItemList","name":t('books_h1'),"inLanguage":L,"numberOfItems":len(BOOKS),"itemListElement":[{"@type":"ListItem","position":_i+1,"name":t(_k+'_t'),"url":_u} for _i,(_k,_u) in enumerate(BOOKS)]})
    if faq:
        _lds.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":t(q),"acceptedAnswer":{"@type":"Answer","text":t(a)}} for q,a in faq]})
    ld_html=''.join(_ld(o) for o in _lds)
    rep=f'<p class="rep"><a href="{LP("/contact")}" data-i18n="report_err">{ex(t("report_err"))}</a></p>' if nojs_tool else ''
    ns=f'<noscript><div class="note" data-i18n="noscript">{ex(t("noscript"))}</div></noscript>' if nojs_tool else ''
    doc=f'''<!doctype html>
<html lang="{L}" dir="{T[L]['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{AUTOLANG}
<title>{title}</title>
<meta name="description" content="{desc}">
{extra_head}<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="x-default" href="{alt_en}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website"><meta property="og:locale" content="{"ar_AR" if L=="ar" else "en_US"}"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/{"og-ar.png" if L=="ar" else "og.png"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a2540">
{ld_html}{'<link rel="preload" href="/fonts/ibm-plex-sans-arabic-regular.woff2" as="font" type="font/woff2" crossorigin>' if L=="ar" else ''}<link rel="stylesheet" href="/style.css"></head>
<body data-title="{titlekey}" data-desc="{desckey}">
<header><div class="bar"><a class="logo" href="{LP("/")}"><img src="/favicon.svg" width="34" height="34" alt="">{NAME_A}<b>{NAME_B}</b></a><nav id="nav">{n}</nav><a class="lang" id="langBtn" href="{other_url}" hreflang="{OTHER[L]}" lang="{OTHER[L]}">{ex(t("langBtn"))}</a><button class="menu" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav"><i></i><i></i><i></i><span class="sr" data-i18n="nav_menu">{ex(t("nav_menu"))}</span></button></div></header>
<main>
{ns}{crumb}{body}{guide}{rel}{rep}
</main>
<footer><div><a href="{LP("/about")}" data-i18n="foot_about">{ex(t("foot_about"))}</a><a href="{LP("/methodology")}" data-i18n="foot_method">{ex(t("foot_method"))}</a><a href="{LP("/changelog")}" data-i18n="foot_changelog">{ex(t("foot_changelog"))}</a><a href="{LP("/contact")}" data-i18n="foot_contact">{ex(t("foot_contact"))}</a><a href="{LP("/privacy")}" data-i18n="foot_privacy">{ex(t("foot_privacy"))}</a><a href="{LP("/terms")}" data-i18n="foot_terms">{ex(t("foot_terms"))}</a></div><div data-i18n="foot_copy">{ex(t("foot_copy"))}</div></footer>
{scripts}
</body></html>
'''
    fn='index.html' if path=='/' else path[1:]+'.html'
    if '/' in fn: os.makedirs(os.path.dirname(('ar/' if L=='ar' else '')+fn),exist_ok=True)
    if L=='ar': os.makedirs('ar',exist_ok=True); fn='ar/'+fn
    open(fn,'w',encoding='utf-8').write(doc)

def notes(f,ns,exk):
    li=''.join(el('li',x) for x in ns)
    return (el('h2','about_h')+el('p',exk[0])+el('h2','formula')+f'<div class="formula" style="white-space:pre-line" data-i18n="{f}">{ex(t(f))}</div>'
            +el('h2','assump')+f'<ul>{li}</ul>'+el('h2','ex_h')+el('p',exk[1]))

def field(id,lab,val='',rules='',hint=''):
    # rules is a string of data-* attributes. Text input so we can validate and show clear messages.
    return (f'<div><label for="{id}" data-i18n="{lab}">{ex(t(lab))}</label>'
            f'<input id="{id}" type="text" inputmode="decimal" autocomplete="off" value="{val}" {rules}>'
            f'<div class="ferr" id="e_{id}" role="alert"></div></div>')
POS='data-minx="0"'
def sel(id,lab,opts):
    o=''.join(f'<option value="{v}" data-i18n="{k}">{ex(t(k))}</option>' for v,k in opts)
    return f'<div><label for="{id}" data-i18n="{lab}">{ex(t(lab))}</label><select id="{id}">{o}</select></div>'
def btns(go='go',clr='clr'):
    return f'<p><button class="btn" id="{go}" type="button" data-i18n="calc">{ex(t("calc"))}</button> <button class="btn sec" id="{clr}" type="button" data-i18n="reset">{ex(t("reset"))}</button></p>'
def out(i): return f'<div class="out" id="{i}" aria-live="polite"></div>'

def art_card(s):
    return f'<div class="card tool"><h3 data-i18n="art_{s}_h">{ex(t("art_"+s+"_h"))}</h3><p data-i18n="art_{s}_c">{ex(t("art_"+s+"_c"))}</p><a class="btn" href="{LP("/articles/"+s)}" data-i18n="read">{ex(t("read"))}</a></div>'
def art_cards():
    return ''.join(art_card(s) for s in ARTICLES)
def related_articles(slug):
    # Same-tool guides first, then guides for other tools in the same field (or, for a
    # field-overview guide whose tool is the field landing page, that field's guides).
    tool=ARTICLES[slug]['tool']
    if tool in GROUP_OF:
        landing=GROUP_OF[tool][1]
        group_tools=next(hs for _g,_l,hs in NAVG if tool in hs)
    else:
        landing=tool
        group_tools=next((hs for _g,_l,hs in NAVG if _l==tool),[])
    same=[s for s,a in ARTICLES.items() if s!=slug and a['tool']==tool]
    overview=[s for s,a in ARTICLES.items() if s!=slug and landing and a['tool']==landing]
    field=[s for s,a in ARTICLES.items() if s!=slug and a['tool']!=tool and a['tool'] in group_tools]
    return (same+overview+field)[:4]
def learn_cards():
    return (f'<div class="card tool"><h3 data-i18n="learn_art_h">{ex(t("learn_art_h"))}</h3><p data-i18n="learn_card_a">{ex(t("learn_card_a"))}</p><a class="btn" href="{LP("/learn")}" data-i18n="read">{ex(t("read"))}</a></div>'
            f'<div class="card tool"><h3 data-i18n="nav_books">{ex(t("nav_books"))}</h3><p data-i18n="learn_card_b">{ex(t("learn_card_b"))}</p><a class="btn" href="{LP("/books")}" data-i18n="read">{ex(t("read"))}</a></div>')
BOOKS=[('books_b1','https://www.publications.usace.army.mil/Portals/76/Publications/EngineerManuals/EM_1110-1-1005.pdf'),('books_b2','https://openstax.org/details/books/university-physics-volume-1'),('books_b3','https://ocw.mit.edu/')]
for L in ('en','ar'):
    # home
    page('/','home_title','home_desc',f'''<section class="hero">{el("h1","home_h1")}{el("p","site_tag",'style="font-size:1.1rem"')}{el("p","home_p1")}{el("p","home_p2")}</section>
    <p class="srch"><label for="q" data-i18n="srch_l">{ex(t("srch_l"))}</label><input id="q" type="search" autocomplete="off"></p><p id="qn" class="note" hidden data-i18n="srch_none">{ex(t("srch_none"))}</p>
    <p><span data-i18n="jump_l">{ex(t("jump_l"))}</span> {" ".join(f'<a href="#cat-{(land[1:] if land else "general")}" data-i18n="{g}">{ex(t(g))}</a>' for g,land,hs in NAVG)}</p>
    {el("h2","start_h")}{el("p","start_p")}<div class="grid">{cards_for(['/concrete','/rebar','/concrete-mix','/asphalt','/block','/voltage-drop','/pump-power','/survey'])}</div>
    {"".join(f'<h2 id="cat-{(land[1:] if land else "general")}" data-i18n="{g}">{ex(t(g))}</h2>'+"<div class=grid>"+cards_for(hs)+"</div>" for g,land,hs in NAVG)}
    {el("h2","nav_g_learn")}<div class=grid>{learn_cards()}</div>
    {el("h2","home_h2")}{el("p","home_why")}
    <div class="note"><strong data-i18n="home_note_h">{ex(t("home_note_h"))}</strong>: <span data-i18n="home_note">{ex(t("home_note"))}</span></div>''')

    page('/asphalt','a_title','a_desc',f'''{el("h1","a_h1")}{el("p","a_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('len','a_len','1000',POS)}{field('wid','a_wid','7',POS)}{field('thk','a_thk','5',POS+' data-max="100"')}{field('den','a_den','2.35',POS+' data-max="5"')}{field('waste','a_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('a_f',['a_n1','a_n2','a_n3','a_n4'],('a_about','a_ex'))}''','asphalt.js',True)

    page('/concrete','c_title','c_desc',f'''{el("h1","c_h1")}{el("p","c_intro")}
    <div class="card"><div class="inputs"><div><label for="type" data-i18n="c_type">{ex(t("c_type"))}</label><select id="type"><option value="box" data-i18n="c_box">{ex(t("c_box"))}</option><option value="round" data-i18n="c_round">{ex(t("c_round"))}</option></select></div>
    <div class="row" id="boxf">{field('a','c_a','5',POS)}{field('b','c_b','4',POS)}{field('c','c_c','0.2',POS)}</div>
    <div class="row" id="roundf" hidden>{field('dia','c_dia','0.5',POS)}{field('h','c_h','3',POS)}</div>
    <div class="row">{field('cnt','c_cnt','1','data-min="1" data-int="1" data-max="1000000"')}{field('waste','c_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('c_f',['c_n1','c_n2','c_n3'],('c_about','c_ex'))}
    {el("h2","mist_h")}<ul>{"".join(el("li",f"c_m{i}") for i in range(1,5))}</ul>
    {el("h2","faq_h")}{"".join(el("h3",f"c_q{i}")+el("p",f"c_a{i}") for i in range(1,5))}
    {el("h2","ref_h")}<ul>{"".join(el("li",f"c_r{i}") for i in range(1,4))}</ul>''','concrete.js',True,faq=[(f'c_q{i}',f'c_a{i}') for i in range(1,5)])

    ANG=[('deg','u_deg'),('gon','u_gon'),('dms','u_dms')]
    ANG4=ANG+[('rad','u_rad')]
    page('/survey','s_title','s_desc',f'''{el("h1","s_h1")}{el("p","s_intro")}
    <div class="tabs"><button class="btn" id="tl" type="button" data-i18n="s_line">{ex(t("s_line"))}</button><button class="btn sec" id="tf" type="button" data-i18n="s_fwd">{ex(t("s_fwd"))}</button><button class="btn sec" id="tp" type="button" data-i18n="s_poly">{ex(t("s_poly"))}</button><button class="btn sec" id="ta" type="button" data-i18n="s_ang">{ex(t("s_ang"))}</button></div>
    <div class="card" id="pl"><div class="inputs"><div class="row">{field('e1','s_e1','1000')}{field('n1','s_n1','2000')}{field('e2','s_e2','1030')}{field('n2','s_n2','2040')}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card" id="pf" hidden><div class="inputs"><div class="row">{field('fe','s_fe','1000')}{field('fn','s_fn','2000')}{field('faz','s_faz','90')}{sel('fazu','s_unit',ANG)}{field('fd','s_fd','50','data-min="0"')}</div><p class="hint" data-i18n="s_hint">{ex(t("s_hint"))}</p>{btns('go3','clr3')}</div>{out('out3')}</div>
    <div class="card" id="pp" hidden><div class="inputs"><label for="pts" data-i18n="s_pts">{ex(t("s_pts"))}</label><textarea id="pts" spellcheck="false">0,0
    10,0
    10,5
    0,5</textarea><div class="ferr" id="e_pts" role="alert"></div><p class="hint" data-i18n="s_pts_hint">{ex(t("s_pts_hint"))}</p><p><button class="btn" id="go2" type="button" data-i18n="calc">{ex(t("calc"))}</button></p></div>{out('out2')}</div>
    <div class="card" id="pa" hidden><div class="inputs"><div class="row">{field('av','s_av','36.8699')}{sel('avu','s_unit',ANG4)}</div><p class="hint" data-i18n="s_hint">{ex(t("s_hint"))}</p>{btns('go4','clr4')}</div>{out('out4')}</div>
    {notes('s_f',['s_k1','s_k2','s_k3','s_k4'],('s_about','s_ex'))}''','survey.js',True)

    page('/leveling','l_title','l_desc',f'''{el("h1","l_h1")}{el("p","l_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('rl0','l_start','100')}{field('rlc','l_close','')}{sel('lm','l_method',[('hi','l_hi'),('rf','l_rf')])}{sel('ld','l_dist',[('no','l_dist_no'),('eq','l_dist_eq')])}</div>
    <label for="lv" data-i18n="l_readings">{ex(t("l_readings"))}</label><textarea id="lv" rows="7" spellcheck="false" dir="ltr">{ex(t("l_ex_default"))}</textarea><div class="ferr" id="e_lv" role="alert"></div>
    {btns()}</div>{out('out')}</div>
    {notes('l_f',['l_n1','l_n2','l_n3','l_n4','l_n5'],('l_about','l_ex'))}''','leveling.js',True)

    page('/rebar','r_title','r_desc',f'''{el("h1","r_h1")}{el("p","r_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('rd','r_dia','12',POS+' data-max="100"')}{field('rl','r_len','12',POS)}{field('rn','r_cnt','100','data-min="1" data-int="1" data-max="1000000"')}{field('rw','r_waste','0','data-min="0" data-max="100"')}{field('rs','r_stock','12',POS+' data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('r_f',['r_n1','r_n2','r_n3'],('r_about','r_ex'))}
    {el("h2","r_tbl_h")}<table class="tbl"><thead><tr><th data-i18n="r_tbl_d">{ex(t("r_tbl_d"))}</th><th data-i18n="r_tbl_k">{ex(t("r_tbl_k"))}</th></tr></thead><tbody>{"".join(f'<tr><td>{d}</td><td>{math.pi*d*d/4*7850e-6:.3f}</td></tr>' for d in (6,8,10,12,14,16,18,20,22,25,28,32,40))}</tbody></table>{el("p","r_tbl_n")}''','rebar.js',True)

    page('/concrete-mix','cm_title','cm_desc',f'''{el("h1","cm_h1")}{el("p","cm_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('mv','cm_v','1',POS)}{field('mc','cm_c','1',POS)}{field('ms','cm_s','2','data-min="0"')}{field('mg','cm_g','4','data-min="0"')}{field('mw','cm_w_c','0.5',POS+' data-max="2"')}{field('mx','cm_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('cm_f',['cm_n1','cm_n2','cm_n3','cm_n4'],('cm_about','cm_ex'))}''','concretemix.js',True)

    page('/block','bw_title','bw_desc',f'''{el("h1","bw_h1")}{el("p","bw_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('len','bw_len','10',POS)}{field('hgt','bw_hgt','3',POS)}{field('open','bw_open','0','data-min="0"')}{field('blk_l','bw_bl','0.4',POS)}{field('blk_h','bw_bh','0.2',POS)}{field('blk_t','bw_bt','0.2',POS)}{field('jt','bw_jt','0.01','data-min="0" data-max="0.05"')}{field('mixc','bw_c','1',POS)}{field('mixs','bw_s','4',POS)}{field('bw','bw_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('bw_f',['bw_n1','bw_n2','bw_n3','bw_n4'],('bw_about','bw_ex'))}''','block.js',True)

    page('/tile','tl_title','tl_desc',f'''{el("h1","tl_h1")}{el("p","tl_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('len','tl_len','5',POS)}{field('wid','tl_wid','4',POS)}{field('tl','tl_tl','60',POS)}{field('tw','tl_tw','60',POS)}{field('gap','tl_gap','3','data-min="0" data-max="50"')}{field('thk','tl_thk','10',POS)}{field('waste','tl_waste','10','data-min="0" data-max="100"')}{field('perbox','tl_perbox','4','data-min="1" data-int="1" data-max="1000"')}</div>{btns()}</div>{out('out')}</div>
    {notes('tl_f',['tl_n1','tl_n2','tl_n3','tl_n4'],('tl_about','tl_ex'))}
    {el("h2","mist_h")}<ul>{"".join(el("li",f"tl_m{i}") for i in range(1,4))}</ul>''','tile.js',True)

    page('/plaster','pl_title','pl_desc',f'''{el("h1","pl_h1")}{el("p","pl_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('area','pl_area','50',POS)}{field('thk','pl_thk','12',POS)}{field('mixc','pl_c','1',POS)}{field('mixs','pl_s','4','data-min="0"')}{field('waste','pl_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('pl_f',['pl_n1','pl_n2','pl_n3','pl_n4'],('pl_about','pl_ex'))}
    {el("h2","mist_h")}<ul>{"".join(el("li",f"pl_m{i}") for i in range(1,4))}</ul>''','plaster.js',True)

    page('/stairs','stair_title','stair_desc',f'''{el("h1","stair_h1")}{el("p","stair_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('rise_total','stair_rise','2.9',POS)}{field('riser_t','stair_rt','0.17',POS)}{field('tread','stair_tread','0.28',POS)}{field('width','stair_width','1.2',POS)}{field('sw','stair_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('stair_f',['stair_n1','stair_n2','stair_n3','stair_n4'],('stair_about','stair_ex'))}''','stairs.js',True)

    page('/stirrups','str_title','str_desc',f'''{el("h1","str_h1")}{el("p","str_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('col_h','str_h','3',POS)}{field('sp','str_sp','0.15',POS)}{field('cb','str_b','0.3',POS)}{field('ch','str_hh','0.5',POS)}{field('cover','str_c','0.04','data-min="0" data-max="0.1"')}{field('sdia','str_d','8',POS+' data-max="40"')}{field('ncol','str_n','1','data-min="1" data-int="1" data-max="100000"')}{field('sr_waste','str_waste','0','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('str_f',['str_n1','str_n2','str_n3','str_n4'],('str_about','str_ex'))}''','stirrups.js',True)

    page('/slope','k_title','k_desc',f'''{el("h1","k_h1")}{el("p","k_intro")}
    <div class="card"><h3 data-i18n="k_a">{ex(t("k_a"))}</h3><div class="inputs"><div class="row">{field('sr','k_run','100',POS)}{field('sv','k_rise','2.5')}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card"><h3 data-i18n="k_b">{ex(t("k_b"))}</h3><div class="inputs"><div class="row">{field('sp','k_pct','2')}{field('sd','k_run','50',POS)}</div>{btns('go2','clr2')}</div>{out('out2')}</div>
    {notes('k_f',['k_n1','k_n2','k_n3'],('k_about','k_ex'))}''','slope.js',True)

    page('/earthwork','w_title','w_desc',f'''{el("h1","w_h1")}{el("p","w_intro")}
    <div class="card"><div class="inputs"><label for="ew" data-i18n="w_sections">{ex(t("w_sections"))}</label><textarea id="ew" rows="7" spellcheck="false" dir="ltr">{ex(t("w_ex_default"))}</textarea><div class="ferr" id="e_ew" role="alert"></div>
    {btns()}</div>{out('out')}</div>
    {notes('w_f',['w_n1','w_n2','w_n3'],('w_about','w_ex'))}''','earthwork.js',True)

    page('/coordinates','g_title','g_desc',f'''{el("h1","g_h1")}{el("p","g_intro")}
    <div class="card"><h3 data-i18n="g_a">{ex(t("g_a"))}</h3><div class="inputs"><div class="row">{field('glat','g_lat','33.5138','data-min="-80" data-max="84"')}{field('glon','g_lon','36.2765','data-min="-180" data-max="180"')}{field('gz','g_zonef','','data-optional="1"')}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card"><h3 data-i18n="g_b">{ex(t("g_b"))}</h3><div class="inputs"><div class="row">{field('uz','g_zone','37','data-min="1" data-max="60" data-int="1"')}{sel('uh','g_hem',[('N','g_hemN'),('S','g_hemS')])}{field('ue','g_east','250000','data-min="0" data-max="1000000"')}{field('un','g_north','3700000','data-min="0" data-max="10000000"')}</div>{btns('go2','clr2')}</div>{out('out2')}</div>
    {notes('g_f',['g_n1','g_n2','g_n3','g_n4'],('g_about','g_ex'))}''','coordinates.js',True)

    page('/geo-area','h_title','h_desc',f'''{el("h1","h_h1")}{el("p","h_intro")}
    <div class="card"><div class="inputs"><label for="gp" data-i18n="h_pts">{ex(t("h_pts"))}</label><textarea id="gp" rows="7" spellcheck="false" dir="ltr">{ex(t("h_ex_default"))}</textarea><div class="ferr" id="e_gp" role="alert"></div><p class="hint" data-i18n="h_pts_hint">{ex(t("h_pts_hint"))}</p>
    {btns()}</div>{out('out')}</div>
    {notes('h_f',['h_n1','h_n2','h_n3','h_n4'],('h_about','h_ex'))}''','geoarea.js',True)

    page('/pipe-slope','q_title','q_desc',f'''{el("h1","q_h1")}{el("p","q_intro")}
    <div class="card"><h3 data-i18n="q_a">{ex(t("q_a"))}</h3><div class="inputs"><div class="row">{field('pu','q_up','100.00')}{field('pd','q_dn','99.00')}{field('pl','q_len','50',POS)}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card"><h3 data-i18n="q_b">{ex(t("q_b"))}</h3><div class="inputs"><div class="row">{field('pdm','q_dia','300',POS+' data-max="10000"')}{field('ps','q_pct','1',POS+' data-max="100"')}{field('pn','q_n','0.013',POS+' data-max="0.1"')}{field('pyd','q_depth','100',POS+' data-max="100"')}</div>{btns('go2','clr2')}</div>{out('out2')}</div>
    {notes('q_f',['q_n1','q_n2','q_n3'],('q_about','q_ex'))}''','pipeslope.js',True)

    for (g,lp,hs),pre in zip(NAVG[:11],('civil','surv','mech','elec','hvac','chem','ind','energy','materials','environment','architecture')):
        page(lp,pre+'_title',pre+'_desc',el('h1',pre+'_h1')+el('p',pre+'_intro')+'<div class="grid">'+cards_for(hs)+'</div>')

    page('/voltage-drop','vd_title','vd_desc',f'''{el("h1","vd_h1")}{el("p","vd_intro")}
    <div class="card"><div class="inputs"><div class="row">{sel('vs','vd_sys',[('3','vd_s3'),('1','vd_s1')])}{sel('vm','vd_mat',[('cu','vd_cu'),('al','vd_al')])}{field('vi','vd_i','100',POS)}{field('vl','vd_l','100',POS)}{field('vsec','vd_s','35',POS)}{field('vv','vd_v','400',POS)}{field('vpf','vd_pf','0.9',POS+' data-max="1"')}{field('vmax','vd_max','3',POS+' data-max="20"')}</div>{btns()}</div>{out('out')}</div>
    {notes('vd_f',['vd_n1','vd_n2','vd_n3','vd_n4'],('vd_about','vd_ex'))}''','voltagedrop.js',True)

    page('/electrical-power','ep_title','ep_desc',f'''{el("h1","ep_h1")}{el("p","ep_intro")}
    <div class="card"><h3 data-i18n="ep_a">{ex(t("ep_a"))}</h3><div class="inputs"><div class="row">{sel('es','ep_sys',[('3','vd_s3'),('1','vd_s1')])}{field('ev','ep_v','400',POS)}{field('epf','ep_pf','0.85',POS+' data-max="1"')}{field('ekw','ep_kw','15',POS)}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card"><h3 data-i18n="ep_b">{ex(t("ep_b"))}</h3><div class="inputs"><div class="row">{sel('es2','ep_sys',[('3','vd_s3'),('1','vd_s1')])}{field('ev2','ep_v','400',POS)}{field('epf2','ep_pf','0.85',POS+' data-max="1"')}{field('ei2','ep_i','25',POS)}</div>{btns('go2','clr2')}</div>{out('out2')}</div>
    {notes('ep_f',['ep_n1','ep_n2','ep_n3'],('ep_about','ep_ex'))}''','elecpower.js',True)

    page('/pipe-pressure-drop','pd_title','pd_desc',f'''{el("h1","pd_h1")}{el("p","pd_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('pdd','pd_d','100',POS)}{field('pdl','pd_l','100',POS)}{field('pdq','pd_q','10',POS)}{field('pde','pd_e','0.045','data-min="0" data-max="10"')}{field('pdr','pd_r','1000',POS)}{field('pdm','pd_m','1',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('pd_f',['pd_n1','pd_n2','pd_n3','pd_n4'],('pd_about','pd_ex'))}''','pipedrop.js',True)

    page('/pump-power','pp_title','pp_desc',f'''{el("h1","pp_h1")}{el("p","pp_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('ppq','pp_q','20',POS)}{field('pph','pp_h','30',POS)}{field('ppr','pp_r','1000',POS)}{field('ppe','pp_e','70',POS+' data-max="100"')}{field('ppm','pp_m','90',POS+' data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('pp_f',['pp_n1','pp_n2','pp_n3'],('pp_about','pp_ex'))}''','pump.js',True)

    page('/motor','mt_title','mt_desc',f'''{el("h1","mt_h1")}{el("p","mt_intro")}
    <div class="card"><h3 data-i18n="mt_a">{ex(t("mt_a"))}</h3><div class="inputs"><div class="row">{field('mp','mt_kw','15',POS)}{field('mn','mt_rpm','1450',POS)}</div>{btns('go1','clr1')}</div>{out('out1')}</div>
    <div class="card"><h3 data-i18n="mt_b">{ex(t("mt_b"))}</h3><div class="inputs"><div class="row">{field('mf','mt_f','50',POS+' data-max="400"')}{field('mpl','mt_poles','4','data-min="2" data-int="1" data-max="100"')}{field('mr','mt_rated','1450',POS)}</div>{btns('go2','clr2')}</div>{out('out2')}</div>
    {notes('mt_fm',['mt_n1','mt_n2','mt_n3'],('mt_about','mt_ex'))}''','motor.js',True)

    page('/pf-correction','pf_title','pf_desc',f'''{el("h1","pf_h1")}{el("p","pf_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('p','pf_p','100',POS)}{field('pf1','pf_pf1','0.8')}{field('pf2','pf_pf2','0.95')}{field('v','pf_v','400',POS)}{field('f','pf_hz','50',POS)}{sel('ph','pf_ph',[('3','ph_3'),('1','ph_1')])}</div>{btns()}</div>{out('out')}</div>
    {notes('pf_f',['pf_n1','pf_n2','pf_n3'],('str_about','pf_ex'))}''','pfcorr.js',True)

    page('/transformer-sizing','tx_title','tx_desc',f'''{el("h1","tx_h1")}{el("p","tx_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','tx_kw','400',POS)}{field('pf','tx_pf','0.85')}{field('dem','tx_dem','80','data-minx="0" data-max="100"')}{field('spare','tx_spare','20','data-minx="0" data-max="100"')}{field('vsec','tx_vsec','400',POS)}{field('vpri','tx_vpri','11',POS)}{sel('ph','tx_ph',[('3','ph_3'),('1','ph_1')])}</div>{btns()}</div>{out('out')}</div>
    {notes('tx_f',['tx_n1','tx_n2','tx_n3'],('str_about','tx_ex'))}''','xfmr.js',True)

    page('/generator','gn_title','gn_desc',f'''{el("h1","gn_h1")}{el("p","gn_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','gn_kw','80',POS)}{field('pf','gn_pf','0.8',POS+' data-max="1"')}{field('dem','gn_dem','80',POS+' data-max="100"')}{field('margin','gn_margin','25','data-min="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('gn_f',['gn_n1','gn_n2','gn_n3','gn_n4'],('gn_about','gn_ex'))}
    {el("h2","mist_h")}<ul>{"".join(el("li",f"gn_m{i}") for i in range(1,4))}</ul>''','generator.js',True)

    page('/motor-current','mf_title','mf_desc',f'''{el("h1","mf_h1")}{el("p","mf_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','mf_kw','15',POS)}{field('v','mf_v','400',POS)}{field('pf','mf_pf','0.86')}{field('eff','mf_eff','91','data-minx="0" data-max="100"')}{sel('ph','mf_ph',[('3','ph_3'),('1','ph_1')])}</div>{btns()}</div>{out('out')}</div>
    {notes('mf_f',['mf_n1','mf_n2','mf_n3'],('str_about','mf_ex'))}''','motorflc.js',True)

    page('/conduit-fill','cf_title','cf_desc',f'''{el("h1","cf_h1")}{el("p","cf_intro")}
    <div class="card"><div class="inputs"><div class="row">{sel('size','cf_size',[('20','cs_20'),('25','cs_25'),('32','cs_32'),('40','cs_40'),('50','cs_50'),('63','cs_63'),('75','cs_75')])}{field('od','cf_od','4.5',POS)}{field('n','cf_n','4',POS+' data-int="1"')}{field('lim','cf_lim','40','data-minx="0" data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('cf_f',['cf_n1','cf_n2','cf_n3'],('str_about','cf_ex'))}''','conduit.js',True)

    page('/earthing-conductor','ec_title','ec_desc',f'''{el("h1","ec_h1")}{el("p","ec_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('s','ec_s','95',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('ec_f',['ec_n1','ec_n2','ec_n3'],('str_about','ec_ex'))}''','earth.js',True)

    page('/short-circuit','sc_title','sc_desc',f'''{el("h1","sc_h1")}{el("p","sc_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kva','sc_kva','1000',POS)}{field('z','sc_z','6',POS+' data-max="100"')}{field('v','sc_v','400',POS)}{field('zc','sc_zc','0','data-min="0"')}</div>{btns()}</div>{out('out')}</div>
    {notes('sc_f',['sc_n1','sc_n2','sc_n3'],('str_about','sc_ex'))}''','shortcircuit.js',True)

    page('/lighting-lux','lx_title','lx_desc',f'''{el("h1","lx_h1")}{el("p","lx_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('l','lx_l','12',POS)}{field('w','lx_w','8',POS)}{field('lux','lx_lux','300',POS)}{field('lm','lx_lm','3000',POS)}{field('uf','lx_uf','0.6',POS)}{field('mf','lx_mf','0.8',POS)}{field('watts','lx_watts','36',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('lx_f',['lx_n1','lx_n2','lx_n3'],('str_about','lx_ex'))}''','lux.js',True)


    page('/pump-tdh','tdh_title','tdh_desc',f'''{el("h1","tdh_h1")}{el("p","tdh_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('q','tdh_q','50',POS)}{field('hs','tdh_hs','4','data-min="0"')}{field('hd','tdh_hd','20','data-min="0"')}{field('hf','tdh_hf','6','data-min="0"')}{field('eff','tdh_eff','70',POS+' data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('tdh_f',['tdh_n1','tdh_n2','tdh_n3'],('tdh_about','tdh_ex'))}''','tdh.js',True)

    page('/fan-laws','fan_title','fan_desc',f'''{el("h1","fan_h1")}{el("p","fan_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('q','fan_q','10000',POS)}{field('dp','fan_dp','500',POS)}{field('kw','fan_kw','2.2',POS)}{field('n1','fan_s1','1450',POS)}{field('n2','fan_s2','1740',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('fan_f',['fan_n1','fan_n2','fan_n3'],('fan_about','fan_ex'))}''','fan.js',True)

    page('/belt-drive','belt_title','belt_desc',f'''{el("h1","belt_h1")}{el("p","belt_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','belt_kw','7.5',POS)}{field('sf','belt_sf','1.2','data-min="1"')}{field('n1','belt_s1','1450',POS)}{field('n2','belt_s2','580',POS)}{field('c','belt_c','600',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('belt_f',['belt_n1','belt_n2','belt_n3'],('belt_about','belt_ex'))}''','belt.js',True)

    page('/chain-drive','chain_title','chain_desc',f'''{el("h1","chain_h1")}{el("p","chain_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','chain_kw','5.5',POS)}{field('n1','chain_s1','900',POS)}{field('n2','chain_s2','300',POS)}{field('pitch','chain_pitch','15.875',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('chain_f',['chain_n1','chain_n2','chain_n3'],('chain_about','chain_ex'))}''','chain.js',True)

    page('/bearing-life','brg_title','brg_desc',f'''{el("h1","brg_h1")}{el("p","brg_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('c','brg_c','30',POS)}{field('p','brg_p','5',POS)}{field('rpm','brg_rpm','1500',POS)}{field('hours','brg_hours','20000','data-min="0"')}</div>{btns()}</div>{out('out')}</div>
    {notes('brg_f',['brg_n1','brg_n2','brg_n3'],('brg_about','brg_ex'))}''','brg.js',True)

    page('/lmtd','lmtd_title','lmtd_desc',f'''{el("h1","lmtd_h1")}{el("p","lmtd_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('thi','lmtd_thi','90')}{field('tho','lmtd_tho','60')}{field('tci','lmtd_tci','20')}{field('tco','lmtd_tco','45')}{sel('flow','lmtd_flow',[('counter','lmtd_counter'),('parallel','lmtd_parallel')])}</div>{btns()}</div>{out('out')}</div>
    {notes('lmtd_f',['lmtd_n1','lmtd_n2','lmtd_n3'],('lmtd_about','lmtd_ex'))}''','lmtd.js',True)


    page('/cooling-load','cool_title','cool_desc',f'''{el("h1","cool_h1")}{el("p","cool_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('area','cool_area','100',POS)}{field('u','cool_u','1.5',POS)}{field('dT','cool_dT','10','data-min="0"')}{field('persons','cool_persons','10','data-min="0" data-int="1"')}{field('light','cool_light','1000','data-min="0"')}{field('equip','cool_equip','2000','data-min="0"')}{field('vent','cool_vent','50','data-min="0"')}</div>{btns()}</div>{out('out')}</div>
    {notes('cool_f',['cool_n1','cool_n2','cool_n3'],('cool_about','cool_ex'))}''','cool.js',True)

    page('/duct-size','duct_title','duct_desc',f'''{el("h1","duct_h1")}{el("p","duct_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('flow','duct_flow','500',POS)}{field('vel','duct_vel','5',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('duct_f',['duct_n1','duct_n2','duct_n3'],('duct_about','duct_ex'))}''','duct.js',True)

    page('/air-changes','ach_title','ach_desc',f'''{el("h1","ach_h1")}{el("p","ach_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('vol','ach_vol','300',POS)}{field('flow','ach_flow','1200',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('ach_f',['ach_n1','ach_n2','ach_n3'],('ach_about','ach_ex'))}''','ach.js',True)

    page('/chilled-water','chw_title','chw_desc',f'''{el("h1","chw_h1")}{el("p","chw_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kw','chw_kw','100',POS)}{field('dT','chw_dT','6',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('chw_f',['chw_n1','chw_n2','chw_n3'],('chw_about','chw_ex'))}''','chw.js',True)


    page('/pipe-reynolds','re_title','re_desc',f'''{el("h1","re_h1")}{el("p","re_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('flow','re_flow','10',POS)}{field('dia','re_dia','100',POS)}{field('rho','re_rho','1000',POS)}{field('mu','re_mu','0.001',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('re_f',['re_n1','re_n2','re_n3'],('re_about','re_ex'))}''','re.js',True)

    page('/valve-cv','cv_title','cv_desc',f'''{el("h1","cv_h1")}{el("p","cv_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('flow','cv_flow','20',POS)}{field('sg','cv_sg','1',POS)}{field('dp','cv_dp','1',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('cv_f',['cv_n1','cv_n2','cv_n3'],('cv_about','cv_ex'))}''','cv.js',True)

    page('/residence-time','res_title','res_desc',f'''{el("h1","res_h1")}{el("p","res_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('vol','res_vol','50',POS)}{field('flow','res_flow','100',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('res_f',['res_n1','res_n2','res_n3'],('res_about','res_ex'))}''','res.js',True)

    page('/dilution','dil_title','dil_desc',f'''{el("h1","dil_h1")}{el("p","dil_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('cin','dil_cin','500',POS)}{field('ct','dil_ct','50',POS)}{field('flow','dil_flow','100',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('dil_f',['dil_n1','dil_n2','dil_n3'],('dil_about','dil_ex'))}''','dil.js',True)


    page('/conveyor-capacity','cvc_title','cvc_desc',f'''{el("h1","cvc_h1")}{el("p","cvc_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('flow','cvc_v','1.5',POS)}{field('dia','cvc_b','800',POS)}{field('rho','cvc_rho','1.6',POS)}{field('mu','cvc_k','0.09',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('cvc_f',['cvc_n1','cvc_n2','cvc_n3'],('cvc_about','cvc_ex'))}''','cvc.js',True)

    page('/takt-time','tk_title','tk_desc',f'''{el("h1","tk_h1")}{el("p","tk_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('avail','tk_avail','450',POS+' data-max="1440"')}{field('shifts','tk_shifts','2','data-min="1" data-int="1"')}{field('demand','tk_demand','1800',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('tk_f',['tk_n1','tk_n2','tk_n3'],('tk_about','tk_ex'))}''','tk.js',True)

    page('/silo-volume','sv_title','sv_desc',f'''{el("h1","sv_h1")}{el("p","sv_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('dia','sv_d','3',POS)}{field('h','sv_h','8',POS)}{field('cone','sv_c','1.5',POS)}{field('rho','sv_rho','0.75',POS)}{field('fill','sv_fill','90',POS+' data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('sv_f',['sv_n1','sv_n2','sv_n3'],('sv_about','sv_ex'))}''','sv.js',True)


    page('/pv-yield','pvy_title','pvy_desc',f'''{el("h1","pvy_h1")}{el("p","pvy_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('kwp','pvy_kwp','5',POS)}{field('psh','pvy_psh','5',POS+' data-max="24"')}{field('pr','pvy_pr','80',POS+' data-max="100"')}</div>{btns()}</div>{out('out')}</div>
    {notes('pvy_f',['pvy_n1','pvy_n2','pvy_n3'],('pvy_about','pvy_ex'))}''','pv.js',True)

    page('/off-grid','og_title','og_desc',f'''{el("h1","og_h1")}{el("p","og_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('load','og_load','10',POS)}{field('days','og_days','2',POS)}{field('dod','og_dod','80',POS+' data-max="100"')}{field('v','og_v','48',POS)}{field('psh','og_psh','5',POS+' data-max="24"')}</div>{btns()}</div>{out('out')}</div>
    {notes('og_f',['og_n1','og_n2','og_n3'],('og_about','og_ex'))}''','og.js',True)

    page('/wind-power','wp_title','wp_desc',f'''{el("h1","wp_h1")}{el("p","wp_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('dia','wp_d','10',POS)}{field('wind','wp_v','8',POS)}{field('rho','wp_rho','1.225',POS)}{field('cp','wp_cp','0.4','data-max="0.593"')}</div>{btns()}</div>{out('out')}</div>
    {notes('wp_f',['wp_n1','wp_n2','wp_n3'],('wp_about','wp_ex'))}''','wp.js',True)

    page('/boiler-fuel','bf_title','bf_desc',f'''{el("h1","bf_h1")}{el("p","bf_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('steam','bf_m','1000',POS)}{field('fw','bf_t','20',POS)}{field('hst','bf_h','2700',POS)}{field('eff','bf_eff','85',POS+' data-max="100"')}{field('cv','bf_cv','35.5',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('bf_f',['bf_n1','bf_n2','bf_n3'],('bf_about','bf_ex'))}''','bf.js',True)


    page('/steel-weight','sw_title','sw_desc',f'''{el("h1","sw_h1")}{el("p","sw_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('area','sw_a','50',POS)}{field('len','sw_l','6',POS)}{field('rho','sw_rho','7850',POS)}{field('qty','sw_n','1','data-min="1" data-int="1"')}</div>{btns()}</div>{out('out')}</div>
    {notes('sw_f',['sw_n1','sw_n2','sw_n3'],('sw_about','sw_ex'))}''','sw.js',True)

    page('/thermal-expansion','te_title','te_desc',f'''{el("h1","te_h1")}{el("p","te_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('len','te_l','20',POS)}{field('dt','te_dt','40',POS)}{field('alpha','te_a','12',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('te_f',['te_n1','te_n2','te_n3'],('te_about','te_ex'))}''','te.js',True)

    page('/stress-fos','st_title','st_desc',f'''{el("h1","st_h1")}{el("p","st_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('force','st_f','100',POS)}{field('area','st_a','500',POS)}{field('yield','st_y','250',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('st_fx',['st_n1','st_n2','st_n3'],('st_about','st_ex'))}''','st.js',True)

    page('/beam-deflection','bd_title','bd_desc',f'''{el("h1","bd_h1")}{el("p","bd_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('load','bd_w','10',POS)}{field('span','bd_l','6',POS)}{field('e','bd_e','200',POS)}{field('inertia','bd_i','8000',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('bd_f',['bd_n1','bd_n2','bd_n3'],('bd_about','bd_ex'))}''','bd.js',True)


    page('/bod-load','bl_title','bl_desc',f'''{el("h1","bl_h1")}{el("p","bl_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('flow','bl_q','1000',POS)}{field('bodin','bl_in','300',POS)}{field('bodout','bl_out','30','data-min="0"')}</div>{btns()}</div>{out('out')}</div>
    {notes('bl_f',['bl_n1','bl_n2','bl_n3'],('bl_about','bl_ex'))}''','bl.js',True)

    page('/runoff','ro_title','ro_desc',f'''{el("h1","ro_h1")}{el("p","ro_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('area','ro_a','2',POS)}{field('rain','ro_p','30',POS)}{field('coef','ro_c','0.6',POS+' data-max="1"')}{field('dur','ro_t','1',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('ro_f',['ro_n1','ro_n2','ro_n3'],('ro_about','ro_ex'))}''','ro.js',True)

    page('/ppm-mg','pm_title','pm_desc',f'''{el("h1","pm_h1")}{el("p","pm_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('ppm','pm_p','100',POS+' data-max="1000000"')}{field('mw','pm_m','64',POS)}{field('temp','pm_t','0')}</div>{btns()}</div>{out('out')}</div>
    {notes('pm_f',['pm_n1','pm_n2','pm_n3'],('pm_about','pm_ex'))}''','pm.js',True)

    page('/far','fa_title','fa_desc',f'''{el("h1","fa_h1")}{el("p","fa_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('plot','fa_p','1000',POS)}{field('foot','fa_fp','400',POS)}{field('floor','fa_g','1600',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('fa_f',['fa_n1','fa_n2','fa_n3'],('fa_about','fa_ex'))}''','fa.js',True)

    page('/ramp-slope','rs_title','rs_desc',f'''{el("h1","rs_h1")}{el("p","rs_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('rise','rs_r','500',POS)}{field('run','rs_l','6000',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('rs_f',['rs_n1','rs_n2','rs_n3'],('rs_about','rs_ex'))}''','rs.js',True)

    page('/rt60','rt_title','rt_desc',f'''{el("h1","rt_h1")}{el("p","rt_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('vol','rt_v','200',POS)}{field('surf','rt_s','250',POS)}{field('alpha','rt_a','0.1',POS+' data-max="1"')}</div>{btns()}</div>{out('out')}</div>
    {notes('rt_f',['rt_n1','rt_n2','rt_n3'],('rt_about','rt_ex'))}''','rt.js',True)

    page('/paint','pt_title','pt_desc',f'''{el("h1","pt_h1")}{el("p","pt_intro")}
    <div class="card"><div class="inputs"><div class="row">{field('area','pt_a','120',POS)}{field('cov','pt_c','10',POS)}{field('coats','pt_n','2','data-min="1" data-int="1"')}{field('can','pt_s','20',POS)}</div>{btns()}</div>{out('out')}</div>
    {notes('pt_f',['pt_n1','pt_n2','pt_n3'],('pt_about','pt_ex'))}''','pt.js',True)

    page('/units','u_title','u_desc',f'''{el("h1","u_h1")}{el("p","u_intro")}
    <div class="card"><div class="inputs"><label for="cat" data-i18n="u_cat">{ex(t("u_cat"))}</label><select id="cat"><option value="length" data-i18n="u_length">{ex(t("u_length"))}</option><option value="area" data-i18n="u_area">{ex(t("u_area"))}</option><option value="volume" data-i18n="u_volume">{ex(t("u_volume"))}</option><option value="mass" data-i18n="u_mass">{ex(t("u_mass"))}</option><option value="angle" data-i18n="u_angle">{ex(t("u_angle"))}</option></select>
    <div class="row">{field('val','u_val','1')}<div><label for="from" data-i18n="u_from">{ex(t("u_from"))}</label><select id="from"></select></div><div><label for="to" data-i18n="u_to">{ex(t("u_to"))}</label><select id="to"></select></div></div>
    <p><button class="btn sec" id="swap" type="button" data-i18n="u_swap">{ex(t("u_swap"))}</button></p></div>{out('out')}</div>
    {notes('u_f',['u_n1','u_n2'],('u_about','u_ex'))}''','units.js',True)

    page('/learn','learn_title','learn_desc',el('h1','learn_h1')+el('p','learn_intro')+'<div class=grid>'+art_cards()+'</div>'+f'<p><a class="btn sec" href="{LP("/books")}" data-i18n="nav_books">{ex(t("nav_books"))}</a></p>')
    page('/books','books_title','books_desc',el('h1','books_h1')+el('p','books_intro')+''.join(f'<div class="card"><h3 data-i18n="{k}_t">{ex(t(k+"_t"))}</h3><p data-i18n="{k}_d">{ex(t(k+"_d"))}</p><p><a class="btn" href="{u}" rel="noopener" data-i18n="books_open">{ex(t("books_open"))}</a></p></div>' for k,u in BOOKS)+'<div class="card soon"><h3 data-i18n="books_own_t">'+ex(t('books_own_t'))+'</h3><p data-i18n="books_own_d">'+ex(t('books_own_d'))+'</p></div>'+el('p','books_note'))
    for _s,_a in ARTICLES.items():
        _rel=related_articles(_s)
        _rel_html=(el('h2','rel_art_h')+'<div class="grid">'+''.join(art_card(_r) for _r in _rel)+'</div>') if _rel else ''
        page('/articles/'+_s,'art_'+_s+'_title','art_'+_s+'_desc','<article class="art"><h1>'+ex(_a[L]['h1'])+'</h1>'+_a[L]['body']+f'<p><a class="btn" href="{LP(_a["tool"])}" data-i18n="{NAVK[_a["tool"]]}">{ex(t(NAVK[_a["tool"]]))}</a></p></article>'+_rel_html)
    page('/about','ab_title','ab_desc',el('h1','ab_h1')+''.join(el('p',f'ab_p{i}') for i in range(1,6))
        +el('h2','ab_h_what')+el('p','ab_p6')
        +el('h2','ab_h_who')+el('p','ab_p7')
        +el('h2','ab_h_how')+el('p','ab_p8')
        +el('h2','ab_h_limits')+el('p','ab_p9')
        +el('h2','ab_h_owner')+el('p','ab_p10')
        +el('h2','ab_h_report')+el('p','ab_p11')
        +'<p><a href="https://github.com/muhammadalmandoo/engigrid">github.com/muhammadalmandoo/engigrid</a></p>')
    page('/methodology','m_title','m_desc',el('h1','m_h1')+el('p','m_intro')+''.join(el('h2','m_h_'+x)+el('p','m_'+x) for x in ['asph','conc','mix','blk','st','str','surv','ang','unit','lev','reb','slope','ew','coords','geoarea','pipe','vd','ep','pd','pp','mt','inp','test','limit']))
    page('/changelog','cl_title','cl_desc',el('h1','cl_h1')+el('p','cl_intro')+el('h2','cl_h_1210c')+el('p','cl_1210c')+el('h2','cl_h_1210b')+el('p','cl_1210b')+el('h2','cl_h_1210')+el('p','cl_1210')+el('h2','cl_h_1209c')+el('p','cl_1209c')+el('h2','cl_h_1209b')+el('p','cl_1209b')+el('h2','cl_h_1209')+el('p','cl_1209')+el('h2','cl_h_1208')+el('p','cl_1208')+el('h2','cl_h_1207')+el('p','cl_1207')+el('p','cl_1207b')+el('p','cl_1207c')+el('h2','cl_h_old')+el('p','cl_old'))
    page('/contact','ct_title','ct_desc',el('h1','ct_h1')+el('p','ct_p1')+f'<p><a class="btn" href="https://github.com/muhammadalmandoo/engigrid/issues" data-i18n="ct_link">{ex(t("ct_link"))}</a></p>'+el('p','ct_p2')+f'<p><span data-i18n="ct_mail">{ex(t("ct_mail"))}</span> <a href="mailto:engigrid@gmail.com">engigrid@gmail.com</a></p>')
    page('/privacy','pv_title','pv_desc',el('h1','pv_h1')+''.join(el('p',f'pv_p{i}') for i in range(1,5)))
    page('/terms','tm_title','tm_desc',el('h1','tm_h1')+''.join(el('p',f'tm_p{i}') for i in range(1,5)))

L='en'
# ---- 404 page: Cloudflare Pages serves 404.html (with a 404 status) for any unknown path ----
page('/404','nf_title','nf_desc',el('h1','nf_h1')+el('p','nf_p1')+el('p','nf_p2')+f'<p><a class="btn" href="/" data-i18n="nf_home">{ex(t("nf_home"))}</a> <a class="btn sec" href="/ar/" hreflang="ar" lang="ar">{ex(t("langBtn"))}</a></p>',extra_head='<meta name="robots" content="noindex">')

# ---- sitemap, robots, favicon ----
paths=['/','/asphalt','/concrete','/survey','/leveling','/rebar','/concrete-mix','/block','/tile','/plaster','/stairs','/stirrups','/slope','/civil','/surveying','/mechanical','/electrical','/voltage-drop','/electrical-power','/pipe-pressure-drop','/pump-power','/motor','/earthwork','/coordinates','/geo-area','/pipe-slope','/pf-correction','/transformer-sizing','/generator','/motor-current','/conduit-fill','/earthing-conductor','/short-circuit','/lighting-lux','/pump-tdh','/fan-laws','/belt-drive','/chain-drive','/bearing-life','/lmtd','/hvac','/cooling-load','/duct-size','/air-changes','/chilled-water','/chem','/pipe-reynolds','/valve-cv','/residence-time','/dilution','/industrial','/conveyor-capacity','/takt-time','/silo-volume','/energy','/pv-yield','/off-grid','/wind-power','/boiler-fuel','/materials','/steel-weight','/thermal-expansion','/stress-fos','/beam-deflection','/environment','/bod-load','/runoff','/ppm-mg','/architecture','/far','/ramp-slope','/rt60','/paint','/units','/methodology','/changelog','/about','/contact','/privacy','/terms','/learn','/books']+['/articles/'+s for s in ARTICLES]
def arp(p): return '/ar/' if p=='/' else '/ar'+p
# last change date of each page (git commit date of its file; update when a page's content really changes)
DEFLM='2026-12-09'
LASTMOD={'/articles/architectural-engineering-calculations': '2026-12-22','/ar/articles/architectural-engineering-calculations': '2026-12-22','/articles/azimuth-and-back-azimuth': '2026-12-22','/ar/articles/azimuth-and-back-azimuth': '2026-12-22','/articles/chemical-engineering-calculations': '2026-12-22','/ar/articles/chemical-engineering-calculations': '2026-12-22','/articles/concrete-footings-volume': '2026-12-22','/ar/articles/concrete-footings-volume': '2026-12-22','/articles/concrete-slab-volume': '2026-12-22','/ar/articles/concrete-slab-volume': '2026-12-22','/articles/drain-pipe-slope-manning': '2026-12-22','/ar/articles/drain-pipe-slope-manning': '2026-12-22','/articles/electrical-engineering-calculations': '2026-12-22','/ar/articles/electrical-engineering-calculations': '2026-12-22','/articles/energy-engineering-calculations': '2026-12-22','/ar/articles/energy-engineering-calculations': '2026-12-22','/articles/environmental-engineering-calculations': '2026-12-22','/ar/articles/environmental-engineering-calculations': '2026-12-22','/articles/hi-leveling': '2026-12-22','/ar/articles/hi-leveling': '2026-12-22','/articles/hi-vs-rise-fall': '2026-12-22','/ar/articles/hi-vs-rise-fall': '2026-12-22','/articles/hvac-engineering-calculations': '2026-12-22','/ar/articles/hvac-engineering-calculations': '2026-12-22','/articles/industrial-engineering-calculations': '2026-12-22','/ar/articles/industrial-engineering-calculations': '2026-12-22','/articles/kw-to-amps': '2026-12-22','/ar/articles/kw-to-amps': '2026-12-22','/articles/land-area-from-coordinates': '2026-12-22','/ar/articles/land-area-from-coordinates': '2026-12-22','/articles/latlon-to-utm': '2026-12-22','/ar/articles/latlon-to-utm': '2026-12-22','/articles/materials-engineering-calculations': '2026-12-22','/ar/articles/materials-engineering-calculations': '2026-12-22','/articles/mechanical-engineering-calculations': '2026-12-22','/ar/articles/mechanical-engineering-calculations': '2026-12-22','/articles/motor-torque-kw-rpm': '2026-12-22','/ar/articles/motor-torque-kw-rpm': '2026-12-22','/articles/pipe-pressure-drop': '2026-12-22','/ar/articles/pipe-pressure-drop': '2026-12-22','/articles/slope-percent-gradient': '2026-12-22','/ar/articles/slope-percent-gradient': '2026-12-22','/articles/thermal-expansion-length-change': '2026-12-22','/ar/articles/thermal-expansion-length-change': '2026-12-22','/articles/takt-time-seconds-per-unit': '2026-12-22','/ar/articles/takt-time-seconds-per-unit': '2026-12-22','/articles/silo-volume-capacity-tonnes': '2026-12-22','/ar/articles/silo-volume-capacity-tonnes': '2026-12-22','/articles/conveyor-belt-capacity-tonnes-per-hour': '2026-12-22','/ar/articles/conveyor-belt-capacity-tonnes-per-hour': '2026-12-22','/conveyor-capacity': '2026-12-21','/ar/conveyor-capacity': '2026-12-21','/articles/bod-load-kg-per-day-removal': '2026-12-22','/ar/articles/bod-load-kg-per-day-removal': '2026-12-22','/articles/ppm-to-mgm3-gas-concentration': '2026-12-22','/ar/articles/ppm-to-mgm3-gas-concentration': '2026-12-22','/articles/far-floor-area-ratio-coverage': '2026-12-22','/ar/articles/far-floor-area-ratio-coverage': '2026-12-22','/articles/rt60-reverberation-time-sabine': '2026-12-22','/ar/articles/rt60-reverberation-time-sabine': '2026-12-22','/articles/ramp-slope-percent-ratio': '2026-12-22','/ar/articles/ramp-slope-percent-ratio': '2026-12-22','/articles/plot-area-from-latitude-longitude': '2026-12-22','/ar/articles/plot-area-from-latitude-longitude': '2026-12-22','/articles/axial-stress-factor-of-safety': '2026-12-22','/ar/articles/axial-stress-factor-of-safety': '2026-12-22','/pipe-reynolds': '2026-12-19','/articles/reynolds-number-pipe-flow': '2026-12-22','/ar/pipe-reynolds': '2026-12-19','/ar/articles/reynolds-number-pipe-flow': '2026-12-22','/residence-time': '2026-12-19','/learn': '2026-12-22','/dilution': '2026-12-19','/articles/residence-time-tank-volume-flow': '2026-12-22','/articles/dilution-ratio-clean-water': '2026-12-22','/ar/residence-time': '2026-12-19','/ar/learn': '2026-12-22','/ar/dilution': '2026-12-19','/ar/articles/residence-time-tank-volume-flow': '2026-12-22','/ar/articles/dilution-ratio-clean-water': '2026-12-22','/valve-cv': '2026-12-18','/runoff': '2026-12-18','/lmtd': '2026-12-18','/articles/valve-flow-coefficient-cv-kv': '2026-12-22','/articles/runoff-volume-peak-flow': '2026-12-22','/articles/lmtd-heat-exchanger': '2026-12-22','/ar/valve-cv': '2026-12-18','/ar/runoff': '2026-12-18','/ar/lmtd': '2026-12-18','/ar/articles/valve-flow-coefficient-cv-kv': '2026-12-22','/ar/articles/runoff-volume-peak-flow': '2026-12-22','/ar/articles/lmtd-heat-exchanger': '2026-12-22','/wind-power': '2026-12-17','/chain-drive': '2026-12-20','/boiler-fuel': '2026-12-17','/belt-drive': '2026-12-20','/articles/wind-turbine-power-calculation': '2026-12-22','/articles/chain-drive-sprockets-chain-length': '2026-12-22','/articles/boiler-fuel-consumption': '2026-12-22','/articles/belt-drive-pulleys-belt-length': '2026-12-22','/ar/wind-power': '2026-12-17','/ar/chain-drive': '2026-12-20','/ar/boiler-fuel': '2026-12-17','/ar/belt-drive': '2026-12-20','/ar/articles/wind-turbine-power-calculation': '2026-12-22','/ar/articles/chain-drive-sprockets-chain-length': '2026-12-22','/ar/articles/boiler-fuel-consumption': '2026-12-22','/ar/articles/belt-drive-pulleys-belt-length': '2026-12-22','/paint': '2026-12-16','/off-grid': '2026-12-16','/bearing-life': '2026-12-16','/articles/paint-quantity-litres-cans': '2026-12-22','/articles/off-grid-solar-system-sizing': '2026-12-22','/articles/bearing-rating-life-l10': '2026-12-22','/articles/air-changes-per-hour-ach': '2026-12-22','/ar/paint': '2026-12-16','/ar/off-grid': '2026-12-16','/ar/bearing-life': '2026-12-16','/ar/articles/paint-quantity-litres-cans': '2026-12-22','/ar/articles/off-grid-solar-system-sizing': '2026-12-22','/ar/articles/bearing-rating-life-l10': '2026-12-22','/ar/articles/air-changes-per-hour-ach': '2026-12-22','/ar/air-changes': '2026-12-16','/air-changes': '2026-12-16','/fan-laws': '2026-12-20','/earthing-conductor': '2026-12-15','/conduit-fill': '2026-12-15','/articles/fan-laws-speed-power': '2026-12-22','/articles/earthing-conductor-size': '2026-12-22','/articles/conduit-fill-how-many-wires': '2026-12-22','/ar/fan-laws': '2026-12-20','/ar/earthing-conductor': '2026-12-15','/ar/conduit-fill': '2026-12-15','/ar/articles/fan-laws-speed-power': '2026-12-22','/ar/articles/earthing-conductor-size': '2026-12-22','/ar/articles/conduit-fill-how-many-wires': '2026-12-22','/plaster': '2026-12-14','/pf-correction': '2026-12-20','/motor-current': '2026-12-14','/lighting-lux': '2026-12-14','/articles/pv-yield-peak-sun-hours': '2026-12-22','/articles/power-factor-correction-kvar': '2026-12-22','/articles/plaster-quantity-cement-sand': '2026-12-22','/articles/motor-full-load-current-amps': '2026-12-22','/articles/lighting-lux-lumen-method': '2026-12-22','/articles/generator-sizing-kva': '2026-12-22','/articles/chilled-water-flow': '2026-12-22','/ar/plaster': '2026-12-14','/ar/pf-correction': '2026-12-20','/ar/motor-current': '2026-12-14','/ar/lighting-lux': '2026-12-14','/ar/articles/pv-yield-peak-sun-hours': '2026-12-22','/ar/articles/power-factor-correction-kvar': '2026-12-22','/ar/articles/plaster-quantity-cement-sand': '2026-12-22','/ar/articles/motor-full-load-current-amps': '2026-12-22','/ar/articles/lighting-lux-lumen-method': '2026-12-22','/ar/articles/generator-sizing-kva': '2026-12-22','/ar/articles/chilled-water-flow': '2026-12-22','/tile': '2026-12-13','/pv-yield': '2026-12-13','/chilled-water': '2026-12-13','/articles/tile-quantity-tiles-boxes': '2026-12-22','/ar/tile': '2026-12-13','/ar/pv-yield': '2026-12-13','/ar/chilled-water': '2026-12-13','/ar/articles/tile-quantity-tiles-boxes': '2026-12-22','/short-circuit': '2026-12-12','/pump-tdh': '2026-12-12','/beam-deflection': '2026-12-12','/articles/short-circuit-current': '2026-12-22','/articles/pump-total-dynamic-head': '2026-12-22','/articles/beam-deflection-simply-supported': '2026-12-22','/ar/short-circuit': '2026-12-12','/ar/pump-tdh': '2026-12-12','/ar/beam-deflection': '2026-12-12','/ar/articles/short-circuit-current': '2026-12-22','/ar/articles/pump-total-dynamic-head': '2026-12-22','/ar/articles/beam-deflection-simply-supported': '2026-12-22','/generator': '2026-12-11','/ar/generator': '2026-12-11','/thermal-expansion': '2026-12-10','/takt-time': '2026-12-22','/stress-fos': '2026-12-19','/steel-weight': '2026-12-10','/stairs': '2026-12-10','/silo-volume': '2026-12-21','/rt60': '2026-12-20','/ramp-slope': '2026-12-20','/privacy': '2026-12-10','/ppm-mg': '2026-12-21','/materials': '2026-12-10','/industrial': '2026-12-10','/far': '2026-12-20','/environment': '2026-12-10','/energy': '2026-12-10','/concrete': '2026-12-10','/changelog': '2026-12-10','/bod-load': '2026-12-21','/articles/transformer-sizing-kva': '2026-12-22','/articles/steel-weight-members': '2026-12-22','/articles/duct-size-velocity': '2026-12-22','/articles/cooling-load-room': '2026-12-22','/articles/concrete-mix-materials': '2026-12-22','/architecture': '2026-12-10','/ar/thermal-expansion': '2026-12-10','/ar/takt-time': '2026-12-22','/ar/stress-fos': '2026-12-19','/ar/steel-weight': '2026-12-10','/ar/stairs': '2026-12-10','/ar/silo-volume': '2026-12-21','/ar/rt60': '2026-12-20','/ar/ramp-slope': '2026-12-20','/ar/privacy': '2026-12-10','/ar/ppm-mg': '2026-12-21','/ar/materials': '2026-12-10','/ar/industrial': '2026-12-10','/ar/far': '2026-12-20','/ar/environment': '2026-12-10','/ar/energy': '2026-12-10','/ar/concrete': '2026-12-10','/ar/changelog': '2026-12-10','/ar/bod-load': '2026-12-21','/ar/articles/transformer-sizing-kva': '2026-12-22','/ar/articles/steel-weight-members': '2026-12-22','/ar/articles/duct-size-velocity': '2026-12-22','/ar/articles/cooling-load-room': '2026-12-22','/ar/articles/concrete-mix-materials': '2026-12-22','/ar/architecture': '2026-12-10','/ar/about': '2026-12-10','/about': '2026-12-10','/transformer-sizing': '2026-12-09','/survey': '2026-12-09','/stirrups': '2026-12-09','/rebar': '2026-12-09','/pipe-slope': '2026-12-09','/methodology': '2026-12-09','/mechanical': '2026-12-09','/leveling': '2026-12-09','/hvac': '2026-12-09','/geo-area': '2026-12-20','/electrical': '2026-12-09','/duct-size': '2026-12-09','/cooling-load': '2026-12-09','/civil': '2026-12-09','/chem': '2026-12-09','/block': '2026-12-09','/articles/stair-steps': '2026-12-22','/articles/column-stirrups': '2026-12-22','/articles/block-wall-quantity': '2026-12-22','/ar/transformer-sizing': '2026-12-09','/ar/survey': '2026-12-09','/ar/stirrups': '2026-12-09','/ar/rebar': '2026-12-09','/ar/pipe-slope': '2026-12-09','/ar/methodology': '2026-12-09','/ar/mechanical': '2026-12-09','/ar/leveling': '2026-12-09','/ar/hvac': '2026-12-09','/ar/geo-area': '2026-12-20','/ar/electrical': '2026-12-09','/ar/duct-size': '2026-12-09','/ar/cooling-load': '2026-12-09','/ar/civil': '2026-12-09','/ar/chem': '2026-12-09','/ar/block': '2026-12-09','/ar/articles/stair-steps': '2026-12-22','/ar/articles/column-stirrups': '2026-12-22','/ar/articles/block-wall-quantity': '2026-12-22','/ar/': '2026-12-09','/': '2026-12-09','/voltage-drop': '2026-12-08','/units': '2026-12-08','/terms': '2026-12-08','/surveying': '2026-12-08','/slope': '2026-12-08','/pump-power': '2026-12-08','/pipe-pressure-drop': '2026-12-08','/motor': '2026-12-08','/electrical-power': '2026-12-08','/earthwork': '2026-12-08','/coordinates': '2026-12-08','/contact': '2026-12-08','/books': '2026-12-08','/asphalt': '2026-12-08','/articles/voltage-drop-cable-size': '2026-12-22','/articles/rebar-weight': '2026-12-22','/articles/pump-power-motor-size': '2026-12-22','/articles/cut-and-fill': '2026-12-22','/articles/asphalt-quantity': '2026-12-22','/ar/voltage-drop': '2026-12-08','/ar/units': '2026-12-08','/ar/terms': '2026-12-08','/ar/surveying': '2026-12-08','/ar/slope': '2026-12-08','/ar/pump-power': '2026-12-08','/ar/pipe-pressure-drop': '2026-12-08','/ar/motor': '2026-12-08','/ar/electrical-power': '2026-12-08','/ar/earthwork': '2026-12-08','/ar/coordinates': '2026-12-08','/ar/contact': '2026-12-08','/ar/books': '2026-12-08','/ar/asphalt': '2026-12-08','/ar/articles/voltage-drop-cable-size': '2026-12-22','/ar/articles/rebar-weight': '2026-12-22','/ar/articles/pump-power-motor-size': '2026-12-22','/ar/articles/cut-and-fill': '2026-12-22','/ar/articles/asphalt-quantity': '2026-12-22'}
# ItemList JSON-LD added 2026-12-23 to learn + category landing pages (EN+AR).
for _p in ['/learn']+[land for _g,land,_hs in NAVG if land]:
    LASTMOD[_p]='2026-12-23'; LASTMOD[arp(_p)]='2026-12-23'
# Page-type JSON-LD added 2026-12-23 to the info pages (EN+AR).
for _p in ['/about','/contact','/books','/methodology','/changelog','/privacy','/terms']:
    LASTMOD[_p]='2026-12-23'; LASTMOD[arp(_p)]='2026-12-23'
# Meta descriptions trimmed to <=160 chars 2026-12-24 on these 62 pages (EN/AR as listed).
for _p in ['/', '/ar/', '/ar/articles/bearing-rating-life-l10', '/ar/articles/belt-drive-pulleys-belt-length', '/ar/articles/boiler-fuel-consumption', '/ar/articles/chain-drive-sprockets-chain-length', '/ar/articles/chilled-water-flow', '/ar/articles/conduit-fill-how-many-wires', '/ar/articles/dilution-ratio-clean-water', '/ar/articles/energy-engineering-calculations', '/ar/articles/lmtd-heat-exchanger', '/ar/articles/pv-yield-peak-sun-hours', '/ar/articles/residence-time-tank-volume-flow', '/ar/articles/runoff-volume-peak-flow', '/ar/articles/thermal-expansion-length-change', '/ar/articles/wind-turbine-power-calculation', '/ar/pipe-pressure-drop', '/ar/pipe-slope', '/articles/air-changes-per-hour-ach', '/articles/architectural-engineering-calculations', '/articles/beam-deflection-simply-supported', '/articles/bearing-rating-life-l10', '/articles/belt-drive-pulleys-belt-length', '/articles/boiler-fuel-consumption', '/articles/chain-drive-sprockets-chain-length', '/articles/chilled-water-flow', '/articles/conduit-fill-how-many-wires', '/articles/conveyor-belt-capacity-tonnes-per-hour', '/articles/dilution-ratio-clean-water', '/articles/earthing-conductor-size', '/articles/energy-engineering-calculations', '/articles/environmental-engineering-calculations', '/articles/fan-laws-speed-power', '/articles/generator-sizing-kva', '/articles/hvac-engineering-calculations', '/articles/industrial-engineering-calculations', '/articles/lighting-lux-lumen-method', '/articles/lmtd-heat-exchanger', '/articles/materials-engineering-calculations', '/articles/motor-full-load-current-amps', '/articles/plaster-quantity-cement-sand', '/articles/plot-area-from-latitude-longitude', '/articles/power-factor-correction-kvar', '/articles/pv-yield-peak-sun-hours', '/articles/residence-time-tank-volume-flow', '/articles/reynolds-number-pipe-flow', '/articles/runoff-volume-peak-flow', '/articles/silo-volume-capacity-tonnes', '/articles/takt-time-seconds-per-unit', '/articles/thermal-expansion-length-change', '/articles/tile-quantity-tiles-boxes', '/articles/valve-flow-coefficient-cv-kv', '/articles/wind-turbine-power-calculation', '/coordinates', '/geo-area', '/learn', '/mechanical', '/pipe-pressure-drop', '/pipe-slope', '/pump-power', '/survey', '/voltage-drop']:
    LASTMOD[_p]='2026-12-24'
# Physical input bounds on the four energy calculators 2026-12-26 (PSH<=24, PR/DoD/eff<=100, Cp<=0.593, boiler feedwater enthalpy check).
for _p in ['/pv-yield','/off-grid','/wind-power','/boiler-fuel']:
    LASTMOD[_p]='2026-12-26'; LASTMOD[arp(_p)]='2026-12-26'
# Physical input bounds on electrical calculators 2026-12-26 (transformer demand<=100 + phase 1/3, motor FLC phase 1/3, conduit whole cables, short-circuit z<=100).
for _p in ['/transformer-sizing','/motor-current','/conduit-fill','/short-circuit']:
    LASTMOD[_p]='2026-12-26'; LASTMOD[arp(_p)]='2026-12-26'
# Whole-count / day bounds 2026-12-26 (cooling persons whole, paint coats whole, steel pieces whole, takt whole shifts and <=1440 available minutes/day).
for _p in ['/cooling-load','/paint','/steel-weight','/takt-time']:
    LASTMOD[_p]='2026-12-26'; LASTMOD[arp(_p)]='2026-12-26'
# Mechanical drive bounds 2026-12-27 (belt service factor >=1, chain driven sprocket >=3 teeth).
for _p in ['/belt-drive','/chain-drive']:
    LASTMOD[_p]='2026-12-27'; LASTMOD[arp(_p)]='2026-12-27'
# Remaining 28 meta descriptions (161-170 chars) trimmed to <=160 on 2026-12-25.
for _p in ['/ar/articles/environmental-engineering-calculations', '/ar/articles/generator-sizing-kva', '/ar/articles/materials-engineering-calculations', '/ar/articles/off-grid-solar-system-sizing', '/ar/articles/plot-area-from-latitude-longitude', '/ar/articles/reynolds-number-pipe-flow', '/ar/articles/silo-volume-capacity-tonnes', '/ar/articles/valve-flow-coefficient-cv-kv', '/ar/coordinates', '/articles/axial-stress-factor-of-safety', '/articles/bod-load-kg-per-day-removal', '/articles/far-floor-area-ratio-coverage', '/articles/ppm-to-mgm3-gas-concentration', '/articles/pump-total-dynamic-head', '/articles/rt60-reverberation-time-sabine', '/articles/short-circuit-current', '/block', '/civil', '/concrete-mix', '/earthwork', '/electrical-power', '/leveling', '/plaster', '/rebar', '/slope', '/stairs', '/surveying', '/tile']:
    LASTMOD[_p]='2026-12-25'
# Civil geometry bounds 2026-12-27 (stairs riser target < total rise, stirrup spacing <= column height).
for _p in ['/stairs','/stirrups']:
    LASTMOD[_p]='2026-12-27'; LASTMOD[arp(_p)]='2026-12-27'
# Fit bounds 2026-12-27 (pipe roughness < diameter, cable OD < conduit inner diameter, allowed voltage drop <=100%).
for _p in ['/pipe-pressure-drop','/conduit-fill','/voltage-drop']:
    LASTMOD[_p]='2026-12-27'; LASTMOD[arp(_p)]='2026-12-27'
# Impossible-output bounds 2026-12-27 (UTM singularity/longitude, thermal contraction, stirrup bar vs core).
for _p in ['/coordinates','/thermal-expansion','/stirrups']:
    LASTMOD[_p]='2026-12-27'; LASTMOD[arp(_p)]='2026-12-27'
# Unit/joint bounds 2026-12-28 (block course vs wall height, mortar/grout joint vs unit, ppm <= 1,000,000).
for _p in ['/block','/tile','/ppm-mg']:
    LASTMOD[_p]='2026-12-28'; LASTMOD[arp(_p)]='2026-12-28'
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for p in paths:
    for u in (p, arp(p)):
        sm+=f'<url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u,DEFLM)}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}{p}"/><xhtml:link rel="alternate" hreflang="ar" href="{SITE}{arp(p)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p}"/></url>\n'
sm+='</urlset>\n'
open('sitemap.xml','w').write(sm)
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
# Cloudflare Pages redirects: the English site lives at / and /<path>, so /en and /en/* go there permanently
open('_redirects','w').write('/ar /ar/index.html 200\n/en/ / 301\n/en / 301\n/en/* /:splat 301\n')
open('favicon.svg','w').write(open(os.path.join(SRC,'engigrid_logo_variant_1_icon.svg')).read())
print('built', len(T['en']),'keys')
