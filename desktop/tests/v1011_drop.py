"""Punt 1 als eindgebruiker: bestanden slepen (nagebootste DataTransfer met echte bestanden)."""
import json,sys,os,base64,io
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
from PIL import Image
APP=os.path.abspath(sys.argv[1]);bad=0
def ok(c,m):
    global bad
    print(('OK   ' if c else 'FOUT ')+m,flush=True);bad+=not c
b=io.BytesIO();Image.new('RGB',(800,600),(200,220,240)).save(b,'JPEG');JPG=base64.b64encode(b.getvalue()).decode()
PDF=base64.b64encode(open(os.path.join(HERE,'..','..','README.md'),'rb').read()).decode()
proj=open(os.path.join(HERE,'compat-fixtures','v060-rijk.json')).read()
JS='''async ([sel,files,over])=>{const dt=new DataTransfer();for(const [n,t,b64] of files){const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));dt.items.add(new File([bin],n,{type:t}))}
 const el=document.querySelector(sel);const r=el.getBoundingClientRect(),o={bubbles:true,cancelable:true,dataTransfer:dt,clientX:r.x+r.width/2,clientY:r.y+r.height/2};
 el.dispatchEvent(new DragEvent('dragenter',o));const ov=new DragEvent('dragover',o);el.dispatchEvent(ov);const hl=document.getElementById('sp_cv').classList.contains('dropbg');
 if(over)return {hl,prevented:ov.defaultPrevented};const d=new DragEvent('drop',o);el.dispatchEvent(d);return {hl,prevented:d.defaultPrevented}}'''
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':1600,'height':1000});ctx.add_init_script('try{localStorage.setItem("aep_brw","1")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    st=lambda:V.evaluate('()=>document.getElementById("saved").textContent+" | "+(document.querySelector("#msg,.msg,#toast")||{}).textContent')
    nimg=lambda:V.evaluate('()=>AEP_plan.get().pages.reduce((a,p)=>a+p.els.filter(e=>e.type==="img").length,0)')
    # foto op het situatieplan
    V.click('#t-sit');V.wait_for_timeout(500)
    r=V.evaluate(JS,['#sp_cv',[['foto.jpg','image/jpeg',JPG]],True]);ok(r['hl'] and r['prevented'],'tijdens slepen licht het tekenvlak op')
    n0=nimg();r=V.evaluate(JS,['#sp_cv',[['foto.jpg','image/jpeg',JPG]],False]);V.wait_for_timeout(1500)
    ok(nimg()==n0+1,'foto op het situatieplan = achtergrond toegevoegd');ok(not V.evaluate('document.getElementById("sp_cv").classList.contains("dropbg")'),'oplichten weg na loslaten')
    el=V.evaluate('()=>{const p=AEP_plan.get().pages[0];return p.els[p.els.length-1]}');ok(el['type']=='img' and el['src'].startswith('data:image/jpeg'),'foto zit in het plan als afbeelding')
    V.keyboard.press('Control+z');V.wait_for_timeout(400);ok(nimg()==n0,'Ctrl+Z haalt de gesleepte foto weg')
    # twee foto's: alleen de eerste
    n0=nimg();V.evaluate(JS,['#sp_cv',[['a.jpg','image/jpeg',JPG],['b.jpg','image/jpeg',JPG]],False]);V.wait_for_timeout(1500)
    ok(nimg()==n0+1,'twee foto\'s tegelijk: alleen de eerste')
    # verkeerd bestand op het plan
    V.evaluate(JS,['#sp_cv',[['tekst.txt','text/plain',PDF]],False]);V.wait_for_timeout(400)
    dl=V.evaluate('()=>!document.getElementById("pj_dlg").hidden?document.getElementById("pj_dlg").innerText:""');ok('kan VoltSchematix niet openen' in dl,'verkeerd bestand: melding')
    V.evaluate('()=>{const b=document.getElementById("pj_okx");if(b)b.click()}')
    # foto buiten het situatieplan
    V.click('#t-eend');V.wait_for_timeout(400);n0=nimg();V.evaluate(JS,['body',[['foto.jpg','image/jpeg',JPG]],False]);V.wait_for_timeout(400)
    t=V.evaluate('()=>document.body.innerText');ok('los te laten' in t or 'tekenvlak van het situatieplan' in t,'foto buiten het situatieplan: melding waar ze moet');ok(nimg()==n0,'en niets toegevoegd')
    # .trik
    V.evaluate(JS,['body',[['klant.trik','application/octet-stream',PDF]],False]);V.wait_for_timeout(400)
    dl=V.evaluate('()=>!document.getElementById("pj_dlg").hidden?document.getElementById("pj_dlg").innerText:""');ok('.trik' in dl,'.trik: melding')
    V.evaluate('()=>{const b=document.getElementById("pj_okx");if(b)b.click()}')
    # projectbestand openen (niets gewijzigd -> meteen)
    ok(V.url.startswith('file://'),'pagina niet verlaten')
    dlg=lambda:V.evaluate('()=>!document.getElementById("pj_dlg").hidden?document.getElementById("pj_dlg").innerText:""')
    V.evaluate(JS,['#p-sit',[['rijk.vsx','application/json',base64.b64encode(proj.encode()).decode()]],False]);V.wait_for_timeout(800)
    t=dlg();ok('opgeslagen' in t,'projectbestand slepen met niet-opgeslagen werk: eerst de vraag: '+t[:80].replace(chr(10),' '))
    V.get_by_role('button',name='Toch verdergaan').click();V.wait_for_timeout(1500)
    ok(V.evaluate('()=>AEP_sch.get().groups.length')==len(json.loads(proj)['sch']['groups']) and not dlg(),'na Toch verdergaan is het project geopend')
    V.evaluate(JS,['#sp_cv',[['rijk.vsx','application/json',base64.b64encode(proj.encode()).decode()]],False]);V.wait_for_timeout(1000)
    ok(not dlg() or 'Niet-opgeslagen' not in dlg(),'projectbestand op het situatieplan: opent zonder vraag (niets gewijzigd)')
    print('fouten op de pagina:',errs);bad+=len(errs);br.close()
print('RESULTAAT',bad,'fout')
sys.exit(1 if bad else 0)
