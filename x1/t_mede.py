import asyncio, json, sys
from playwright.async_api import async_playwright
H=int(sys.argv[1]) if len(sys.argv)>1 else 740
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":H});pg=await ctx.new_page()
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1500)
        await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)
        print("META ",await pg.evaluate("""()=>{const o={};for(const [n,s] of [['cena','#cena-n'],['topo','.topo'],['placas','.placas'],['dados','#dados'],['acao','.acao'],['bonus','#bonus'],['dica','.dica'],['cartela','#tabela'],['total','.total']]){const e=document.querySelector(s);if(e){const r=e.getBoundingClientRect();o[n]=[Math.round(r.top),Math.round(r.height)]}}o.scroll=document.scrollingElement.scrollHeight;return JSON.stringify(o)}"""))
        await pg.screenshot(path=f"c_meta{H}.png")
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":4,"estado":"duelo","duelo":{"res":None},"mald":None})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.screenshot(path=f"c_dbg{H}.png");await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(700)
        await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(900)
        print("DUELO",await pg.evaluate("""()=>{const R=document.getElementById('x1').shadowRoot,o={};for(const [n,s] of [['cena','#cena'],['topo','.topo'],['placas','#placas'],['dados','#dados'],['acao','.acao'],['dica','#dica'],['cartela','#cartela'],['app','#app']]){const e=R.querySelector(s);if(e){const r=e.getBoundingClientRect();o[n]=[Math.round(r.top),Math.round(r.height)]}}return JSON.stringify(o)}"""))
        await pg.screenshot(path=f"c_duelo{H}.png")
        await b.close()
asyncio.run(main())
