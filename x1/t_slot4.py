import asyncio, sys
from playwright.async_api import async_playwright
H=int(sys.argv[1])
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":H});pg=await ctx.new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1300)
        n=0
        for passo in range(60):
            if await pg.is_visible("#painel"):
                await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(900);continue
            if await pg.is_visible("#slot"):
                n+=1
                await pg.screenshot(path=f"mq_antes_{H}.png") if n==1 else None
                await pg.click("#sl-girar");await pg.wait_for_timeout(180);await pg.screenshot(path=f"mq_puxa_{H}.png") if n==1 else None
                await pg.wait_for_timeout(700);await pg.screenshot(path=f"mq_gira_{H}.png") if n==1 else None
                await pg.wait_for_selector("#sl-res [data-op]",state="visible",timeout=20000);await pg.wait_for_timeout(400)
                if n==1:
                    await pg.screenshot(path=f"mq_res_{H}.png")
                if n==3:
                    st=await pg.evaluate("()=>{const s=document.getElementById('slot');return {opcoes:document.querySelectorAll('#sl-res [data-op]').length,sobra:s.scrollHeight-s.clientHeight,seta:!document.getElementById('sl-seta').hidden}}")
                    print(H,"fase 3:",st);await pg.screenshot(path=f"s4_{H}.png")
                    await pg.set_viewport_size({"width":390,"height":520});await pg.wait_for_timeout(400)
                    st=await pg.evaluate("()=>{const s=document.getElementById('slot');return {sobra:s.scrollHeight-s.clientHeight,seta:!document.getElementById('sl-seta').hidden}}")
                    print("   tela reduzida para 520:",st);await pg.screenshot(path="s4_520.png")
                    if st["seta"]:
                        await pg.click("#sl-seta");await pg.wait_for_timeout(800)
                        print("   depois da seta: seta visível =",await pg.is_visible("#sl-seta"))
                    break
                await pg.click("#sl-res [data-op] >> nth=0");await pg.wait_for_timeout(400);await pg.click("#sl-ok");await pg.wait_for_timeout(1300);continue
            await pg.evaluate("()=>{window._r=window._r||Math.random;Math.random=()=>0.99}")
            await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)
            await pg.evaluate("()=>{Math.random=window._r}")
            await pg.evaluate("()=>{const bs=[...document.querySelectorAll('#tabela [data-cat]')];let m=bs[0],v=-1;for(const x of bs){const n=parseInt((x.querySelector('b')||{}).textContent)||0;if(n>v){v=n;m=x}}m.click()}")
            await pg.wait_for_timeout(1500)
        await b.close()
    print("ERROS",er)
asyncio.run(main())
