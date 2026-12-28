"""Saca cuadros sueltos para revisar: python3 frames.py 1.5 3.6 20.2  ->  f_<t>.jpg (usa la B de render.py)"""
import asyncio, sys
from playwright.async_api import async_playwright
from render import page
async def main(times):
    async with async_playwright() as p:
        b,pg=await page(p)
        for t in times:
            await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'f_{t}.jpg',type='jpeg',quality=85)
        await b.close()
asyncio.run(main([float(x) for x in sys.argv[1:]]))
