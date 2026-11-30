import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[];logs=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(500)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='3']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
        await pg.click("#tst-bt");await pg.click("#tst [data-bn='lance']");await pg.click("#tst [data-dd='66666']");print("prox:",await pg.evaluate("()=>JSON.stringify(window.TESTE_PROX)"))
        await pg.click("#btn-rolar");await pg.wait_for_timeout(2000)
        print("prox depois:",await pg.evaluate("()=>JSON.stringify(window.TESTE_PROX)"))
        print("cartela:",(await pg.inner_text("#tabela")).replace("\n"," "))
        print("dados:",await pg.evaluate("()=>[...document.querySelectorAll('#dados .dado')].map(d=>d.getAttribute('aria-label')).join('; ')"))
        await b.close()
    print("ERROS",er)
asyncio.run(main())
