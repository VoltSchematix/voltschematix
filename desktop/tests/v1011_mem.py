"""Punt 2: geheugen met 3 grote foto's en 40 wijzigingen; daarna alles ongedaan maken en opnieuw doen (moet exact kloppen)."""
import json,sys,os,base64,io,hashlib,random
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image
APP=os.path.abspath(sys.argv[1]);bad=0
def ok(c,m):
    global bad
    print(('OK   ' if c else 'FOUT ')+m,flush=True);bad+=not c
def photo(seed):
    random.seed(seed);im=Image.effect_noise((2400,1800),60+seed).convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=90);return base64.b64encode(b.getvalue()).decode()
P=[photo(i) for i in range(3)]
JS='''async ([files])=>{const dt=new DataTransfer();for(const [n,t,b64] of files){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));dt.items.add(new File([bin],n,{type:t}))}
 const el=document.getElementById('sp_cv');const r=el.getBoundingClientRect(),o={bubbles:true,cancelable:true,dataTransfer:dt,clientX:r.x+r.width/2,clientY:r.y+r.height/2};
 el.dispatchEvent(new DragEvent('dragover',o));el.dispatchEvent(new DragEvent('drop',o))}'''
with sync_playwright() as p:
    br=p.chromium.launch(args=['--enable-precise-memory-info','--js-flags=--expose-gc']);ctx=br.new_context(viewport={'width':1600,'height':1000});ctx.add_init_script('try{localStorage.setItem("aep_brw","1")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    cdp=ctx.new_cdp_session(V)
    def heap():
        cdp.send('HeapProfiler.collectGarbage');V.wait_for_timeout(300);cdp.send('HeapProfiler.collectGarbage');return V.evaluate('performance.memory.usedJSHeapSize')/1e6
    V.click('#t-sit');V.wait_for_timeout(500);h0=heap()
    V.evaluate('P=>{const pl=AEP_plan.get();P.forEach((b,i)=>pl.pages[0].els.push({type:"img",src:"data:image/jpeg;base64,"+b,x:500+i*300,y:500+i*300,w:12000,h:9000,op:.5,lock:false,exp:true}));AEP_plan.set(pl)}',P);V.wait_for_timeout(3000)
    V.locator('#sp_fit').click();V.wait_for_timeout(500);bx=V.locator('#sp_cv').bounding_box();V.mouse.click(bx['x']+bx['width']*0.45,bx['y']+bx['height']*0.45);V.wait_for_timeout(400)
    imgs=lambda:V.evaluate('()=>AEP_plan.get().pages[0].els.filter(e=>e.type==="img").map(e=>[e.src.length,e.src.slice(-40),e.rot||0,e.x,e.y])')
    ok(len(imgs())==3,'3 foto\'s op het plan')
    rot=V.get_by_role('button',name='↻').first if V.get_by_role('button',name='↻').count() else None
    import time;t0=time.time();n=0
    for i in range(40):
        b=V.locator('#sp_props button:has-text("↻")').first
        if b.count():b.click();n+=1
        V.wait_for_timeout(30)
    dt=time.time()-t0;ok(n==40,f'40 wijzigingen (draaien) in {dt:.1f} s')
    end=imgs();h1=heap();print(f'   geheugen JS: leeg {h0:.0f} MB, na 3 foto\'s + 40 wijzigingen {h1:.0f} MB')
    for i in range(40):
        V.locator('#sp_undo').click();V.wait_for_timeout(40)
    ok(len(imgs())==3 and all(x[2]==0 for x in imgs()),'alles ongedaan maken: foto\'s terug in de beginstand')
    for i in range(40):
        V.locator('#sp_redo').click();V.wait_for_timeout(40)
    ok(imgs()==end,'alles opnieuw doen: zelfde foto\'s, zelfde stand')
    # opgeslagen bestand bevat de foto zelf (geen verwijzing)
    pj=V.evaluate('()=>JSON.stringify(AEP_plan.get())');ok('aep-mem:' not in pj and 'blob:' not in pj and pj.count('data:image/jpeg')>=3,'opgeslagen plan bevat de foto\'s zelf')
    # scherm gebruikt blob:-verwijzing
    hs=V.evaluate('()=>[...document.querySelectorAll("#sp_sv image")].map(i=>i.getAttribute("href").slice(0,5))');ok(hs and all(h=='blob:' for h in hs),'op het scherm: korte verwijzing '+str(hs))
    # niet-opgeslagen controle
    V.click('#t-exp');V.wait_for_timeout(2500);pr=V.evaluate('()=>document.querySelectorAll("#pr_pages img").length');V.click('#t-sit');V.wait_for_timeout(300)
    ok(pr>0 and V.evaluate('()=>document.querySelectorAll("#pr_pages img").length')==0,'afdrukvoorbeeld leeg na verlaten van Afdrukken')
    V.click('#t-exp');V.wait_for_timeout(2500);s=V.evaluate('()=>[...document.querySelectorAll("#pr_pages img")].map(i=>decodeURIComponent(i.src)).join("").indexOf("data:image/jpeg")');ok(s>=0,'afdrukvoorbeeld bevat de echte foto')
    h2=heap();print(f'   geheugen JS in Afdrukken: {h2:.0f} MB')
    print('fouten op de pagina:',errs);bad+=len(errs);br.close()
print('RESULTAAT',bad,'fout')
sys.exit(1 if bad else 0)
