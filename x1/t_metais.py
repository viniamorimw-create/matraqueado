import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for k in range(4):
            pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
            await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
            await pg.click("#tst-bt");await pg.click("#tst [data-fase='4']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
            for j in range(k):
                await pg.click("#tst-bt");await pg.click("#tst [data-ac='pts']");await pg.wait_for_timeout(150)
            pl=(await pg.inner_text("#placas")).replace("\n"," ")
            if k==3: await pg.screenshot(path="mt_placa.png",clip={"x":0,"y":0,"width":390,"height":330})
            await pg.click("#tst-bt");await pg.click("#tst [data-ac='slot']");await pg.wait_for_timeout(900)
            print(k,"|",pl,"|",(await pg.inner_text("#sl-sub")).replace("\n"," "))
            await pg.screenshot(path=f"mt{k}.png");await pg.close()
        await b.close()
    print("ERROS",er)
asyncio.run(main())
