import asyncio, subprocess, os
from playwright.async_api import async_playwright
FPS=30
B=[0,5.30,11.65,16.12,18.10,21.48,25.30,28.76,32.02,34.30,37.35]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/pazos/reels/r02_flat/reel.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        f0=0
        for i in range(len(B)-1):
            f1=round(B[i+1]*FPS); tmp=f'sc{i:02d}.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
            for f in range(f0,f1):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.replace(tmp,f'sc{i:02d}.mp4'); f0=f1
        await b.close()
asyncio.run(main())
