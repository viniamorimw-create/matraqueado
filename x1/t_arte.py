import asyncio, json
from playwright.async_api import async_playwright
FASE=10
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":740});pg=await ctx.new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1200)
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":FASE,"estado":"duelo","duelo":{"res":None},"mald":None})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1500)
        await pg.screenshot(path="a10_neutro.png",clip={"x":0,"y":0,"width":390,"height":240})
        # ganha a primeira rodada com tudo 6 -> ele fica tenso/bravo e a bomba estoura nele
        await pg.evaluate("()=>{window._r=Math.random;Math.random=()=>0.99}")
        await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{Math.random=window._r}")
        await pg.evaluate("()=>{const bs=[...document.getElementById('x1').shadowRoot.querySelectorAll('#cartela [data-c]')];let m=bs[0],v=-1;for(const x of bs){const n=parseInt(x.querySelector('b').textContent)||0;if(n>v){v=n;m=x}}m.click()}")
        await pg.wait_for_timeout(2200);await pg.screenshot(path="a10_vez_dele.png",clip={"x":0,"y":0,"width":390,"height":240})
        await pg.wait_for_function(f"()=>!{SR}.getElementById('tela').hidden",timeout=30000);await pg.wait_for_timeout(300)
        await pg.evaluate(f"()=>{{{SR}.getElementById('tela').hidden=true}}");await pg.wait_for_timeout(1800)
        await pg.screenshot(path="a10_morto.png",clip={"x":0,"y":0,"width":390,"height":240})
        await b.close()
    print("ERROS",er)
asyncio.run(main())
