import asyncio, json
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
MELHOR=("() => { const bs = Array.from(document.getElementById('x1').shadowRoot.querySelectorAll('#cartela [data-c]')); "
        "let m = bs[0], v = -1; for (const b of bs) { const n = parseInt(b.querySelector('b').textContent) || 0; if (n > v) { v = n; m = b; } } m.click(); }")
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(600)
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":5,"estado":"duelo","duelo":{"res":None},"mald":None,"k":0})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(700)
        shot=False
        for rod in range(8):
            await pg.wait_for_function(f"()=>{{const r={SR};return !r.getElementById('btn-rolar').disabled||!r.getElementById('tela').hidden}}",timeout=60000)
            if await pg.evaluate(f"()=>!{SR}.getElementById('tela').hidden"):break
            await pg.evaluate("()=>{window._r=window._r||Math.random;let k=0;const v=[0.05,0.2,0.4,0.6,0.9];Math.random=()=>v[k++%5]}")
            for k in range(3):
                await pg.evaluate(f"()=>{{const b={SR}.getElementById('btn-rolar');if(!b.disabled)b.click()}}");await pg.wait_for_timeout(700)
            await pg.evaluate(MELHOR);await pg.evaluate("()=>{let k=0;const v=[0.05,0.2,0.4,0.6,0.9];Math.random=()=>v[k++%5]}");await pg.wait_for_timeout(500)
            st=await pg.evaluate(f"()=>{{const r={SR};return r.getElementById('placas').innerText.replace(/\\n/g,' ')+' | linhas eu: '+r.querySelectorAll('#cartela svg.velha line').length}}")
            print("rodada",rod+1,st)
            if not shot and "linhas eu: 0" not in st: shot=True;await pg.screenshot(path="dv_linha.png")
        await pg.wait_for_function(f"()=>!{SR}.getElementById('tela').hidden",timeout=90000)
        fim=await pg.evaluate(f"()=>{SR}.getElementById('cx').innerText.replace(/\\n+/g,' | ')");print("FIM:",fim)
        # ver a cartela do rival antes de sair
        await pg.evaluate(f"()=>{SR}.querySelector('#cx button').click()");await pg.wait_for_timeout(800)
        if await pg.is_visible("#slot"):
            print("SLOT:",await pg.inner_text("#sl-sub"))
            await pg.click("#sl-girar");await pg.wait_for_timeout(3500);await pg.click("#sl-res [data-op='0']");await pg.wait_for_timeout(300);await pg.click("#sl-ok");await pg.wait_for_timeout(600)
            print("PAINEL:",(await pg.inner_text("#painel-col")).replace("\n"," | ")[:250])
            await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(500)
            print("PLACAS:",(await pg.inner_text("#placas")).replace("\n"," "))
        elif await pg.is_visible("#painel"): print("PAINEL:",(await pg.inner_text("#painel-col")).replace("\n"," | ")[:250])
        await b.close()
    print("ERROS",er)
asyncio.run(main())
