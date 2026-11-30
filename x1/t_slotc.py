import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for W in (390,360):
            pg=await (await b.new_context(viewport={"width":W,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
            await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
            await pg.click("#tst-bt");await pg.click("#tst [data-fase='2']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']")
            await pg.click("#tst-bt");await pg.click("#tst [data-ac='slot']");await pg.wait_for_timeout(800)
            r=await pg.evaluate("()=>{const c=document.getElementById('sl-cv').getBoundingClientRect();return [c.left,c.width,innerWidth]}")
            print(W,"lâmpada do meio em x =",round(r[0]+r[1]*71/161,1),"centro da tela =",r[2]/2)
            await pg.screenshot(path=f"slc{W}.png");await pg.close()
        await b.close()
    print("ERROS",er)
asyncio.run(main())
