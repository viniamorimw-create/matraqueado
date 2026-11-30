import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='2']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(600)
        for k in range(4):
            r=await pg.evaluate("()=>{const e=document.querySelector('.placa.fase').getBoundingClientRect();return [e.x,e.y,e.width,e.height]}")
            await pg.screenshot(path=f"tr{k}.png",clip={"x":0,"y":r[1]-6,"width":390,"height":r[3]+12})
            await pg.click("#tst-bt");await pg.click("#tst [data-ac='pts']");await pg.wait_for_timeout(1500)
        await b.close()
    print("ERROS",er)
asyncio.run(main())
