import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":740});pg=await ctx.new_page()
        await pg.add_init_script("localStorage.setItem('matraqueado-tutorial-v1','1');localStorage.setItem('general5-fx','0')")
        await pg.goto("file:///home/claude/bozo/Matraqueado.html");await pg.wait_for_timeout(400)
        await pg.click("#ini-survival");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(1500)
        await pg.click("#btn-rolar");await pg.wait_for_timeout(2600)
        await pg.screenshot(path="c_meta.png")
        d=json.loads(await pg.evaluate("()=>localStorage.getItem('general5-run-v2')"));d["R"].update({"fase":4,"estado":"duelo","duelo":{"res":None},"mald":None})
        await pg.evaluate("(d)=>{localStorage.setItem('general5-run-v2',JSON.stringify(d));localStorage.setItem('general5-ultimo','s')}",d)
        await pg.reload();await pg.wait_for_timeout(400);await pg.click("#ini-cont");await pg.wait_for_timeout(300);await pg.click("#painel [data-k='0']");await pg.wait_for_timeout(700)
        await pg.locator("#x1 #btn-rolar").click();await pg.wait_for_timeout(900)
        await pg.screenshot(path="c_duelo.png")
        await b.close()
asyncio.run(main())
