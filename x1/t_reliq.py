import asyncio, json
from playwright.async_api import async_playwright
SR="document.getElementById('x1').shadowRoot"
def q(js): return f"()=>{{const r={SR};{js}}}"
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":375,"height":640})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1000)
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"))
        d["R"].update({"fase":5,"estado":"duelo","duelo":{"res":None},"mald":None,"relics":["lance","verm","azul","gem6","gor10","consol","rolext"],"itens":["i_extra","i_ajx","i_ouro"]})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(800)
        st=lambda: pg.evaluate(q("return 'tent='+r.getElementById('tent').textContent+' itens='+r.getElementById('itens').innerText.replace(/\\n/g,' ')+' dados='+Array.from(r.querySelectorAll('#dados .dado')).map(x=>x.className.replace('dado','').trim()||'-').join('|')"))
        print("início:",await st())
        # carta de ouro antes de rolar
        await pg.evaluate(q("r.querySelector('#itens [data-it=\"2\"]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#cx [data-b=\"0\"]').click()"));await pg.wait_for_timeout(200)
        print("carta:",await st(), "|", await pg.evaluate(q("return r.getElementById('dica').innerText")))
        await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(800)
        print("rolou 1:",await st(), await pg.evaluate(q("return Array.from(r.querySelectorAll('#dados .dado')).map(x=>x.querySelectorAll('i.on').length).join(',')")))
        await pg.screenshot(path="rq1.png")
        for k in range(3):
            await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(800)
        print("após 4 lances:",await st(),"rolar desab:",await pg.evaluate(q("return r.getElementById('btn-rolar').disabled")))
        # lance extra (item) e rolamento extra
        await pg.evaluate(q("r.querySelector('#itens [data-it=\"0\"]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#cx [data-b=\"0\"]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#itens [data-rext]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#cx [data-b=\"0\"]').click()"));await pg.wait_for_timeout(200)
        print("extras:",await st())
        # ajuste livre: dado 1 vira 1
        await pg.evaluate(q("r.querySelector('#itens [data-it=\"0\"]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#cx [data-b=\"0\"]').click()"));await pg.wait_for_timeout(200)
        await pg.evaluate(q("r.querySelector('#dados [data-i=\"0\"]').click()"));await pg.wait_for_timeout(200)
        print("painel ajuste:",await pg.evaluate(q("return r.getElementById('cx').innerText.replace(/\\n+/g,' ')")))
        await pg.evaluate(q("r.querySelector('#cx [data-b=\"0\"]').click()"));await pg.wait_for_timeout(200)
        print("após ajuste:",await st())
        print("cartela:",await pg.evaluate(q("return Array.from(r.querySelectorAll('#cartela [data-c]')).map(x=>x.innerText.replace(/\\n/g,':')).join(' ')")))
        await pg.screenshot(path="rq2.png")
        # risca uma casa zerada (consolação)
        await pg.evaluate(q("const z=Array.from(r.querySelectorAll('#cartela [data-c]')).find(x=>x.querySelector('b.x'));(z||r.querySelector('#cartela [data-c]')).click()"))
        await pg.wait_for_timeout(300)
        print("aviso/placas:",await pg.evaluate(q("return r.getElementById('placas').innerText.replace(/\\n+/g,' ')")))
        await pg.wait_for_timeout(6000)
        print("rodada 2:",await st())
        await b.close()
    print("ERROS",er)
asyncio.run(main())
