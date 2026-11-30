import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":360,"height":660})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        for f in ['1','3']:
            await pg.click("#tst-bt");await pg.click(f"#tst [data-fase='{f}']");await pg.wait_for_timeout(400)
            print("fase",f,"painel:",(await pg.inner_text("#painel-col")).replace("\n"," | "))
            await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(400)
            print("   faixa:",await pg.evaluate("()=>{const f=document.querySelector('.faixa');return f?f.innerText.replace(/\\n/g,' | '):'-'}"))
            await pg.wait_for_timeout(2500)
        await b.close()
    print("ERROS",er)
asyncio.run(main())
