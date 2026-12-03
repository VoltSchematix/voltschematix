"""Punt 6, meerdere borden met een eigen net: Net en Aarding uitgevinkt = niet op titelhoek en niet in de lijst met kringen."""
import json,sys,os,re,html,urllib.parse,copy
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1]);v=json.load(open(os.path.join(HERE,'compat-fixtures','lindenlaan.vsx')))
g=copy.deepcopy(v['sch']['groups'][0]);g['root']=True;g['sec']={'naam':'Kast 2','net':'Driefasig 3×230 V','aard':'IT'};g['kringen']=g['kringen'][:2]
for k in g['kringen']:
    k['letter']='';[it.update(id=it['id']+'b') for p in k['punten'] for it in p['items']]
v['sch']['groups'].append(g);v['doc']['p_net']='Driefasig 3N×400 V';v['doc']['p_aard_sys']='TT';v['plan']=None
def txt(svg):return ' '.join(html.unescape(re.sub('<[^>]+>','',m)) for m in re.findall(r'<text[^>]*>(.*?)</text>',svg,re.S))
bad=0
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1600,'height':1000});ctx.add_init_script('try{localStorage.setItem("aep_brw","1")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(null);AEP_print.set(p.print||null)}',v)
    def pr():
        V.click('#t-eend');V.wait_for_timeout(400);V.click('#t-exp');V.wait_for_timeout(1500)
        return ' '.join(txt(urllib.parse.unquote(s.split(',',1)[1])) for s in V.evaluate("[...document.querySelectorAll('#pr_pages img')].map(i=>i.src)"))
    def setv(k,on):
        V.click('#t-proj');V.wait_for_timeout(200)
        if V.is_checked('#v_'+k)!=on:V.click('#v_'+k)
    for net,aard in [(1,1),(0,1),(1,0),(0,0)]:
        setv('p_net',bool(net));setv('p_aard_sys',bool(aard));t=pr()
        hasN=('3 x 230V' in t) or ('400V' in t);hasA=bool(re.search(r'\bIT\b',t)) or ' TT' in t or '· TT' in t
        ok=(hasN==bool(net)) and (hasA==bool(aard));bad+=not ok
        print(f'net {net} aarding {aard}: net op afdruk {hasN}, aarding op afdruk {hasA}',''if ok else 'FOUT')
    print('fouten:',errs);b.close()
print('RESULTAAT',bad,'fout')
sys.exit(1 if bad else 0)
