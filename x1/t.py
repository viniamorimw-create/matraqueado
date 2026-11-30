import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for h,n in ((740,"a"),(575,"b")):
            pg=await b.new_page(viewport={"width":390,"height":h},device_scale_factor=2)
            pg.on("pageerror",lambda e:er.append(str(e)))
            await pg.goto("file:///home/claude/x1/Matraqueado-X1-prototipo.html");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"p_{n}0.png")
            await pg.click("#btn-rolar");await pg.wait_for_timeout(900)
            await pg.click("#dados [data-i='0']");await pg.screenshot(path=f"p_{n}1.png")
            await pg.click("#cartela [data-c]");await pg.wait_for_timeout(900);await pg.screenshot(path=f"p_{n}2.png")
            await pg.wait_for_timeout(2300);await pg.screenshot(path=f"p_{n}3.png")
            if n=="a":
                await pg.wait_for_timeout(9000)
                print("após a vez dele:",await pg.evaluate("()=>{const j=X1J.estado();return [j.rod,j.vez,j.eu.tot,j.ele.tot,j.fim]}"))
                await pg.screenshot(path="p_a4.png")
                # força explosão em mim
                await pg.evaluate("()=>{const j=X1J.estado();j.ele.tot=j.eu.tot+70;X1J.desenha();X1J.confere()}")
                await pg.wait_for_timeout(1250);await pg.screenshot(path="p_a5.png")
                await pg.wait_for_timeout(1700);await pg.screenshot(path="p_a6.png")
                print("fim:",await pg.evaluate("()=>X1J.estado().fim"))
                # partida inteira automática para pegar erros: joga sempre a primeira casa
                await pg.click("#de-novo")
                for r in range(8):
                    if await pg.evaluate("()=>!!X1J.estado().fim"):break
                    await pg.click("#btn-rolar");await pg.wait_for_timeout(700)
                    await pg.click("#cartela [data-c]")
                    for _ in range(60):
                        await pg.wait_for_timeout(400)
                        if await pg.evaluate("()=>{const j=X1J.estado();return !!j.fim||(j.vez==='eu'&&!document.getElementById('btn-rolar').disabled)}"):break
                print("partida automática:",await pg.evaluate("()=>{const j=X1J.estado();return [j.rod,j.eu.tot,j.ele.tot,j.fim,Object.keys(j.eu.sc).length,Object.keys(j.ele.sc).length]}"))
            print(h,"altura do documento:",await pg.evaluate("()=>[document.documentElement.scrollHeight,innerHeight,Math.round(document.getElementById('cartela').getBoundingClientRect().bottom)]"))
            await pg.close()
        await b.close()
    print("ERROS:",er)
asyncio.run(main())
