import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":360,"height":660},device_scale_factor=2)).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='1']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>document.querySelector('#btn-rolar').click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>document.querySelectorAll('#dados .dado').forEach((d,i)=>{if(i!==2)d.click()})");await pg.wait_for_timeout(400)
        await pg.screenshot(path="tela_meta.png")
        print("meta: cartela termina em",await pg.evaluate("()=>Math.round(document.querySelector('#tabela').getBoundingClientRect().bottom)"),"de",await pg.evaluate("innerHeight"))
        print("dados x",await pg.evaluate("()=>[...document.querySelectorAll('#dados .dado')].map(d=>{const r=d.getBoundingClientRect();return Math.round(r.x+r.width/2)}).join(',')"),"| fica x",await pg.evaluate("()=>[...document.querySelectorAll('#etiquetas > *')].map(d=>{const r=d.getBoundingClientRect();return Math.round(r.x+r.width/2)}).join(',')"))
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
        await pg.evaluate(f"()=>{SR}.getElementById('btn-rolar').click()");await pg.wait_for_timeout(1300)
        await pg.evaluate(f"()=>{SR}.querySelectorAll('#dados .dado').forEach((d,i)=>{{if(i!==2)d.click()}})");await pg.wait_for_timeout(400)
        await pg.screenshot(path="tela_duelo.png")
        await b.close()
    print("ERROS",er)
asyncio.run(main())
