import asyncio
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":740})
        pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(500)
        print("menu:",await pg.evaluate("()=>[...document.querySelectorAll('#inicio .col > *')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.id||e.className)"))
        await pg.screenshot(path="q0.png")
        await pg.click("#ini-x1");await pg.wait_for_timeout(500);await pg.screenshot(path="q1.png")
        x=lambda sel: pg.locator("#x1 "+sel)
        st=lambda: pg.evaluate("()=>{const r=document.getElementById('x1').shadowRoot,p=[...r.querySelectorAll('#placas .placa')];return {vez:(p.find(e=>e.classList.contains('vez'))||{dataset:{}}).dataset.v==='eu'?'SUA VEZ':'outro',placas:p.map(e=>e.innerText.replace(/\\n/g,' ')).join(' | '),rolar:r.getElementById('btn-rolar').disabled,fim:!r.getElementById('tela').hidden}}")
        await x("#btn-rolar").click();await pg.wait_for_timeout(800)
        await x("#dados [data-i='0']").click()
        await x("#btn-rolar").click();await pg.wait_for_timeout(800);await pg.screenshot(path="q2.png")
        await x("#cartela [data-c]").first.click();await pg.wait_for_timeout(1700);await pg.screenshot(path="q3.png")
        for _ in range(40):
            await pg.wait_for_timeout(400)
            e=await st()
            if e["fim"] or (e["vez"]=="SUA VEZ" and not e["rolar"]):break
        print("depois da rodada 1:",await st())
        # sai no meio da vez dele e volta: não pode sobrar jogada antiga
        await x("#btn-rolar").click();await pg.wait_for_timeout(700);await x("#cartela [data-c]").first.click();await pg.wait_for_timeout(1800)
        await x("#btn-sair").click();await pg.wait_for_timeout(300)
        print("saiu: x1 escondido =",await pg.evaluate("()=>document.getElementById('x1').hidden"),"| menu visível =",await pg.evaluate("()=>!document.getElementById('inicio').hidden"))
        await pg.click("#ini-x1");await pg.wait_for_timeout(6000)
        print("voltou (partida nova, parada na sua vez):",await st())
        await x("#btn-sair").click()
        # o resto do jogo continua funcionando
        await pg.click("#ini-comecar");await pg.wait_for_timeout(200);await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)
        await pg.click("#tabela [data-cat]");await pg.wait_for_timeout(1300)
        print("clássico após X1: total",await pg.inner_text("#tot-b"))
        await pg.click("#btn-novo");await pg.wait_for_timeout(100)
        print("menu do jogo (sem os modos):",await pg.evaluate("()=>getComputedStyle(document.getElementById('ini-x1')).display"))
        await pg.click("#ini-voltar");await pg.click("#btn-sair");await pg.wait_for_timeout(100)
        await pg.click("#ini-survival");await pg.wait_for_timeout(200)
        print("survival abre painel:",await pg.evaluate("()=>!document.getElementById('painel').hidden"))
        await pg.set_viewport_size({"width":390,"height":575});await pg.reload();await pg.wait_for_timeout(400);await pg.screenshot(path="q4.png")
        await pg.click("#ini-x1");await pg.wait_for_timeout(400);await x("#btn-rolar").click();await pg.wait_for_timeout(800);await pg.screenshot(path="q5.png")
        await b.close()
    print("ERROS:",er)
asyncio.run(main())
