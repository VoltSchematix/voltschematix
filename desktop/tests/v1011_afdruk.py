"""Afdruk 1.0.11: titelhoek 35% groter op elk blad; zelf verdeelde bladen allemaal even groot, groter dan automatisch
(hoogstens 1,4 keer). Gebruik: python3 v1011_afdruk.py PAGINA.html"""
import json,sys,os,re,urllib.parse,copy
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1]);bad=0
def ok(c,m):
    global bad
    print(('OK   ' if c else 'FOUT ')+m,flush=True);bad+=not c
v=json.load(open(os.path.join(HERE,'compat-fixtures','lindenlaan.vsx')));v['plan']=None
g=v['sch']['groups'][0];g['kringen']=g['kringen'][:7];v['sch']['groups']=[g]
for k in g['kringen']:k['punten']=k['punten'][:2]
def pages(V,x):
    V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(null);AEP_print.set(p.print||null)}',x)
    V.click('#t-eend');V.wait_for_timeout(500);V.click('#t-exp');V.wait_for_timeout(1500)
    return [urllib.parse.unquote(s.split(',',1)[1]) for s in V.evaluate("[...document.querySelectorAll('#pr_pages img')].map(i=>i.src)")]
sc=lambda svg:float(re.search(r'<g transform="translate\([^)]*\) scale\(([0-9.]+)\)"><g clip-path',svg).group(1))
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1600,'height':1000});ctx.add_init_script('try{localStorage.setItem("aep_brw","1")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    P=pages(V,v);E=[s for s in P if 'Eendraadschema' in s]
    ok(all('scale(1.35)' in s for s in P),f'titelhoek 1,35 keer groter op alle {len(P)} bladen')
    a=sc(E[0]);ok(abs(a-1.15)<0.01 or a<1.15,f'automatisch: schema {a:.3f} (hoogstens 1,15)')
    m=copy.deepcopy(v);m['sch']['pageMode']='manual';m['sch']['groups'][0]['kringen'][3]['newPage']=True
    E=[s for s in pages(V,m) if 'Eendraadschema' in s];S=[sc(s) for s in E]
    ok(len(E)==2,'zelf verdeeld: 2 bladen');ok(len(set(round(x,4) for x in S))==1,f'zelf verdeeld: alle bladen even groot {S}')
    ok(S[0]>a+0.05 and S[0]<=1.15*1.4+0.001,f'zelf verdeeld: groter dan automatisch, hoogstens 1,61 ({S[0]:.3f})')
    print('fouten op de pagina:',errs);bad+=len(errs);b.close()
print('RESULTAAT',bad,'fout')
sys.exit(1 if bad else 0)
