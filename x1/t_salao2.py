import asyncio, json
from playwright.async_api import async_playwright
async def main():
    er=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await (await b.new_context(viewport={"width":390,"height":740})).new_page();pg.on("pageerror",lambda e:er.append(str(e)))
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']")
        for i in range(6):
            await pg.wait_for_timeout(1500);await pg.screenshot(path=f"sl_meta{i}.png",clip={"x":0,"y":0,"width":390,"height":185})
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":5,"estado":"duelo","duelo":{"res":None},"mald":None,"k":0})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']")
        for i,ms in enumerate([500,700,700,650,150,150,150,800]):
            await pg.wait_for_timeout(ms);await pg.screenshot(path=f"sl_duelo{i}.png",clip={"x":0,"y":0,"width":390,"height":185})
        await b.close()
    print("ERROS",er)
asyncio.run(main())
