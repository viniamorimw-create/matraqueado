import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for H in (740,640):
            pg=await (await b.new_context(viewport={"width":375,"height":H})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
            await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
            await pg.click("#tst-bt");await pg.click("#tst [data-fase='2']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"ly_meta{H}.png")
            print(H,"meta: fundo da cartela",await pg.evaluate("()=>Math.round(document.querySelector('#tabela').getBoundingClientRect().bottom)"))
            await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
            await pg.screenshot(path=f"ly_duelo{H}.png")
            print(H,"duelo: fundo do total",await pg.evaluate(f"()=>Math.round({SR}.querySelector('.total').getBoundingClientRect().bottom)"))
            await pg.close()
        await b.close()
    print("ERROS",er)
asyncio.run(main())
