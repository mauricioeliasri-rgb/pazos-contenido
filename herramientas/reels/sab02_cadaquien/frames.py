# Saca cuadros sueltos: python3 frames.py 1.5 4.2 ...  -> f_1.5.jpg
import asyncio, sys
from playwright.async_api import async_playwright
from render import open_page
async def main(times):
    async with async_playwright() as p:
        b,pg=await open_page(p)
        for t in times:
            await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'f_{t}.jpg',type='jpeg',quality=85)
        await b.close()
asyncio.run(main([float(x) for x in sys.argv[1:]]))
