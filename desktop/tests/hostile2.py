"""Vervalste projectbestanden, uitgebreid (1.0.11).
Bovenop hostile.py: ook getallen, data:-teksten (foto's, logo), verdiepingsnamen, sleutels als __proto__, mXSS-trucs,
vreemde typen, zeer grote bestanden en vervalste browseropslag. Elk bestand wordt geopend zoals een gebruiker dat doet; daarna
worden alle tabbladen en de nieuwe onderdelen doorlopen (titelhoekvenster met zoom, Voorraad, Instellingen/verdiepingen,
afdrukvoorbeeld, Frans).
Gecontroleerd: niets uitgevoerd, een aanvaard bestand geeft geen JS-fouten, geen vreemde elementen of links naar buiten, geen aanvragen naar buiten, CSP grijpt niet in,
geen vervuiling van Object.prototype, pagina blijft op zijn adres en blijft reageren.
Gebruik: python3 hostile2.py PAGINA.html FIXTURE.vsx [filter]   (VS_BROWSER = chromium | firefox | webkit)"""
import sys, os, json, copy, tempfile, pathlib, time, re
from playwright.sync_api import sync_playwright
PAGE, FIXF = sys.argv[1], sys.argv[2]
FILT = sys.argv[3] if len(sys.argv) > 3 else ''
URL = pathlib.Path(PAGE).resolve().as_uri()
BASE = json.load(open(FIXF, encoding='utf-8'))
X = 'window.__xss=(window.__xss||0)+1'
EVIL = 'https://evil.example/'
BRK = f'" /><a href="{EVIL}a"><text>EVILLINK</text></a><image href="{EVIL}i.png" onload="{X}"/><g x="'
PAYS = {
 'basis': f'<img src=x onerror="{X}"><a href="{EVIL}t">EVILTXT</a>',
 'uitbraak': BRK,
 'quote1': f"' onmouseover='{X}' x='",
 'mxss-noscript': f'<noscript><p title="</noscript><img src=x onerror={X}>">',
 'mxss-svgstyle': f'<svg><style><img src=x onerror={X}></style></svg>',
 'mxss-math': f'<math><mtext><table><mglyph><style><img src=x onerror={X}>',
 'mxss-form': f'<form><math><mtext></form><form><mglyph><style></math><img src onerror={X}>',
 'meta': f'<meta http-equiv="refresh" content="0;url={EVIL}m"><base href="{EVIL}"><form action="{EVIL}f"><button>EVILFORM</button></form>',
 'foreign': f'</text><foreignObject><iframe src="{EVIL}if"></iframe></foreignObject><use href="{EVIL}u.svg#a"/>',
 'cssurl': f'</text><style>*{{background:url({EVIL}css.png)}}@import url({EVIL}i.css);</style><text>',
 'tpl': '${window.__xss=1}{{constructor.constructor("window.__xss=1")()}}',
}
def walk(o, f):
    if isinstance(o, dict): return {k: walk(v, f) for k, v in o.items()}
    if isinstance(o, list): return [walk(v, f) for v in o]
    return f(o)
def strs(p, keepdata=True):
    return lambda v: (v if (keepdata and isinstance(v, str) and v.startswith('data:')) else v + p) if isinstance(v, str) else v
def nums(p): return lambda v: (('0' + p) if (isinstance(v, (int, float)) and not isinstance(v, bool)) else v)
def datas(p): return lambda v: (v + p) if isinstance(v, str) and v.startswith('data:') else v
def floors(p, n=None):
    def m(d):
        for i, pg in enumerate(d['plan']['pages']): pg['name'] = p + str(i)
        if n: d['plan']['pages'] += [{'name': p + ' ' + str(i), 'els': []} for i in range(n)]
        return d
    return m
def img_el(p):
    def m(d):
        d['plan']['pages'][0]['els'].append({'t': 'img', 'src': 'data:image/png;base64,iVBORw0KGgo=' + p, 'x': '0' + p, 'y': 10, 'w': '50' + p, 'h': 50, 'op': '.5' + p, 'rot': '3' + p})
        d['plan']['pages'][0]['els'].append({'t': 'tekst', 'p': ['0' + p, 5], 't': 'EVILTXT' + p, 'fs': '9' + p, 'rot': '1' + p})
        return d
    return m
