import asyncio, json
from playwright.async_api import async_playwright

URL = "file:///home/claude/bozo/Matraqueado.html"
SR = "document.getElementById('x1').shadowRoot"
MELHOR = ("() => { const bs = Array.from(document.getElementById('x1').shadowRoot.querySelectorAll('#cartela [data-c]')); "
          "let m = bs[0], v = -1; for (const b of bs) { const n = parseInt(b.querySelector('b').textContent) || 0; if (n > v) { v = n; m = b; } } m.click(); }")

async def duelo(pg, ganhar, nome):
    """Joga um duelo inteiro. ganhar=True: os meus dados saem todos 6 (Math.random alto só no meu lance)."""
    for rod in range(12):
        await pg.wait_for_function(f"()=>{{const r={SR};return !r.getElementById('btn-rolar').disabled||!r.getElementById('tela').hidden}}", timeout=30000)
        if await pg.evaluate(f"()=>!{SR}.getElementById('tela').hidden"):
            break
        if ganhar:
            await pg.evaluate("()=>{window._r=window._r||Math.random;Math.random=()=>0.99}")
        await pg.locator("#x1 #btn-rolar").click(); await pg.wait_for_timeout(700)
        if ganhar:
            await pg.evaluate("()=>{Math.random=window._r}")
        # anota na casa que mais rende (ou risca a primeira)
        await pg.evaluate(MELHOR)
        if rod == 1:
            await pg.wait_for_timeout(2600); await pg.screenshot(path=f"n_{nome}_meio.png")
    await pg.wait_for_function(f"()=>!{SR}.getElementById('tela').hidden", timeout=30000)
    await pg.wait_for_timeout(600)
    txt = await pg.evaluate(f"()=>{SR}.getElementById('cx').innerText")
    await pg.screenshot(path=f"n_{nome}_fim.png")
    return txt

async def main():
    er = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 390, "height": 740})
        pg = await ctx.new_page(); pg.on("pageerror", lambda e: er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.screenshot(path="n_menu.png")
        print("menu:", (await pg.inner_text("#inicio")).replace("\n", " | ")[:400])
        # fase 1 (meta)
        await pg.click("#ini-survival"); await pg.wait_for_timeout(300)
        print("painel fase 1:", (await pg.inner_text("#painel")).replace("\n", " | ")[:200])
        await pg.click("#painel [data-k='0']"); await pg.wait_for_timeout(1200)
        salvo = json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"))

        async def vai_para(fase, relics=None):
            d = json.loads(json.dumps(salvo)); R = d["R"]
            R.update({"fase": fase, "estado": "duelo", "duelo": {"res": None}, "mald": None, "chefe": fase in (5, 10)})
            if relics: R["relics"] = relics
            await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}", d)
            await pg.reload(); await pg.wait_for_timeout(500)
            print(f"  continuar (fase {fase}):", await pg.inner_text("#ini-cont"))
            await pg.click("#ini-cont"); await pg.wait_for_timeout(300)
            print(f"  painel fase {fase}:", (await pg.inner_text("#painel")).replace("\n", " | ")[:330])
            await pg.screenshot(path=f"n_painel{fase}.png")
            await pg.click("#painel [data-k='0']"); await pg.wait_for_timeout(700)

        # duelo da fase 4 ganhando -> caça-níquel
        await vai_para(4)
        await pg.screenshot(path="n_duelo4.png")
        print("DUELO 4 (ganhando):", (await duelo(pg, True, "d4")).replace("\n", " | "))
        await pg.locator("#x1 #de-novo").click(); await pg.wait_for_timeout(600)
        print("  depois: caça-níquel aberta =", await pg.is_visible("#slot"), "|", await pg.inner_text("#sl-tit"), "|", (await pg.inner_text("#sl-sub"))[:160])
        await pg.screenshot(path="n_slot4.png")
        # duelo da fase 8 perdendo -> fim da noitada
        await vai_para(8, ["x2_u6", "gor10"])
        print("DUELO 8 (jogando mal):", (await duelo(pg, False, "d8")).replace("\n", " | "))
        await pg.locator("#x1 #de-novo").click(); await pg.wait_for_timeout(700)
        print("  depois:", (await pg.inner_text("#painel")).replace("\n", " | ")[:300])
        await pg.screenshot(path="n_fim8.png")
        # chefe final ganhando -> noitada completa
        await vai_para(10)
        print("CHEFE FINAL (ganhando):", (await duelo(pg, True, "d10")).replace("\n", " | "))
        await pg.locator("#x1 #de-novo").click(); await pg.wait_for_timeout(700)
        print("  depois:", (await pg.inner_text("#painel")).replace("\n", " | ")[:300])
        # cada adversário em cena + Sair no meio do duelo volta ao menu e o Continuar reabre o duelo
        for f in (5, 9):
            await vai_para(f)
            await pg.locator("#x1 #btn-rolar").click(); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f"n_duelo{f}.png")
        await pg.locator("#x1 #btn-sair").click(); await pg.wait_for_timeout(400)
        print("Sair no duelo -> menu visível:", await pg.is_visible("#inicio"), "| continuar:", await pg.inner_text("#ini-cont"))
        await pg.click("#ini-cont"); await pg.wait_for_timeout(300)
        print("  continuar reabre:", (await pg.inner_text("#painel")).replace("\n", " | ")[:80])
        # clássico continua funcionando
        await pg.click("#painel [data-k='0']"); await pg.wait_for_timeout(500)
        await pg.locator("#x1 #btn-sair").click(); await pg.wait_for_timeout(300)
        await pg.click("#ini-comecar"); await pg.click("#btn-rolar"); await pg.wait_for_timeout(2600)
        await pg.click("#tabela [data-cat]"); await pg.wait_for_timeout(1200)
        print("clássico ok, total:", await pg.inner_text("#tot-b"), "| banner visível:", await pg.is_visible(".pagina > canvas.banner"), "| cena da noitada visível:", await pg.is_visible("#cena-n"))
        await pg.screenshot(path="n_classico.png")
        await ctx.close(); await b.close()
    print("ERROS:", er)

asyncio.run(main())
