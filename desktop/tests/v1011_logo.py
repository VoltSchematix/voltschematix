"""1.0.11 (websitetest 6-12-2026): wat het programma zelf in de browser bewaart, moet na herladen of herstarten volledig terugkomen.
1 het logo uit een geopend project (zonder eigen logo in het profiel) blijft, ook op de titelhoek; 2 oude velden zonder invulveld
(p_nr, p_nb …) blijven en gaan mee in het bestand; 3 met een eigen logo in het profiel blijft dat eigen logo gelden (zoals bij openen);
4 Nieuw project: geen logo of oude velden van het vorige project; 5 de pagina heeft een eigen pictogram (geen /favicon.ico nodig).
Gebruik: python v1011_logo.py index.html [chromium|firefox|webkit]   (of VS_BROWSER)"""
import json, sys, os, threading, functools, http.server
HERE = os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP = os.path.abspath(sys.argv[1]); BR = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('VS_BROWSER', 'chromium')
ZWAAR = os.path.join(HERE, 'compat-fixtures', 'zwaar.json')   # fictief project met eigen logo en oude velden
OLD = ['p_aard', 'p_amp', 'p_nb', 'p_nr', 'p_type']
class _Stil(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
# via een lokale webserver (zoals de website): bij file:// bewaart Chromium de opslag niet betrouwbaar over herladen heen
_srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_Stil, directory=os.path.dirname(APP)))
threading.Thread(target=_srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/%s' % (_srv.server_address[1], os.path.basename(APP))
OK = [0]; BAD = []
def chk(c, t):
    if c: OK[0] += 1
    else: BAD.append(t)
    print(('ok   ' if c else 'FOUT ') + t, flush=True)
with sync_playwright() as p:
    b = getattr(p, BR).launch(); ctx = b.new_context(viewport={'width': 1500, 'height': 950})
    # nieuwe browsercontext = lege opslag
    ctx.add_init_script('try{localStorage.setItem("aep_brw","1");localStorage.setItem("aep_upd","0")}catch(e){}')
    V = ctx.new_page(); errs = []; reqs = []
    V.on('pageerror', lambda e: errs.append(str(e)[:200]))
    V.on('request', lambda r: reqs.append(r.url) if 'favicon' in r.url else None)
    V.goto(URL); V.wait_for_timeout(1500)
    fix = json.load(open(ZWAAR))
    def open_proj():
        V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(p.plan||null);AEP_print.set(p.print||null)}', fix)
        V.wait_for_timeout(800)
    def reload():
        V.wait_for_timeout(1200); V.reload(); V.wait_for_timeout(2000)
        dl = V.evaluate("(()=>{const d=document.getElementById('pj_dlg');return d&&!d.hidden?d.innerText.slice(0,120).replace(/\\n/g,' / '):''})()")
        if dl: print('   (venster na herladen:', dl, ')', flush=True)
    def tb_imgs():
        V.click('#t-proj'); V.wait_for_timeout(400); return V.evaluate("document.querySelectorAll('#tbp image').length")
    doc = lambda: V.evaluate('AEP_doc.get()')
    logo_ref = fix['doc']['_logoOwn']
    # 1 en 2
    open_proj(); n0 = tb_imgs(); d0 = doc()
    chk(n0 >= 1 and d0.get('_logoOwn') == logo_ref, f'1 project met eigen logo geopend: logo op de titelhoek ({n0})')
    reload(); n1 = tb_imgs(); d1 = doc()
    chk(n1 == n0 and d1.get('_logoOwn') == logo_ref, f'1 na herladen: logo er nog, ook op de titelhoek ({n1})')
    chk(all(d1.get(k) == fix['doc'].get(k) for k in OLD), '2 na herladen: oude velden zonder invulveld ongewijzigd ' + str({k: d1.get(k) for k in OLD}))
    reload(); d2 = doc()
    chk(d2.get('_logoOwn') == logo_ref and all(d2.get(k) == fix['doc'].get(k) for k in OLD), '1+2 na een tweede keer herladen: nog altijd alles')
    # 3: eigen logo in het profiel gaat voor (zoals bij het openen van een bestand)
    eigen = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC'
    V.evaluate("l=>{const i=JSON.parse(localStorage.getItem('aep_installateur')||'{}');i.logo=l;localStorage.setItem('aep_installateur',JSON.stringify(i))}", eigen)
    open_proj(); reload(); d3 = doc()
    chk(d3.get('_logoOwn') == eigen, '3 met een eigen logo in het profiel: na herladen geldt het eigen logo')
    st = V.evaluate("localStorage.getItem('aep_project')") or ''
    chk(logo_ref not in st, '3 het logo van het project wordt dan niet dubbel in de browser bewaard')
    V.evaluate("()=>{const i=JSON.parse(localStorage.getItem('aep_installateur')||'{}');delete i.logo;localStorage.setItem('aep_installateur',JSON.stringify(i))}")
    # 4: nieuw project
    open_proj(); V.wait_for_timeout(600)
    V.evaluate('AEP_doc.blank()'); V.wait_for_timeout(600); reload(); d4 = doc()
    chk(not d4.get('_logoOwn') and not any(d4.get(k) for k in OLD), '4 Nieuw project en herladen: geen logo of oude velden van het vorige project')
    # 5
    chk(V.evaluate("!!document.querySelector('link[rel=icon][href^=\"data:image/png\"]')"), '5 eigen pictogram in de pagina')
    chk(not errs, f'geen JS-fouten {errs[:3]}')
    b.close()
print(f'{BR}: {OK[0]} ok, {len(BAD)} fout'); sys.exit(1 if BAD else 0)