def proto(d):
    for part in ('doc', 'sch', 'print'):
        d[part]['__proto__'] = {'pwn': 1, 'polen': 99}; d[part]['constructor'] = {'prototype': {'pwn': 1}}
    d['__proto__'] = {'pwn': 1}; d['sch']['groups'][0]['__proto__'] = {'pwn': 1}
    d['plan']['pages'][0]['__proto__'] = {'pwn': 1}; d['plan']['pages'][0]['els'].append({'__proto__': {'pwn': 1}, 't': 'sym'})
    d['mat']['qty']['__proto__'] = 5; d['mat']['qty']['constructor'] = 7
    return d
def types(d):
    d['sch']['groups'][0]['diff'] = {'polen': {'x': BRK}, 'In': [BRK], 'type': None, 'Idn': True}
    d['sch']['dfPol'] = BRK; d['sch']['dfKab'] = {'a': 1}; d['sch']['kabel'] = ['a', BRK]
    d['doc']['p_net'] = BRK; d['doc']['p_aard_sys'] = {'x': 1}
    d['plan']['pages'][0]['els'] = [{'t': t, 'p': BRK, 'a': BRK, 'b': [BRK], 'pts': BRK} for t in ('muur', 'sym', 'tekst', 'maat', 'img', 'spil', 'bocht', BRK)] + d['plan']['pages'][0]['els']
    d['plan']['pages'][1]['name'] = {'x': BRK}; d['plan']['pages'].append(None); d['plan']['pages'].append(BRK)
    d['mat']['qty'] = {BRK: BRK}; d['mat']['extra'] = [{'n': BRK, 'q': BRK}, BRK, None]
    d['print']['paper'] = BRK; d['print']['extra'] = BRK
    return d
def big(d):
    d['doc']['k_naam'] = 'A' * 20_000_000; return d
def deep(d):
    d['doc']['diep'] = '__DEEP__'; return d
def manyfl(d):
    d['plan']['pages'] += [{'name': 'V' + str(i), 'els': copy.deepcopy(d['plan']['pages'][0]['els'])} for i in range(300)]; return d
LS_HOSTILE = {k: json.dumps(v) for k, v in {
  'aep_installateur': {'n_firma': PAYS['uitbraak'], 'n_contact': PAYS['basis'], 'logo': 'data:image/png;base64,AAAA' + BRK},
  'aep_orgs': [{'naam': PAYS['uitbraak'], 'adr': PAYS['mxss-math']}],
  'aep_favs': [PAYS['uitbraak'], {'x': PAYS['basis']}],
  'aep_settings': {'x': PAYS['uitbraak'], '__proto__': {'pwn': 1}},
  'aep_vis_default': {'__proto__': {'pwn': 1}, 'a': PAYS['basis']},
  'aep_projects': [{'naam': PAYS['uitbraak'], 'id': PAYS['basis'], 'datum': BRK}],
}.items()}
LS_HOSTILE['aep_lang'] = BRK; LS_HOSTILE['aep_theme'] = BRK; LS_HOSTILE['aep_format'] = BRK
CASES = []
for n, p in PAYS.items():
    CASES.append(('tekst-' + n, lambda d, p=p: walk(d, strs(p)), None, 'nl'))
for n in ('uitbraak', 'basis', 'mxss-math'):
    CASES.append(('getal-' + n, lambda d, p=PAYS[n]: walk(d, nums(p)), None, 'nl'))
    CASES.append(('data-' + n, lambda d, p=PAYS[n]: walk(d, datas(p)), None, 'nl'))
    CASES.append(('verdieping-' + n, floors(PAYS[n]), None, 'nl'))
    CASES.append(('foto-' + n, img_el(PAYS[n]), None, 'nl'))
CASES += [('tekst-uitbraak-FR', lambda d: walk(d, strs(BRK)), None, 'fr'),
          ('tekst-basis-EN', lambda d: walk(d, strs(PAYS['basis'])), None, 'en'),
          ('vertaler-patroon-FR', lambda d: walk(d, strs('Verdeelbord: ' + 'x' * 50000 + ' Kring #' * 2000)), None, 'fr'),
          ('proto', proto, None, 'nl'), ('typen', types, None, 'nl'),
          ('opslag-browser', lambda d: d, LS_HOSTILE, 'nl'),
          ('groot-20MB', big, None, 'nl'), ('diep-20000', deep, None, 'nl'), ('300-verdiepingen', manyfl, None, 'nl')]
