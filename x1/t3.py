import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for h,n in ((740,"a"),(575,"b"),(860,"c")):
            pg=await b.new_page(viewport={"width":390,"height":h})
            pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(500)
            x=lambda sel: pg.locator("#x1 "+sel)
            await pg.click("#ini-x1");await pg.wait_for_timeout(500)
            await x("#btn-rolar").click();await pg.wait_for_timeout(900);await x("#dados [data-i='1']").click();await pg.wait_for_timeout(900)
            await pg.screenshot(path=f"r_{n}1.png")
            print(h,await pg.evaluate("()=>{const r=document.getElementById('x1').shadowRoot,c=r.getElementById('cena').getBoundingClientRect(),k=r.getElementById('cartela').getBoundingClientRect();return {cena:Math.round(c.height),cartelaFim:Math.round(k.bottom),tela:innerHeight}}"))
            if n=="a":
                await x("#cartela [data-c]").first.click();await pg.wait_for_timeout(2400);await pg.screenshot(path="r_a2.png")
                await x("#btn-sair").click();await pg.click("#ini-comecar");await pg.click("#btn-rolar");await pg.wait_for_timeout(2600);await pg.screenshot(path="r_a3.png")
            await pg.close()
        await b.close()
    print("ERROS:",er)
asyncio.run(main())
