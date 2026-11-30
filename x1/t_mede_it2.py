import asyncio, json, sys
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for H in [640]:
          for it in [["i_extra","i_ajx","i_ouro"]]:
            pg=await (await b.new_context(viewport={"width":375,"height":H})).new_page()
            await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
            await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(300)
            await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(600)
            d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"))
            d["R"].update({"fase":4,"estado":"duelo","duelo":{"res":None},"mald":None,"relics":["rolext"] if it else [],"itens":it})
            await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
            await pg.reload();await pg.wait_for_timeout(300);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(600)
            bt=await pg.evaluate(f"()=>{{const r={SR};return Math.round(r.querySelector('.total').getBoundingClientRect().bottom)}}")
            print(await pg.evaluate(f"()=>{{const r={SR};return ['#cena','.topo','.placas','.dados','.etiquetas','.itens','.acao','.dica','.cartela','.casa','.total'].map(s=>{{const e=r.querySelector(s),b=e.getBoundingClientRect();return s+':'+Math.round(b.top)+'+'+Math.round(b.height)}}).join(' ')+' gap:'+getComputedStyle(r.querySelector('.app')).gap+' mesa gap:'+getComputedStyle(r.querySelector('.mesa')).gap}}"))
            print(H,"itens" if it else "sem", "fundo total:",bt, "sobra:",H-bt)
            await pg.close()
        await b.close()
asyncio.run(main())
