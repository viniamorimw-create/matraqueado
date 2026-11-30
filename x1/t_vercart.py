import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":360,"height":660},device_scale_factor=2)).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(500)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
        await pg.screenshot(path="v1.png")
        await pg.evaluate(f"()=>{SR}.getElementById('btn-vercart').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path="v2.png")
        await b.close()
    print("ERROS",er)
asyncio.run(main())
