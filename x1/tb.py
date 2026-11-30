import asyncio
from playwright.async_api import async_playwright
FULL="(()=>{const q=[2/6+.01,2/6+.01,2/6+.01,4/6+.01,4/6+.01];let k=0;Math.random=()=>q[(k++)%5]})()"   # 3,3,3,5,5
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":740});pg=await ctx.new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-comecar")
        await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)                 # 1º lance qualquer
        await pg.evaluate(FULL);await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)   # 2º lance com os 5 dados
        full=pg.locator('#tabela [data-cat="full"]')
        print("CLÁSSICO 2º lance, 5 dados rolados →",(await full.inner_text()).replace("\n"," "))
        await pg.click("#dados [data-i='0']");await pg.evaluate(FULL);await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)   # 3º lance guardando 1
        print("CLÁSSICO 3º lance, guardando 1 dado → Quadrada:",(await pg.locator('#tabela [data-cat="quadra"]').inner_text()).replace("\n"," "))
        # tutorial
        await pg.click("#btn-sair");await pg.click("#ini-tuto")
        for i in range(4):await pg.click("#tuto-prox")
        print("TUTORIAL:",(await pg.inner_text("#tuto-corpo"))[:230].replace("\n"," | "))
        await pg.screenshot(path="tb_tuto.png")
        await pg.keyboard.press("Escape")
        # X1: 2º lance com os 5 dados
        await pg.click("#ini-x1");await pg.wait_for_timeout(400)
        x=pg.locator("#x1")
        await x.locator("#btn-rolar").click();await pg.wait_for_timeout(900)
        await pg.evaluate(FULL);await x.locator("#btn-rolar").click();await pg.wait_for_timeout(900)
        print("X1 2º lance, 5 dados rolados → Full:",await pg.evaluate("()=>{const c=document.getElementById('x1').shadowRoot.querySelector('[data-c=\"6\"]');return c?c.textContent:'-'}"))
        await pg.evaluate("()=>document.getElementById('x1').shadowRoot.querySelector('#dados [data-i=\"0\"]').click()")
        await pg.evaluate(FULL);await x.locator("#btn-rolar").click();await pg.wait_for_timeout(900)
        print("X1 3º lance, guardando 1 dado → Full:",await pg.evaluate("()=>{const c=document.getElementById('x1').shadowRoot.querySelector('[data-c=\"6\"]');return c?c.textContent:'-'}"))
        await ctx.close();await b.close()
    print("ERROS:",er)
asyncio.run(main())
