"""Punt 4, 5, 12 als eindgebruiker: vermogenschakelaar op de vier plaatsen (wisselknoppen), oogjes bij Vóór dit bord,
kortsluitvermogen bij differentieel en automaat in de voeding; opslaan en opnieuw openen."""
import json,sys,os,re,html,urllib.parse,copy
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1]);OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(os.environ.get('TMPDIR','/tmp'),'vs');bad=0
def ok(c,m):
    global bad
    print(('OK   ' if c else 'FOUT ')+m,flush=True);bad+=not c
def txt(svg):return [html.unescape(re.sub('<[^>]+>','',m)) for m in re.findall(r'<text[^>]*>(.*?)</text>',svg,re.S)]
v=json.load(open(os.path.join(HERE,'compat-fixtures','lindenlaan.vsx')));v['plan']=None
G=v['sch']['groups'];G[0]['kringen'][2]['pre']=[{'type':'aut','bev':{'polen':4,'curve':'C','In':32,'icn':3000}}]
G[0]['pre']=[{'type':'aut','bev':{'polen':4,'curve':'C','In':63,'icn':6000}}]
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1600,'height':1000});ctx.add_init_script('try{localStorage.setItem("aep_brw","1")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.on('dialog',lambda d:d.accept());V.goto('file://'+APP);V.wait_for_timeout(1200)
    load=lambda x:V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(p.plan||null);AEP_print.set(p.print||null)}',x)
    load(v);V.click('#t-eend');V.wait_for_timeout(600)
    def scr():return ' | '.join(V.evaluate("[...document.querySelectorAll('#p-eend svg text')].map(t=>t.textContent)"))
    def selc(s):V.locator(f'[data-sel="{s}"]').first.click(force=True);V.wait_for_timeout(300)
    def kind(k):V.click(f'#props [data-a="kind:{k}"]');V.wait_for_timeout(300)
    def setf(sel_,val):
        e=V.locator('#props '+sel_).first;e.fill(val);e.dispatch_event('change');V.wait_for_timeout(300)
    def eye(key):V.click(f'#props [data-a="hide:{key}"]');V.wait_for_timeout(300)
    # kring A
    selc('k:0:0');btns=V.evaluate("[...document.querySelectorAll('#props .kindsw button')].map(b=>b.textContent)")
    ok(btns==['Automaat','Differentieel','Diff.-automaat','Vermogenschakelaar'],'kring: vier wisselknoppen '+str(btns))
    kind('vs');setf('[data-f="bev.In"]','250');setf('[data-irf="k"]','200');setf('[data-f="bev.icn"]','25000');setf('[data-f="bev.polen"]','4') if False else None
    V.select_option('#props [data-f="bev.polen"]','4');V.wait_for_timeout(300)
    t=scr();ok('4P - 250A | Ir 200A 25kA' in t,'kring A toont "4P - 250A" en "Ir 200A 25kA" (twee regels)')
    h=V.inner_text('#props h3');ok('Vermogenschakelaar' in V.inner_text('#props'),'eigenschappen: titel Vermogenschakelaar')
    eye('ir');ok('4P - 250A | 25kA' in scr(),'oogje Ir verbergt Ir');eye('ir')
    eye('vicn');ok('4P - 250A | Ir 200A' in scr() and '25kA' not in scr(),'oogje onderbrekingsvermogen');eye('vicn')
    V.keyboard.press('Control+z');V.wait_for_timeout(300);V.keyboard.press('Control+z');V.wait_for_timeout(300)
    # terug naar automaat behoudt polen en stroom
    selc('k:0:0');kind('aut');s=V.evaluate('()=>AEP_sch.get().groups[0].kringen[0].bev');ok(s['In']==250 and s['polen']==4 and 'vs' not in s and 'ir' not in s,'terug naar automaat: polen/stroom blijven, Ir weg '+json.dumps(s))
    kind('vs');kind('dif');s=V.evaluate('()=>AEP_sch.get().groups[0].kringen[0]');ok(s.get('prot')=='dif' and not s['bev'].get('vs'),'vermogenschakelaar → differentieel')
    kind('vs');s=V.evaluate('()=>AEP_sch.get().groups[0].kringen[0]');ok(not s.get('prot') and s['bev'].get('vs'),'differentieel → vermogenschakelaar')
    n0=V.evaluate('()=>AEP_sch.get().groups[0].kringen[0].bev.vs');V.keyboard.press('Control+z');V.wait_for_timeout(300)
    ok(V.evaluate('()=>AEP_sch.get().groups[0].kringen[0].prot')=='dif','één keer Ctrl+Z zet de omzetting terug')
    selc('k:0:0');kind('vs');setf('[data-irf="k"]','12x');ok(V.evaluate('()=>AEP_sch.get().groups[0].kringen[0].bev.ir') is None,'ongeldige Ir wordt geweigerd')
    # hoofdbeveiliging (groep 0)
    selc('g:0');kind('vs');t=scr();g=V.evaluate('()=>AEP_sch.get().groups[0]');ok(g.get('mk')=='aut' and g['bev'].get('vs'),'hoofdbord: hoofdbeveiliging wordt vermogenschakelaar')
    setf('[data-f="gbev.In"]','400');setf('[data-irf="g"]','320');ok('400A Ir 320A' in scr(),'hoofdbord toont 400A Ir 320A')
    # onderverdeling (groep 1: differentieel 30 mA)
    selc('g:1');kind('vs');g=V.evaluate('()=>AEP_sch.get().groups[1]');ok(g.get('feed')=='aut' and g['bev'].get('vs'),'onderverdeling wordt vermogenschakelaar met rail')
    kind('dif');g=V.evaluate('()=>AEP_sch.get().groups[1]');ok(g.get('feed')=='dif','onderverdeling terug naar differentieel')
    # kortsluitvermogen bij differentieel onderverdeling: standaard verborgen
    selc('g:1');ok('[data-a="hide:kicn"]' and V.locator('#props [data-a="hide:kicn"]').count()==1,'differentieel: veld kortsluitvermogen met oogje')
    t0=scr();eye('kicn');t1=scr();ok('3000' in t1.split(' | ') and t0.split(' | ').count('3000')<t1.split(' | ').count('3000'),'oogje kortsluitvermogen toont kadertje bij differentieel')
    # toestel in de voeding (pre) van het hoofdbord
    selc('s:0:-1:-1');kind('vs');d=V.evaluate('()=>AEP_sch.get().groups[0].pre[0]');ok(d['bev'].get('vs'),'automaat in de voeding wordt vermogenschakelaar')
    kind('aut');eye('kicn');ok('6000' in scr().split(' | '),'automaat in de voeding: kortsluitvermogen 6000 zichtbaar na oogje')
    # serie bij kring C
    selc('s:0:2:-1');kind('vs');ok(V.evaluate('()=>AEP_sch.get().groups[0].kringen[2].pre[0].bev.vs')==True,'automaat in serie bij kring wordt vermogenschakelaar')
    # vóór dit bord
    selc('g:0');kind('aut');V.click('#props [data-upk="vs"]');V.wait_for_timeout(300)
    u=V.evaluate('()=>AEP_sch.get().groups[0].up');ok(u and u['k']=='aut' and u['bev'].get('vs'),'Vóór dit bord: knop Vermogenschakelaar '+json.dumps(u))
    V.locator('#props [data-up="In"]').fill('630');V.locator('#props [data-up="In"]').dispatch_event('change');V.wait_for_timeout(300)
    ok('630A' in scr(),'Vóór dit bord toont 630A')
    V.click('#props [data-upk="dif"]');V.wait_for_timeout(300);t=scr();ok('Δ300mA type A' in t,'Vóór dit bord: differentieel')
    V.click('#props [data-a="hide:up.typ"]');V.wait_for_timeout(300);t=scr();ok('Δ300mA' in t and 'Δ300mA type A' not in t,'oogje Type bij Vóór dit bord')
    up=lambda:' | '.join(V.evaluate("[...document.querySelectorAll('#p-eend [data-up-box] text')].map(t=>t.textContent)"))
    V.click('#props [data-a="hide:up.mA"]');V.wait_for_timeout(300);ok('Δ300mA' not in up(),'oogje Gevoeligheid bij Vóór dit bord: '+up())
    V.click('#props [data-upk="rcbo"]');V.wait_for_timeout(300);V.click('#props [data-a="hide:up.curve"]');V.wait_for_timeout(300);t=up();ok(re.search(r'\dP - \d+A',t) and 'C ' not in t,t+' oogje Curve bij Vóór dit bord (blijft bij wisselen)')
    u=V.evaluate('()=>AEP_sch.get().groups[0].up');ok(u.get('hide',{}).get('mA') is True and u['hide'].get('curve') is True,'verborgen gegevens blijven bewaard bij wisselen')
    # lijst met kringen: verborgen mA en type -> –
    V.click('#props [data-a="hide:up.mA"]');V.wait_for_timeout(200)
    # opslaan en opnieuw openen
    snap=V.evaluate('()=>JSON.parse(JSON.stringify({doc:AEP_doc.get(),sch:AEP_sch.get(),plan:AEP_plan.get(),print:AEP_print.get(),versie:AEP_fmt.FORMAT}))')
    t_before=scr();load(json.loads(json.dumps(snap)));V.click('#t-proj');V.click('#t-eend');V.wait_for_timeout(600)
    ok(scr()==t_before,'opslaan en opnieuw openen: schema identiek')
    ok(V.evaluate('()=>AEP_sch.get()')==snap['sch'],'opslaan en opnieuw openen: gegevens identiek')
    V.click('#t-exp');V.wait_for_timeout(1500)
    srcs=V.evaluate("[...document.querySelectorAll('#pr_pages img')].map(i=>i.src)");pr=[txt(urllib.parse.unquote(s.split(',',1)[1])) for s in srcs]
    ok(any('4P - 250A | 25kA' in ' | '.join(x) for x in pr),'afdruk: vermogenschakelaar kring A (4P - 250A 25kA)')
    json.dump(snap,open(OUT+'.vsx','w'),ensure_ascii=False)
    for i,s in enumerate(srcs[:1]):open(OUT+f'_p{i+1}.svg','w').write(urllib.parse.unquote(s.split(',',1)[1]))
    print('fouten op de pagina:',errs);bad+=len(errs);b.close()
print('RESULTAAT',bad,'fout')
sys.exit(1 if bad else 0)
