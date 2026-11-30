import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for h in (740,575):
            ctx=await b.new_context(viewport={"width":390,"height":h});pg=await ctx.new_page();pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(500)
            print(h,"primeiro acesso: tutorial aberto =",await pg.is_visible("#tuto"),"| tela inicial atrás =",not await pg.is_hidden("#inicio"))
            for n in range(7):
                await pg.screenshot(path=f"t{h}_{n}.png")
                if n==1:
                    for i in (0,2,4):await pg.click(f"#tuto-demo [data-t='{i}']")
                    await pg.click("#tuto-rola");await pg.wait_for_timeout(100);await pg.click("#tuto-rola");await pg.wait_for_timeout(100)
                    print("   demo:",await pg.inner_text("#tuto-demo .tuto-msg"),"| guardados 6:",await pg.evaluate("()=>tutoDemoChk()") if False else "")
                    await pg.screenshot(path=f"t{h}_1b.png")
                await pg.click("#tuto-prox");await pg.wait_for_timeout(120)
            print("   depois de JOGAR: tutorial fechado =",await pg.is_hidden("#tuto"),"| marca gravada =",await pg.evaluate("()=>localStorage.getItem('matraqueado-tutorial-v1')"))
            await pg.reload();await pg.wait_for_timeout(500)
            print("   segundo acesso: tutorial aberto =",await pg.is_visible("#tuto"))
            await pg.screenshot(path=f"ini{h}.png")
            await pg.click("#ini-tuto");await pg.wait_for_timeout(150);print("   botão Tutorial abre =",await pg.is_visible("#tuto"),await pg.inner_text("#tuto-n"))
            await pg.click("#tuto-prox");await pg.click("#tuto-volta");print("   voltar ->",await pg.inner_text("#tuto-n"))
            await pg.keyboard.press("Escape");print("   Esc fecha =",await pg.is_hidden("#tuto"))
            await pg.click("#ini-cfg");print("   em Configurações o botão some =",not await pg.is_visible("#ini-tuto"));await pg.click("#ini-voltar")
            await pg.click("#ini-comecar");await pg.click("#btn-rolar");await pg.wait_for_timeout(2600);await pg.click("#tabela [data-cat]");await pg.wait_for_timeout(1200)
            await pg.click("#btn-sair");await pg.click("#ini-survival");await pg.wait_for_timeout(200);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1500)
            await pg.click("#btn-rolar");await pg.wait_for_timeout(2600);await pg.click("#tabela [data-cat]");await pg.wait_for_timeout(1200)
            await pg.click("#btn-sair");await pg.click("#ini-x1");await pg.wait_for_timeout(400);await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(900)
            print("   modos ok, x1 lances:",await pg.evaluate("()=>document.getElementById('x1').shadowRoot.getElementById('tent').textContent"))
            await ctx.close()
        await b.close()
    print("ERROS:",er)
asyncio.run(main())
