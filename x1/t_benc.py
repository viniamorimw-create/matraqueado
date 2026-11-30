import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','1')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='4']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']")
        await pg.click("#tst-bt");await pg.click("#tst [data-ac='slot']");await pg.wait_for_timeout(700)
        x0=await pg.evaluate("()=>document.getElementById('sl-cv').getBoundingClientRect().x")
        await pg.click("#sl-girar")
        xs=await pg.evaluate("async()=>{const o=[];for(let i=0;i<120;i++){await new Promise(r=>setTimeout(r,40));o.push(Math.round(document.getElementById('sl-cv').getBoundingClientRect().x))}return o}")
        print("canvas x parado:",round(x0),"| durante o giro: min",min(xs),"max",max(xs))
        await pg.wait_for_timeout(1500)
        await pg.click("#tst-bt");await pg.click("#tst [data-bn='lance']");await pg.click("#tst [data-bn='verm']");await pg.click("#tst [data-bn='gor10']");await pg.click("#tst-x")
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
        print("barra:",await pg.evaluate(f"()=>{SR}.getElementById('itens').innerText.replace(/\\n/g,' ')"))
        await pg.evaluate(f"()=>{SR}.querySelector('[data-benc]').click()");await pg.wait_for_timeout(300)
        print("painel:",await pg.evaluate(f"()=>{SR}.getElementById('cx').innerText.replace(/\\n+/g,' | ')"))
        await pg.screenshot(path="benc.png")
        await b.close()
    print("ERROS",er)
asyncio.run(main())
