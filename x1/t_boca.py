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
        await pg.click("#tst-bt");await pg.click("#tst [data-bn='nb3']");await pg.click("#tst [data-dd='33322']");await pg.wait_for_timeout(200)
        print("tst aberto?",await pg.is_visible("#tst"));await pg.click("#btn-rolar");await pg.wait_for_timeout(2500);print("dados:",await pg.evaluate("()=>[...document.querySelectorAll('#dados .dado')].map(d=>d.getAttribute('aria-label')).join('; ')"))
        print((await pg.inner_text("#tabela")).replace("\n"," "))
        await b.close()
    print("ERROS",er)
asyncio.run(main())
