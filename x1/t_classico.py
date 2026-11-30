import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-comecar")
        await pg.wait_for_timeout(400)
        for r in range(10):
            for k in range(3):
                if await pg.is_enabled("#btn-rolar"):await pg.click("#btn-rolar");await pg.wait_for_timeout(600)
            await pg.evaluate("()=>{const c=document.querySelector('#tabela .casa.pode');if(c)c.click()}");await pg.wait_for_timeout(1200)
        print(await pg.inner_text("#tabela"));print("velha no clássico:",await pg.evaluate("()=>document.querySelectorAll('#tabela svg.velha').length"),"| total:",await pg.inner_text("#tot-b"))
        await b.close()
    print("ERROS",er)
asyncio.run(main())