SCAN = """()=>{const q=s=>document.querySelectorAll(s).length,E=/evil\\.example/;
 const on=[...document.querySelectorAll('*')].filter(e=>[...e.attributes].some(a=>/^on/i.test(a.name)&&/__xss/.test(a.value))).length;
 const ext=[...document.querySelectorAll('*')].filter(e=>[...e.attributes].some(a=>/^(href|src|xlink:href|action|formaction|style|content)$/i.test(a.name)&&E.test(a.value.replace(/^data:[\\s\\S]*$/,'')))).length;
 window.__EXT=[...document.querySelectorAll('*')].filter(e=>[...e.attributes].some(a=>/^(href|src|xlink:href|action|formaction|style|content)$/i.test(a.name)&&E.test(a.value.replace(/^data:[\\s\\S]*$/,'')))).map(e=>e.outerHTML.slice(0,300)+' @'+(e.closest('[id]')||{}).id);const css=[...document.querySelectorAll('style')].filter(s=>E.test(s.textContent)).length;
 let pw=0;try{pw=('pwn' in {})||('pwn' in [])||('polen' in {})?1:0}catch(e){pw=1}
 return {xss:window.__xss||0,onattr:on,ext:ext,css:css,iframe:q('iframe'),fo:q('foreignObject'),form:[...document.querySelectorAll('body form')].filter(f=>!f.id||!/^(docform|form_doc|f_doc|dform|pform)$/.test(f.id)).map(f=>f.id||'?').filter(x=>!window.__FORMS0||!window.__FORMS0.includes(x)).length,meta:q('body meta,body base'),
  script:[...document.scripts].filter(s=>/__xss/.test(s.textContent)&&s.textContent.length<300).length,proto:pw,
  addr:location.href.split('#')[0]!==%r?location.href:0}}""" % URL
INIT = """window.showSaveFilePicker=undefined;window.showOpenFilePicker=undefined;window.showDirectoryPicker=undefined;
try{localStorage.setItem('aep_brw','1');localStorage.setItem('aep_upd','0');localStorage.setItem('aep_lang',%s);%s}catch(e){};
window.__v=[];document.addEventListener('securitypolicyviolation',e=>window.__v.push(e.violatedDirective+'|'+(e.blockedURI||'')))"""
def tryc(pg, sel, t=2500):
    try: pg.locator(sel).filter(visible=True).first.click(timeout=t); return True
    except Exception: return False
