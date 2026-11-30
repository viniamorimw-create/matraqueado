import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='1']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
        await pg.click("#tst-bt");await pg.click("#tst [data-ac='pts']");await pg.wait_for_timeout(500)
        for r in range(3):
            await pg.click('#btn-rolar');await pg.wait_for_timeout(1500)
            await pg.click('#tabela .casa.pode');await pg.wait_for_timeout(1800)
        await pg.wait_for_timeout(1500)
        print("PAINEL:",(await pg.inner_text("#painel-col")).replace("\n"," | ")[:300])
        await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(600)
        print("FASE 2:",(await pg.inner_text("#painel-col")).replace("\n"," | ")[:250])
        await b.close()
    print("ERROS",er)
asyncio.run(main())
