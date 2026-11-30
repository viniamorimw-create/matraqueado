import asyncio
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html?teste");await pg.wait_for_timeout(400)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='1']");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(300)
        for dd in ["33322","44441"]:
            await pg.evaluate(f"()=>{{window.TESTE_PROX=[{','.join(dd)}]}}");await pg.evaluate("()=>document.querySelector('#btn-rolar').click()");await pg.wait_for_timeout(1500)
            print("noitada",dd,"→",(await pg.inner_text("#tabela")).replace("\n"," ")[:200])
            await pg.evaluate("()=>document.querySelector('#btn-rolar').click()");await pg.wait_for_timeout(1500)
        await pg.click("#tst-bt");await pg.click("#tst [data-fase='5']");await pg.wait_for_timeout(400);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(3500)
        await pg.evaluate("()=>{window.TESTE_PROX=[3,3,3,2,2]}");await pg.evaluate(f"()=>{SR}.getElementById('btn-rolar').click()");await pg.wait_for_timeout(1200)
        print("duelo full:",await pg.evaluate(f"()=>{SR}.getElementById('cartela').innerText.replace(/\\n/g,' ')"))
        await pg.evaluate("()=>{window.TESTE_PROX=[4,4,4,4,1]}");await pg.evaluate(f"()=>{{const r={SR};r.querySelectorAll('#dados .dado').forEach(d=>{{if(d.classList.contains('guardado'))d.click()}});r.getElementById('btn-rolar').click()}}");await pg.wait_for_timeout(1200)
        print("duelo quadrada (não de boca):",await pg.evaluate(f"()=>{SR}.getElementById('cartela').innerText.replace(/\\n/g,' ')"))
        await b.close()
    print("ERROS",er)
asyncio.run(main())
