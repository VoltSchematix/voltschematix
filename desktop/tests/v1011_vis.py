"""Punt 6: elk vinkje van Tonen op titelhoek, uitgevinkt = nergens (voorbeeld Document, schema op scherm, afdruk)."""
import json,sys,os,re,html,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
APP=os.path.abspath(sys.argv[1]);FIX=os.path.join(HERE,'compat-fixtures','lindenlaan.vsx')
VAL={'k_naam':'Klantnaamx','k_ond':'BE0111111111','k_straat':'Kstraatx','k_nr':'11','k_pc':'1111','k_gem':'Kgemx','k_tel':'015551234','k_gsm':'0471111111','k_mail':'klant@x.be',
 'n_firma':'Firmax','n_contact':'Contactx','n_straat':'Nstraatx','n_nr':'22','n_pc':'2222','n_gem':'Ngemx','n_ond':'BE0222222222','n_tel':'026667890','n_gsm':'0472222222','n_mail':'inst@x.be',
 'p_ean':'541448999999999999','c_naam':'Keurx','c_straat':'Cstraatx','c_tel':'033333333','c_mail':'keur@x.be','p_bord':'Bordx','p_net':'Monofasig 230 V (1P+N)','p_aard_sys':'TN-S','p_datum':'2026-12-02','p_rev':'R7'}
PROBE={'k_naam':'Klantnaamx','k_ond':'BE0111111111','k_adr':'Kstraatx','k_tel':'015551234','k_gsm':'0471111111','k_mail':'klant@x.be','n_firma':'Firmax','n_contact':'Contactx','n_adr':'Nstraatx',
 'n_ond':'BE0222222222','n_tel':'026667890','n_gsm':'0472222222','n_mail':'inst@x.be','i_adr':'Kstraatx','p_ean':'541448999999999999','c_naam':'Keurx','c_adr':'Cstraatx','c_tel':'033333333','c_mail':'keur@x.be',
 'p_datum':'02/12/2026','p_rev':'R7','p_bord':'Bordx','p_net':'230V + N','p_aard_sys':'TN-S'}
def txt(svg):return ' '.join(html.unescape(re.sub('<[^>]+>','',m)) for m in re.findall(r'<text[^>]*>(.*?)</text>',svg,re.S))
res=[];bad=0
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1600,'height':1000})
    ctx.add_init_script('try{localStorage.setItem("aep_brw","1");localStorage.setItem("aep_upd","0")}catch(e){}')
    V=ctx.new_page();errs=[];V.on('pageerror',lambda e:errs.append(str(e)));V.goto('file://'+APP);V.wait_for_timeout(1200)
    v=json.load(open(FIX));v['doc'].update(VAL);v['doc']['same']=True
    V.evaluate('v=>{const p=AEP_fmt.read(v).p;AEP_doc.set(p.doc);AEP_sch.set(p.sch);AEP_plan.set(p.plan||null);AEP_print.set(p.print||null)}',v)
    def views():
        V.click('#t-proj');V.wait_for_timeout(300);cart=V.inner_text('#cart')
        V.click('#t-eend');V.wait_for_timeout(500);eend=V.evaluate("[...document.querySelectorAll('#p-eend svg text')].map(t=>t.textContent).join(' ')")
        V.click('#t-exp');V.wait_for_timeout(1500)
        pr=' '.join(txt(urllib.parse.unquote(s.split(',',1)[1])) for s in V.evaluate("[...document.querySelectorAll('#pr_pages img')].map(i=>i.src)"))
        return cart,eend,pr
    V.click('#t-proj');V.wait_for_timeout(300)
    keys=V.evaluate("[...document.querySelectorAll('#vis input[data-v]')].map(i=>i.dataset.v)")
    for k in keys:
        if not V.is_checked('#v_'+k):V.click('#v_'+k)
    on=views()
    for k in keys:
        if k=='n_logo':continue
        V.click('#t-proj');V.wait_for_timeout(200);V.click('#v_'+k);V.wait_for_timeout(200)
        off=views();pv=PROBE[k]
        r={'k':k,'aan':[n for n,t in zip(('doc','scherm','afdruk'),on) if pv in t],'uit':[n for n,t in zip(('doc','scherm','afdruk'),off) if pv in t]}
        # adres van de installatie volgt het klantadres: alleen fout als het nog ergens staat terwijl beide uit zijn
        if 'afdruk' not in r['aan']:bad+=1;r['FOUT_NIET_AFGEDRUKT']=1
        if [u for u in r['uit'] if not (k=='p_bord' and u=='scherm')] and k not in ('k_adr','i_adr'):bad+=1;r['FOUT']=1
        res.append(r);print(r,flush=True)
        V.click('#t-proj');V.wait_for_timeout(200);V.click('#v_'+k)
    # adres: beide uit
    V.click('#t-proj');V.click('#v_k_adr');V.click('#v_i_adr');off=views()
    r={'k':'k_adr+i_adr','uit':[n for n,t in zip(('doc','scherm','afdruk'),off) if 'Kstraatx' in t]};print(r);bad+=bool(r['uit'])
    print('fouten op de pagina:',errs);b.close()
print('RESULTAAT',len(res),'vinkjes,',bad,'fout')
sys.exit(1 if bad else 0)
