import sys, asyncio
from playwright.async_api import async_playwright
import pathlib; R=str(pathlib.Path(sys.argv[1]).resolve())+"/render/"
jobs=[("front-print",600,400,6,True),("back-print",600,800,6,True),("tee-mockup",1280,820,2,False),("tank-mockup",1280,820,2,False),("print-sheet",1280,1040,1,False)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,w,h,s,tr in jobs:
            pg=await b.new_page(viewport={"width":w,"height":h},device_scale_factor=s)
            await pg.goto("file://"+R+name+".html"); await pg.wait_for_timeout(400)
            await pg.evaluate("document.fonts.ready")
            dims=await pg.evaluate("[document.body.scrollWidth,document.body.scrollHeight]")
            await pg.screenshot(path=R+name+".png",omit_background=tr,clip={"x":0,"y":0,"width":w,"height":h})
            print(name,dims)
        await b.close()
asyncio.run(main())
