import os
HERE = os.path.dirname(os.path.abspath(__file__))
import asyncio,json
from playwright.async_api import async_playwright
U='file://'+os.path.normpath(os.path.join(HERE, '..', 'index.html'))
OUT=os.path.join(HERE, 'shots') + '/'
os.makedirs(OUT, exist_ok=True)
DSF=1.5
meta={}
async def boxes(pg,sels):
    out=[]
    for s in sels:
        try:
            b=await pg.locator(s).first.bounding_box()
            if b: out.append([b['x'],b['y'],b['width'],b['height']])
            else: out.append(None)
        except Exception as e: out.append(None)
    return out
CROP={'welcome':'.sheet.one','look':'#drawer','help':'#drawer'}
async def shot(pg,name,sels,full=False,clip=None):
    await pg.wait_for_timeout(250)
    if name in ('camps','sales','prods','rules','links','integ','ajustes'): await pg.evaluate('window.scrollTo(0,0)');await pg.wait_for_timeout(100)
    bx=await boxes(pg,sels)
    cs=CROP.get(name,'.sheet.wiz' if name.startswith('wiz') else None)
    cb=(await boxes(pg,[cs]))[0] if cs else None
    vp=pg.viewport_size
    await pg.screenshot(path=OUT+name+'.png',full_page=full,clip=clip)
    meta[name]={'boxes':bx,'dsf':DSF,'crop':cb}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None,args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':1440,'height':860},device_scale_factor=DSF,color_scheme='light')
    pg=await ctx.new_page()
    await pg.goto(U);await pg.wait_for_timeout(700)
    await shot(pg,'welcome',['[data-wmode=simples]','#welcomeSw','[data-wtheme=auto]','[data-wfont="1"]','#wGo'])
    await pg.click('#wGo');await pg.wait_for_timeout(300)
    await pg.fill('#w_prodName','Curso Bolos no Pote');await pg.click('#w_next')
    await shot(pg,'wiz1',['#wizRail ol','#w_prodName','#e_w_price','[data-wplat=Hotmart]','#w_next'])
    await pg.fill('#w_price','97,90');await pg.click('[data-wplat=Hotmart]');await pg.wait_for_timeout(100)
    await shot(pg,'wiz1ok',['#calcBox'])
    await pg.click('#w_next');await pg.click('[data-wreg=simples]');await pg.fill('#w_cost','5')
    await shot(pg,'wiz2',['[data-wreg=simples]','#w_cost','#calcBox'])
    await pg.click('#w_next');await pg.wait_for_timeout(100)
    await shot(pg,'wiz3',['[data-copy=w_url]','#wizBody .steps','#w_pasted','#hookTest'])
    await pg.click('#w_pasted');await pg.click('#w_test');await pg.wait_for_timeout(1900)
    await shot(pg,'wiz3ok',['#hookTest'])
    await pg.click('#w_next');await pg.click('#w_suggest');await pg.fill('#w_bud','60');await pg.fill('#w_page','https://meusite.com.br/bolos');await pg.wait_for_timeout(100)
    await shot(pg,'wiz4',['#w_campName','#w_suggest','#w_bud','#w_page','#calcBox'])
    await pg.click('#w_next');await pg.fill('#w_check','?utm_source=FB&utm_campaign=campaign.name')
    await pg.locator('#w_check').scroll_into_view_if_needed()
    await shot(pg,'wiz5err',['[data-copy=w_params]','#wizBody .mock','#w_check','#e_w_check'])
    t=await pg.inner_text('#w_params');await pg.fill('#w_check',t)
    await shot(pg,'wiz5ok',['#e_w_check'])
    await pg.click('#w_next');await pg.click('[data-wpage=wp]');await pg.evaluate("document.querySelector('#wizBody').scrollTop=0")
    await shot(pg,'wiz6',['[data-copy=w_script]','[data-wpage=wp]','#w_testlink'])
    await pg.click('#w_later');await pg.wait_for_timeout(100)
    await shot(pg,'wiz7',['[data-wsw=r1on]','#w_r1v','[data-wsw=r2on]'])
    await pg.click('#w_next');await pg.wait_for_timeout(1000)
    await shot(pg,'wiz8',['.donecheck','#wizBody .sumlist','#w_another','#w_next'])
    await pg.click('#w_next');await pg.wait_for_timeout(600)
    await pg.evaluate("document.querySelectorAll('.toast').forEach(t=>t.remove())")
    await shot(pg,'home_simple',['#headline','[data-mode=simples]','#wizBtn','#lookBtn','#simpleTop .todo .it','#simpleTop [data-act]','#fab'])
    await pg.evaluate("window.scrollTo(0,document.querySelector('#kpis').getBoundingClientRect().top+scrollY-20)")
    await shot(pg,'kpis_simple',['#kpis .kpi','#kpis .term'])
    await pg.click('#kpis .term >> nth=2');await pg.wait_for_timeout(100)
    await shot(pg,'term_pop',['#pop'])
    await pg.mouse.click(5,5)
    await pg.evaluate("window.scrollTo(0,0)")
    await pg.click('[data-mode=avancado]');await pg.wait_for_timeout(300);await pg.evaluate("document.querySelectorAll('.toast').forEach(t=>t.remove())")
    await shot(pg,'home_adv',['.filters','#kpis','#mainPanel'])
    await pg.evaluate("window.scrollTo(0,document.querySelector('#mainPanel').getBoundingClientRect().top+scrollY-20)")
    await pg.hover('#mainSvg',position={'x':300,'y':150})
    await shot(pg,'chart',['#mainPanel','#tip','#goalPanel','#waCopy'])
    await pg.evaluate("window.scrollTo(0,document.querySelector('#topPanel').getBoundingClientRect().top+scrollY-20)")
    await shot(pg,'where',['#topPanel','#costPanel'])
    await pg.goto(U+'#campanhas');await pg.wait_for_timeout(300)
    await shot(pg,'camps',['[data-lvl=c]','#cSearch','#cTable .sw','#cTable .bud','#cTable .sem','#cTable [data-dup]'])
    await pg.goto(U+'#vendas');await pg.wait_for_timeout(300)
    await shot(pg,'sales',['#sSeg','#sSearch','#sCopy','#sTable .pill'])
    await pg.goto(U+'#produtos');await pg.wait_for_timeout(300)
    await shot(pg,'prods',['#pTable tbody tr'])
    await pg.goto(U+'#regras');await pg.wait_for_timeout(300)
    await shot(pg,'rules',['#rules .rule','#rules .rule [data-rk=on]','#ruleRun','#ruleAdd'])
    await pg.goto(U+'#links');await pg.wait_for_timeout(300)
    await shot(pg,'links',['[data-src=meta]','[data-copy=uParams]','[data-copy=uScript]'])
    await pg.goto(U+'#integracoes');await pg.wait_for_timeout(300)
    await shot(pg,'integ',['#integ .panel','#integ .urlin','#integ [data-test]'])
    await pg.evaluate("document.querySelector('#addPlat').scrollIntoView()")
    await shot(pg,'addplat',['#pName','#pUrl','#pFee','#platForm .btn'])
    await pg.goto(U+'#ajustes');await pg.wait_for_timeout(300)
    await shot(pg,'ajustes',['#sTax','#prodCosts','#opCosts','#dashForm'])
    await pg.goto(U+'#resumo');await pg.wait_for_timeout(300);await pg.click('[data-mode=simples]');await pg.wait_for_timeout(200)
    await pg.evaluate("document.querySelectorAll('.toast').forEach(t=>t.remove())")
    await pg.click('#lookBtn');await pg.wait_for_timeout(200)
    await shot(pg,'look',['[data-font="1.3"]','[data-theme-opt=dark]','[data-acc=petroleo]','#drawerBody [data-tg=contrast]'])
    await pg.click('[data-acc=vinho]');await pg.click('[data-theme-opt=dark]');await pg.click('#drawerX');await pg.wait_for_timeout(200)
    await shot(pg,'dark_vinho',[])
    await pg.click('#drawerX') if await pg.is_visible('#drawer.on') else None
    await pg.click('[data-uireset]') if False else None
    await pg.evaluate("localStorage.setItem('x','1')")
    await pg.click('#lookBtn');await pg.click('[data-uireset]');await pg.click('#drawerX')
    await pg.click('#fab');await pg.wait_for_timeout(200)
    await shot(pg,'help',['#drawerBody ol','#drawerBody .btn'])
    m=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    mp=await m.new_page();await mp.goto(U);await mp.wait_for_timeout(300);await mp.click('#wSkip');await mp.wait_for_timeout(300)
    await mp.screenshot(path=OUT+'mobile.png');meta['mobile']={'boxes':[],'dsf':2}
    json.dump(meta,open(OUT+'meta.json','w'))
    await b.close()
asyncio.run(main())
