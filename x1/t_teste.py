import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(500)
        await pg.click("#tst-bt");await pg.wait_for_timeout(200);await pg.screenshot(path="tt_painel.png")
        await pg.click("#tst [data-fase='3']");await pg.wait_for_timeout(400)
        print("PAINEL:",(await pg.inner_text("#painel-col")).replace("\n"," | ")[:200]);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
        await pg.click("#tst-bt");await pg.click("#tst [data-bn='lance']");await pg.click("#tst [data-dd='66666']");await pg.wait_for_timeout(200)
        await pg.click("#btn-rolar");await pg.wait_for_timeout(1500)
        print("dados:",await pg.evaluate("()=>[...document.querySelectorAll('#dados .dado')].map(d=>d.querySelectorAll('i.on').length).join('')"),"| placas:",(await pg.inner_text("#placas")).replace("\n"," "))
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(400);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
        await pg.click("#tst-bt");await pg.click("#tst [data-dd='33322']")
        await pg.evaluate(f"()=>{SR}.getElementById('btn-rolar').click()");await pg.wait_for_timeout(1200)
        print("duelo dados:",await pg.evaluate(f"()=>[...{SR}.querySelectorAll('#dados .dado')].map(d=>d.querySelectorAll('i.on').length).join('')"))
        await pg.click("#tst-bt");await pg.click("#tst [data-ac='vence']");await pg.wait_for_timeout(2500)
        print("fim:",await pg.evaluate(f"()=>{SR}.getElementById('cx').innerText.replace(/\\n+/g,' | ')"))
        await b.close()
    print("ERROS",er)
asyncio.run(main())
