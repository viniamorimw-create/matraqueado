import asyncio, sys
from playwright.async_api import async_playwright
ATE=int(sys.argv[1]) if len(sys.argv)>1 else 5
SORTE=float(sys.argv[2]) if len(sys.argv)>2 else 0.6   # fração de sorteios forçados em 6
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0');const _r=Math.random;Math.random=()=>_r()<%s?0.99:_r()"%SORTE)
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300)
        passo=0;shot=set()
        while passo<400:
            passo+=1
            if await pg.evaluate("()=>{const x=document.getElementById('x1');return !!x&&!x.hidden&&getComputedStyle(x).display!=='none'}"):
                print(">> DUELO aberto");await pg.screenshot(path="bl_duelo.png");break
            if await pg.is_visible("#painel"):
                t=await pg.inner_text("#painel-col");print("PAINEL:",t.replace("\n"," | ")[:330])
                if "encerrada" in t or "completa" in t: break
                if "Fase 1 superada" in t and not getattr(main,"rel",False):
                    main.rel=True;await pg.reload();await pg.wait_for_timeout(500);print("-- recarregou, menu:",(await pg.inner_text("#ini-cont")).replace("\n"," "));await pg.click("#ini-cont");await pg.wait_for_timeout(600);continue
                if "Fase 2 / 15" in t: print("-- ok, retomou");await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(500);print("PLACAS:",(await pg.inner_text("#placas")).replace("\n"," "));break
                await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(500);continue
            if await pg.is_visible("#slot"):
                print("SLOT:",(await pg.inner_text("#sl-tit")),"|",(await pg.inner_text("#sl-sub"))[:120])
                await pg.click("#sl-girar");await pg.wait_for_timeout(3500)
                await pg.click("#sl-res [data-op='0']");await pg.wait_for_timeout(300);await pg.click("#sl-ok");await pg.wait_for_timeout(500);continue
            # joga uma rodada: rola até acabar e anota a melhor casa
            for k in range(4):
                if await pg.is_enabled("#btn-rolar"):
                    await pg.click("#btn-rolar");await pg.wait_for_timeout(700)
            info=await pg.evaluate("""()=>{const cs=[...document.querySelectorAll('#tabela .casa.pode')];if(!cs.length)return null;
               let best=null,bv=-1;cs.forEach(c=>{const v=parseInt(c.querySelector('b').textContent)||0;if(v>bv){bv=v;best=c}});
               if(bv<=0){const ord=['u1','u2','general','u3','quadra','seq','full','u4','u5','u6'];best=cs.sort((a,b)=>ord.indexOf(a.dataset.cat)-ord.indexOf(b.dataset.cat))[0]}
               best.click();return best.dataset.cat+'='+bv}""")
            await pg.wait_for_timeout(1300)
            placas=(await pg.inner_text("#placas")).replace("\n"," ") if await pg.is_visible("#placas") else ""
            nl=await pg.evaluate("()=>document.querySelectorAll('#tabela svg.velha line').length")
            print("  anotou",info,"|",placas,"| linhas",nl)
            if nl and nl not in shot: shot.add(nl);await pg.screenshot(path=f"bl_velha{nl}.png")
        await b.close()
    print("ERROS",er)
asyncio.run(main())
