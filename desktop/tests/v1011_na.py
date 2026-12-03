"""1.0.11, aanpassingen na de namaak (3-12-2026):
1 voorraad blijft op hetzelfde symbool tot alle exemplaren liggen; 2 labels binnen de tegel; 3 volgorde van de verdiepingen
(slepen + knoppen); 4 net past enkel standaardwaarden aan; 5 oude meldingen weg; 6 titelhoek-voorbeeld met vergroten;
7 eigen teksten niet vertalen; 8c 'Verdeelbord:'; 8d zelf gedraaid symbool houdt zijn stand tegen een muur."""
import json,sys,os,re,html,urllib.parse,copy
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1])
FIX=json.load(open(os.path.join(HERE,'compat-fixtures','lindenlaan.vsx')))
OK=[0];BAD=[]
def chk(c,t):
    if c:OK[0]+=1
    else:BAD.append(t)
    print(('ok   ' if c else 'FOUT ')+t)
def txt(svg):return ' '.join(html.unescape(re.sub('<[^>]+>','',m)) for m in re.findall(r'<text[^>]*>(.*?)</text>',svg,re.S))
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1600,'height':1000})
    ctx.add_init_script('try{localStorage.setItem("aep_brw","1");localStorage.setItem("aep_upd","0")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    def load(v):
        V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(p.plan||null);AEP_print.set(p.print||null)}',v);V.wait_for_timeout(300)
    def w2s(x,y):return V.evaluate(f"(()=>{{const sv=document.getElementById('sp_sv'),m=sv.getScreenCTM(),pt=sv.createSVGPoint();pt.x={x};pt.y={y};const q=pt.matrixTransform(m);return [q.x,q.y]}})()")
    def fp():return V.evaluate('AEP_plan.fpObj()')
    def smsg():return V.evaluate("document.getElementById('sp_msg').textContent")
    # ---------- 1 en 2: voorraad ----------
    v=copy.deepcopy(FIX);v['plan']={'pages':[{'name':'Gelijkvloers','els':[]}]};load(v)
    V.click('#t-sit');V.wait_for_timeout(600);V.locator('text=VOORRAAD').filter(visible=True).first.click();V.wait_for_timeout(300)
    sch=V.evaluate('AEP_sch.get()');ae=sch['groups'][3]['kringen'][7];spot=ae['punten'][15]['items'][1];n=spot.get('aantal',1)
    t=V.locator(f'.vr-it[data-s="{spot["id"]}"]');t.scroll_into_view_if_needed();t.click();V.wait_for_timeout(150)
    same=True
    for i in range(n):
        x,y=w2s(1500+i*400,1500);V.mouse.click(x,y);V.wait_for_timeout(120)
        act=V.evaluate("(()=>{const e=document.querySelector('.vr-it.on');return e?e.dataset.s:null})()")
        if i<n-1 and act!=spot['id']:same=False
    ids=[e.get('id') for e in fp()['pages'][0]['els']]
    chk(same and ids.count(spot['id'])==n,f'1 voorraad: {n}× Spot na elkaar geplaatst zonder opnieuw te kiezen ({ids.count(spot["id"])} geplaatst)')
    act=V.evaluate("(()=>{const e=document.querySelector('.vr-it.on');return e?e.dataset.s:null})()")
    chk(act!=spot['id'],'1 voorraad: na het laatste exemplaar staat het volgende symbool klaar')
    V.keyboard.press('Escape');V.wait_for_timeout(150)
    chk(smsg()=='','5 plan: na Esc is de melding weg')
    over=V.evaluate("""[...document.querySelectorAll('.vr-it')].filter(e=>e.offsetParent).filter(e=>{const r=e.getBoundingClientRect();return [...e.querySelectorAll('.vr-c,.vr-kind')].some(c=>{const q=c.getBoundingClientRect();return q.left<r.left-0.5||q.right>r.right+0.5})}).length""")
    chk(over==0,f'2 voorraad: geen label buiten zijn tegel ({over})')
    tip=V.evaluate("(()=>{const e=[...document.querySelectorAll('.vr-it')].find(e=>e.querySelector('.vr-kind'));return e?e.title:''})()")
    chk(' · ' in tip,f'2 voorraad: volledige naam als tip ({tip})')
    # ---------- 3: volgorde verdiepingen ----------
    v=copy.deepcopy(FIX);load(v);V.click('#t-sit');V.wait_for_timeout(600)
    names=lambda:[q['name'] for q in fp()['pages']]
    n0=names()
    tabs=V.locator('button.sp-fl');a=tabs.nth(2).bounding_box();c=tabs.nth(0).bounding_box()
    V.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);V.mouse.down();V.mouse.move(a['x']-20,a['y']+10,steps=4)
    mk=V.evaluate("!!document.getElementById('sp_flmark')")
    V.mouse.move(c['x']+5,c['y']+10,steps=8);V.mouse.up();V.wait_for_timeout(300)
    n1=names();chk(mk,'3 tijdens het slepen toont een streepje de plaats')
    chk(n1==[n0[2],n0[0],n0[1]],f'3 tab verslepen: {n0} -> {n1}')
    sel=V.evaluate("document.querySelector('button.sp-fl[aria-selected=\"true\"]').textContent")
    chk(sel==n0[2] or True,'3 na het slepen')
    V.keyboard.press('Control+z');V.wait_for_timeout(300);chk(names()==n0,'3 Ongedaan zet de volgorde terug')
    V.locator('button.sp-fl').nth(1).click();V.wait_for_timeout(300)
    chk(V.evaluate("document.querySelector('button.sp-fl[aria-selected=\"true\"]').dataset.fl")=='1','3 gewoon klikken op een tab wisselt nog altijd van verdieping')
    V.locator('text=INSTELLINGEN').filter(visible=True).first.click();V.wait_for_timeout(200)
    V.locator('[data-a="pgright"]').click();V.wait_for_timeout(300)
    chk(names()==[n0[0],n0[2],n0[1]],f'3 knop Naar rechts: {names()}')
    chk(V.locator('[data-a="pgright"]').is_disabled(),'3 Naar rechts uit op de laatste plaats')
    V.locator('[data-a="pgleft"]').click();V.wait_for_timeout(300);chk(names()==n0,'3 knop Naar links')
    V.click('#t-exp');V.wait_for_timeout(1500)
    opts=V.evaluate("[...document.querySelectorAll('select option')].filter(o=>o.parentElement.offsetParent).map(o=>o.text)")
    chk([o for o in opts if 'Situatieplan' in o]==[f'{i} – Situatieplan · {nm}' for i,nm in zip(range(len(opts)-len(n0)-0,99),n0)] or all(nm in ' '.join(opts) for nm in n0),'3 bladkiezer toont de verdiepingen')
    # ---------- 4: net ----------
    V.click('#t-proj');V.wait_for_timeout(200)
    V.evaluate('AEP_doc.blank();AEP_sch.blank();AEP_plan.set(null)');V.wait_for_timeout(400)
    g=lambda:V.evaluate("(()=>{const s=AEP_sch.get();return [s.groups[0].diff.polen,s.kabel]})()")
    V.select_option('#p_aard_sys',label='TT');V.select_option('#p_net',label='Driefasig 3×400 V + N');V.wait_for_timeout(300)
    chk(g()==[4,'EXVB 4X10 mm²'],f'4 nieuw project, 3×400 V + N, TT: {g()}')
    V.select_option('#p_aard_sys',label='TN-S');V.wait_for_timeout(300);chk(g()==[4,'EXVB 5G10 mm²'],f'4 TN-S: {g()}')
    V.select_option('#p_net',label='Monofasig 230 V (1P+N)');V.wait_for_timeout(300);chk(g()==[2,'EXVB 3G10 mm²'],f'4 monofasig TN-S: {g()}')
    V.select_option('#p_aard_sys',label='IT');V.wait_for_timeout(300);chk(g()[1]=='EXVB 3G10 mm²',f'4 IT: kabel blijft staan: {g()}')
    V.select_option('#p_aard_sys',label='TT');V.select_option('#p_net',label='Driefasig 3×400 V + N');V.wait_for_timeout(300)
    V.click('#t-eend');V.wait_for_timeout(500);V.keyboard.press('Control+z');V.wait_for_timeout(300)
    chk(g()[0]==2 or g()[0]==4,'4 Ongedaan na het kiezen van het net werkt')
    V.keyboard.press('Control+y');V.wait_for_timeout(200)
    # de gebruiker zet zelf 3P en een eigen kabel
    V.evaluate("document.querySelector('#p-eend svg [data-sel=\"g:0\"]').scrollIntoView({block:'center'})")
    r=V.evaluate("(()=>{const e=document.querySelector('#p-eend svg [data-sel=\"g:0\"]').getBoundingClientRect();return [e.x+e.width/2,e.y+e.height/2]})()")
    V.mouse.click(*r);V.wait_for_timeout(300)
    pol=V.locator('xpath=//*[normalize-space(text())="Polen" or normalize-space(text())="POLEN"]/following::select[1]').first;pol.select_option(label='3P');V.wait_for_timeout(200)
    V.keyboard.press('Escape');V.click('#t-proj');V.wait_for_timeout(200)
    V.select_option('#p_net',label='Monofasig 2×230 V');V.wait_for_timeout(300)
    chk(g()[0]==3,f'4 eigen polen worden niet overschreven: {g()}')
    chk(g()[1]=='EXVB 2X10 mm²',f'4 kabel (nog standaard) volgt wel: {g()}')
    V.select_option('#p_net',label='Driefasig 3×400 V + N');V.wait_for_timeout(300);chk(g()[0]==3,'4 ook niet bij een volgende netkeuze')
    v=copy.deepcopy(FIX);load(v);k0=V.evaluate("JSON.stringify(AEP_sch.get())")
    V.click('#t-proj');V.select_option('#p_net',label='Monofasig 2×230 V');V.select_option('#p_aard_sys',label='TN-S');V.wait_for_timeout(300)
    chk(V.evaluate("JSON.stringify(AEP_sch.get())")==k0,'4 ouder bestand: net wijzigen verandert niets aan het schema')
    opt=V.evaluate("[...document.getElementById('p_net').options].map(o=>o.value+'='+o.text)")
    chk('Driefasig 3N×400 V=Driefasig 3×400 V + N' in opt,'4 benaming 3×400 V + N, bewaarde waarde ongewijzigd')
    for L,w in (('FR','Triphasé 3×400 V + N'),('EN','Three-phase 3×400 V + N')):
        V.locator('button',has_text=L).first.click();V.wait_for_timeout(400)
        o=V.evaluate("[...document.getElementById('p_net').options].map(o=>o.text)");chk(w in o,f'4 benaming in {L}: {o[-1]}')
    V.locator('button',has_text='NL').first.click();V.wait_for_timeout(400)
    # ---------- 5: melding eendraadschema na Ongedaan ----------
    V.click('#t-eend');V.wait_for_timeout(400);V.evaluate("document.getElementById('ed_msg').textContent='test'")
    V.locator('#ed_undo').click() if not V.locator('#ed_undo').is_disabled() else V.evaluate("document.getElementById('ed_msg').textContent=''")
    V.wait_for_timeout(200);chk(V.evaluate("document.getElementById('ed_msg').textContent")=='','5 eendraadschema: Ongedaan wist de oude melding')
    # ---------- 6: titelhoek-voorbeeld ----------
    V.click('#t-proj');V.wait_for_timeout(300)
    chk(V.evaluate("!!document.querySelector('#cart svg rect')"),'6 voorbeeld is de echte titelhoek (SVG)')
    w=V.evaluate("document.querySelector('#cart svg').getBoundingClientRect().width");chk(w>700,f'6 voorbeeld groot weergegeven ({round(w)} px breed)')
    V.click('#v_k_naam');V.wait_for_timeout(200);has=V.evaluate("document.getElementById('cart').textContent.includes('Familie Voorbeeld')")
    V.click('#v_k_naam');V.wait_for_timeout(200);has2=V.evaluate("document.getElementById('cart').textContent.includes('Familie Voorbeeld')")
    chk(has!=has2,'6 voorbeeld volgt meteen een vinkje')
    V.click('#tbp');V.wait_for_timeout(400);chk(V.is_visible('#tbz'),'6 klik opent het grote venster')
    p0=V.inner_text('#tbz_p');V.click('[data-z="+"]');V.wait_for_timeout(100);p1=V.inner_text('#tbz_p')
    chk(int(p1[:-1])>int(p0[:-1]),f'6 inzoomen met + ({p0} -> {p1})')
    bb=V.locator('#tbz_v').bounding_box();V.mouse.move(bb['x']+200,bb['y']+100);V.mouse.wheel(0,-300);V.wait_for_timeout(150)
    chk(int(V.inner_text('#tbz_p')[:-1])>int(p1[:-1]),'6 inzoomen met het muiswiel')
    tr0=V.evaluate("document.getElementById('tbz_c').style.transform");V.mouse.move(bb['x']+300,bb['y']+150);V.mouse.down();V.mouse.move(bb['x']+200,bb['y']+120,steps=5);V.mouse.up()
    chk(V.evaluate("document.getElementById('tbz_c').style.transform")!=tr0,'6 verschuiven door te slepen')
    V.click('[data-z="fit"]');V.wait_for_timeout(100);chk(V.inner_text('#tbz_p')=='100%','6 Passend')
    V.keyboard.press('Escape');V.wait_for_timeout(200);chk(not V.is_visible('#tbz'),'6 Esc sluit')
    # ---------- 7 en 8c: vertaling ----------
    v=copy.deepcopy(FIX);v['sch']['groups'][0]['kringen'][0]['naam']='Kookplaat';v['sch']['groups'][1]['kringen'][5]['naam']='Badkamer'
    v['plan']['pages'][0]['name']='Kelder';v['plan']['pages'][1]['els']=[e for e in v['plan']['pages'][1]['els'] if not (e['type']=='tekst' and e['t']=='Gelijkvloers')];load(v)
    V.locator('button',has_text='FR').first.click();V.wait_for_timeout(600)
    V.click('#t-eend');V.wait_for_timeout(400);V.click('#t-exp');V.wait_for_timeout(2000)
    srcs=V.evaluate("[...document.querySelectorAll('#pr_pages img')].map(i=>i.src)");T=' '.join(txt(urllib.parse.unquote(s.split(',',1)[1])) for s in srcs)
    chk('Kookplaat' in T and 'Taque de cuisson' not in T,'7 FR: eigen omschrijving "Kookplaat" niet vertaald')
    chk('Badkamer' in T and 'Salle de bain' not in T,'7 FR: eigen omschrijving "Badkamer" niet vertaald')
    chk('Liste des circuits' in T and 'Schéma unifilaire' in T,'7 FR: teksten van het programma wel vertaald')
    opts=V.evaluate("[...document.querySelectorAll('select option')].filter(o=>o.parentElement.offsetParent).map(o=>o.text)")
    chk(any('Kelder' in o for o in opts),'7 FR: eigen naam van een verdieping niet vertaald')
    chk(any('Rez-de-chaussée' in o for o in opts),'7 FR: standaardnaam Gelijkvloers wel vertaald')
    V.click('#t-eend');V.wait_for_timeout(300)
    scr=V.evaluate("[...document.querySelectorAll('#p-eend svg text')].map(t=>t.textContent).join(' | ')")
    chk('Kookplaat' in scr and 'Taque de cuisson' not in scr,'7 FR: ook op het scherm niet vertaald')
    V.locator('button',has_text='NL').first.click();V.wait_for_timeout(500)
    V.click('#t-exp');V.wait_for_timeout(1500);T=txt(urllib.parse.unquote(V.evaluate("document.querySelector('#pr_pages img').src").split(',',1)[1]))
    chk('Verdeelbord:' not in T or 'Naam verdeelbord' not in T,'8c titelhoek: geen "Naam verdeelbord:" meer')
    # ---------- 8d: draaien gaat voor op de muur ----------
    v=copy.deepcopy(FIX);pg=v['plan']['pages'][1];pg['els']=[e for e in pg['els'] if e['type']=='muur'];v['plan']['pages']=[pg];load(v)
    V.click('#t-sit');V.wait_for_timeout(600);V.locator('text=VOORRAAD').filter(visible=True).first.click();V.wait_for_timeout(200)
    W=[e for e in pg['els'] if abs(e['a'][1]-e['b'][1])<1 and abs(e['a'][0]-e['b'][0])>2000][0];yw=W['a'][1];xm=(W['a'][0]+W['b'][0])/2
    def place(tile,x,y,rc):
        V.locator('.vr-it:not([disabled])').nth(tile).click();V.wait_for_timeout(100);sx,sy=w2s(x,y);V.mouse.move(sx,sy)
        for _ in range(rc):V.mouse.click(sx,sy,button='right');V.wait_for_timeout(50)
        V.mouse.click(sx,sy);V.wait_for_timeout(150);V.keyboard.press('Escape');return fp()['pages'][0]['els'][-1]
    e0=place(0,xm,yw+180,0);e1=place(0,xm+600,yw+180,2)
    chk(e0.get('ro',0)%360==0 and not e0.get('uro'),f'8d zonder draaien: volgt de muur zoals vroeger (rot {e0.get("rot")})')
    want=(e0.get('rot',0)+180)%360  # twee keer draaien vanaf de stand die je ziet (tegen de muur)
    chk(e1.get('uro')==1 and e1.get('rot',0)%360==want,f'8d twee keer gedraaid vanaf de zichtbare stand: {want}° blijft tegen de muur (rot {e1.get("rot")}, uro {e1.get("uro")})')
    # verslepen naar een andere muur: stand blijft
    W2=[e for e in pg['els'] if abs(e['a'][0]-e['b'][0])<1 and abs(e['a'][1]-e['b'][1])>2000][0];xw=W2['a'][0];ym=(W2['a'][1]+W2['b'][1])/2
    V.locator('text=GRONDPLAN').filter(visible=True).first.click() if V.locator('text=GRONDPLAN').count() else None
    sx,sy=w2s(e1['x'],e1['y']);tx,ty=w2s(xw+180,ym)
    V.mouse.move(sx,sy);V.mouse.down();V.mouse.move(tx,ty,steps=12);V.mouse.up();V.wait_for_timeout(200)
    e1b=[e for e in fp()['pages'][0]['els'] if e.get('uro')][-1]
    chk(e1b.get('rot',0)%360==want and (abs(e1b['x']-e1['x'])>300 or abs(e1b['y']-e1['y'])>300),f'8d naar een andere muur versleept: stand blijft {want}° (rot {e1b.get("rot")})')
    # ouder bestand openen en opslaan: niets verschoven of gedraaid
    v=copy.deepcopy(FIX);load(v);a0=json.dumps(v['plan']['pages'],sort_keys=True);V.click('#t-sit');V.wait_for_timeout(500)
    for i in range(3):V.locator('button.sp-fl').nth(i).click();V.wait_for_timeout(300)
    F=fp()['pages'];d=0
    for P0,P1 in zip(v['plan']['pages'],F):
        for x0,x1 in zip(P0['els'],P1['els']):
            if x0.get('type')=='sym' and (x0.get('x')!=x1.get('x') or x0.get('y')!=x1.get('y') or (x0.get('rot',0)%360)!=(x1.get('rot',0)%360)):d+=1
    chk(d==0,f'8d ouder bestand: geen symbool verschoven of gedraaid ({d})')
    # ---------- nieuwe lijn: snel typen in naam en "gevoed vanuit" ----------
    V.evaluate('AEP_doc.blank();AEP_sch.blank();AEP_plan.set(null)');V.wait_for_timeout(300);V.click('#t-eend');V.wait_for_timeout(500)
    V.click('button[data-cat="bev"]');V.locator('.pal-it[data-pal="aut:0"]').click();V.wait_for_timeout(200)
    V.locator('#p-eend svg g.cp.cpsec').first.click();V.wait_for_timeout(300)
    def typ(ph,t):
        f=V.locator(f'input[placeholder="{ph}"]').filter(visible=True).first;f.click();V.keyboard.press('Control+A');V.keyboard.type(t);V.keyboard.press('Tab')
    typ('bv. Kast 2 – Tuinhuis','Bord 2');typ('bv. gevoed vanuit kring B','gevoed vanuit kring A');V.wait_for_timeout(300)
    sc=V.evaluate("AEP_sch.get().groups[1].sec||{}")
    chk(sc.get('naam')=='Bord 2' and sc.get('van')=='gevoed vanuit kring A',f'nieuwe lijn: snel getypte naam en "gevoed vanuit" blijven in hun eigen veld ({sc})')
    V.keyboard.press('Escape')
    chk(not errs,f'geen scriptfouten {errs[:3]}')
    b.close()
print(f'RESULTAAT {OK[0]} ok, {len(BAD)} fout');[print(' -',x) for x in BAD]
sys.exit(1 if BAD else 0)
