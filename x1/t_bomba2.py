import asyncio, json, sys
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
MELHOR=("() => { const bs = Array.from(document.getElementById('x1').shadowRoot.querySelectorAll('#cartela [data-c]')); "
        "let m = bs[0], v = -1; for (const b of bs) { const n = parseInt(b.querySelector('b').textContent) || 0; if (n > v) { v = n; m = b; } } m.click(); }")
async def duelo(pg,fase,sorte):
    d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":fase,"estado":"duelo","duelo":{"res":None},"mald":None})
    await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
    await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(700)
    log=[]
    for rod in range(12):
        await pg.wait_for_function(f"()=>{{const r={SR};return !r.getElementById('btn-rolar').disabled||!r.getElementById('tela').hidden}}",timeout=40000)
        pl=await pg.evaluate(f"()=>{SR}.getElementById('placas').innerText.replace(/\\n+/g,' ')")
        if rod:log.append(pl)
        if await pg.evaluate(f"()=>!{SR}.getElementById('tela').hidden"):break
        await pg.evaluate("()=>{Math.random=window._r||Math.random}")
        await pg.evaluate("()=>{window._r=window._r||Math.random;let k=0;Math.random=()=>(k++%5<3)?0.99:window._r()}")
        await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{Math.random=window._r}")
        await pg.evaluate(MELHOR)
        await pg.evaluate("()=>{let k=0;const v=[0.05,0.2,0.4,0.6,0.9];Math.random=()=>v[k++%5]}")
    fimt=await pg.evaluate(f"()=>{SR}.getElementById('cx').innerText.replace(/\\n+/g,' | ')")
    return log,fimt
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":740});pg=await ctx.new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1200)
        # meus dados: todos 5 (Quina 25 / depois outras casas) -> fico na frente sem General de boca
        for fase,sorte in [(4,0),(8,0),(10,0)]:
            log,fimt=await duelo(pg,fase,sorte)
            print("FASE",fase)
            for l in log:print("   ",l)
            print("   FIM:",fimt)
        await b.close()
    print("ERROS",er)
asyncio.run(main())