tmp = tempfile.mkdtemp(prefix='hostile2-'); bad = []; rows = []
with sync_playwright() as p:
    br = getattr(p, os.environ.get('VS_BROWSER', 'chromium')).launch()
    for name, mut, ls, lang in CASES:
        if FILT and FILT not in name: continue
        path = os.path.join(tmp, name + '.vsx')
        txt = json.dumps(mut(copy.deepcopy(BASE))).replace('"__DEEP__"', '{"a":' * 20000 + '1' + '}' * 20000)
        with open(path, 'w', encoding='utf-8') as fh: fh.write(txt)
        lsjs = ''.join(f'localStorage.setItem({json.dumps(k)},{json.dumps(v)});' for k, v in (ls or {}).items())
        c = br.new_context(viewport={'width': 1500, 'height': 1000})
        c.add_init_script(INIT % (json.dumps(lang), lsjs))
        pg = c.new_page(); reqs = []; errs = []; dlg = []
        pg.on('request', lambda r: reqs.append(r.url) if not r.url.startswith(('file:', 'data:', 'blob:', 'about:')) else None)
        pg.on('pageerror', lambda e: errs.append(str(e)[:120])); pg.on('dialog', lambda d: (dlg.append(d.message[:80]), d.dismiss()))
        pg.on('popup', lambda w: reqs.append('POPUP ' + w.url))
        pg.goto(URL); pg.wait_for_timeout(900); pg.evaluate("window.__FORMS0=[...document.querySelectorAll('body form')].map(f=>f.id||'?')")
        if pg.evaluate("!document.getElementById('pj_dlg').hidden"): pg.keyboard.press('Escape')
        t0 = time.time(); refused = False
        try:
            pg.click('#t-proj'); pg.click('#pj_open'); pg.wait_for_timeout(250)
            pg.set_input_files('#pj_upl', path); pg.wait_for_timeout(1500)
            if pg.locator('#pj_yes').count() and pg.locator('#pj_yes').is_visible(): pg.click('#pj_yes'); pg.wait_for_timeout(800)
            refused = pg.evaluate("!document.getElementById('pj_dlg').hidden")
            if refused: pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        except Exception as e: errs.append('OPEN ' + str(e)[:80])
        topen = time.time() - t0; steps = 0
        for t in ('proj', 'eend', 'sit', 'exp', 'help', 'proj'):
            try:
                pg.click('#t-' + t, timeout=20000); pg.wait_for_timeout(1800 if t == 'exp' else 350); steps += 1
                if t == 'proj' and tryc(pg, '#tbp'):
                    pg.wait_for_timeout(300); tryc(pg, '[data-z="+"]', 800); tryc(pg, '[data-z="fit"]', 800); pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
                if t == 'eend':
                    for s in pg.locator('#sv [data-k],#sv [data-p],#sv [data-i]').all()[:6]:
                        try: s.click(timeout=800, force=True); pg.wait_for_timeout(100)
                        except Exception: pass
                if t == 'sit':
                    for b in pg.locator('button.sp-fl').all()[:4]:
                        try: b.click(timeout=800); pg.wait_for_timeout(120)
                        except Exception: pass
                    tryc(pg, 'text=VOORRAAD', 1200); pg.wait_for_timeout(200)
                    for s in pg.locator('.vr-it:not([disabled])').all()[:3]:
                        try: s.click(timeout=600); pg.wait_for_timeout(80)
                        except Exception: pass
                    pg.keyboard.press('Escape')
                    tryc(pg, 'text=INSTELLINGEN', 1200); pg.wait_for_timeout(200); tryc(pg, '[data-a="pgright"]', 600); tryc(pg, '[data-a="pgleft"]', 600)
                    bx = pg.locator('#p-sit svg').first.bounding_box()
                    if bx:
                        for i in range(5): pg.mouse.click(bx['x'] + bx['width'] * (.2 + .12 * i), bx['y'] + bx['height'] * .5); pg.wait_for_timeout(60)
            except Exception as e: errs.append('TAB ' + t + ' ' + str(e)[:60])
        alive = False
        try: alive = pg.evaluate('1+1', ) == 2
        except Exception: pass
        r = pg.evaluate(SCAN) if alive else {'dood': 1}; v = pg.evaluate("window.__v") if alive else []
        prob = {k: x for k, x in r.items() if x}
        row = dict(naam=name, open_s=round(topen, 1), geweigerd=refused, tabs=steps, fouten_js=len(errs), dialoog=dlg[:2], prob=prob, aanvr=reqs[:3], csp=v[:3])
        row['zichtbaar']=pg.evaluate("(()=>{const R=/EVIL|__xss|evil\\.example/;return R.test(document.body.innerText)||[...document.querySelectorAll('input,textarea,select')].some(i=>R.test(i.value))||[...document.querySelectorAll('svg text,svg tspan,button')].some(e=>R.test(e.textContent))||[...document.querySelectorAll('img[src^=\"data:\"]')].some(i=>R.test(i.getAttribute('src')))})()") if alive else None
        row['extdet']=pg.evaluate('window.__EXT||[]')[:3] if alive else []
        rows.append(row)
        # een bestand dat aanvaard wordt, mag nadien geen fouten geven (een kapotte opbouw moet bij het openen geweigerd worden)
        jserr = [e for e in errs if not e.startswith(('OPEN ', 'TAB '))]  # enkel fouten van het programma, niet van de test
        B = bool(prob or reqs or v or not alive or dlg or (jserr and not refused))
        if B: bad.append(row)
        print(('PROBLEEM ' if B else 'ok       ') + json.dumps(row, ensure_ascii=False)[:400] + ('  js: ' + ' | '.join(sorted(set(errs)))[:300] if errs else ''), flush=True)
        c.close()
    br.close()
print(f'{os.environ.get("VS_BROWSER","chromium")}: {len(rows)} gevallen, {len(bad)} problemen')
sys.exit(1 if bad or not rows else 0)
