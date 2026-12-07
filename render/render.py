import sys,glob,asyncio
from playwright.async_api import async_playwright
async def main(d):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for f in sorted(glob.glob(d+'/*.html')):
            h=1920 if '/20' in f.split(d)[1][:4] or open(f).read().find('height:1920px')>0 else 1350
            await pg.set_viewport_size({'width':1080,'height':h}); await pg.goto('file://'+f); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f[:-5]+'.png')
        await b.close()
asyncio.run(main(sys.argv[1]))
