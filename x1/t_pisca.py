import asyncio, hashlib
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1500)
        # amostra o canvas da cena: brilho médio a cada 30ms
        r=await pg.evaluate("""async()=>{const c=document.getElementById('cena-n'),g=c.getContext('2d'),out=[];
          for(let i=0;i<80;i++){await new Promise(r=>setTimeout(r,30));const d=g.getImageData(0,0,c.width,c.height).data;let s=0;for(let j=0;j<d.length;j+=4)s+=d[j]+d[j+1]+d[j+2];out.push(Math.round(s/(d.length/4)))}
          return out}""")
        print("cena-n brilho:",r)
        # também a visibilidade/tamanho do elemento
        r2=await pg.evaluate("""async()=>{const c=document.getElementById('cena-n'),out=[];for(let i=0;i<40;i++){await new Promise(r=>setTimeout(r,25));const b=c.getBoundingClientRect();out.push((c.hidden?'H':'')+Math.round(b.height)+'/'+getComputedStyle(c).opacity)}return out.join(' ')}""")
        print("caixa:",r2)
        await b.close()
    print("ERROS",er)
asyncio.run(main())
