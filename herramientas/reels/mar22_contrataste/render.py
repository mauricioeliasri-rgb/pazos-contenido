import asyncio, subprocess, os, sys
from playwright.async_api import async_playwright
FPS=30
B=[0,3.10,4.47,6.04,8.54,12.59,15.31,17.32,19.23,21.69,24.56,27.02,28.96,31.50,34.77]
only=set(int(x) for x in sys.argv[1:])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/pazos/reels/mar22_contrataste/reel.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        for i in range(len(B)-1):
            f0=round(B[i]*FPS); f1=round(B[i+1]*FPS)
            if only and i not in only: continue
            tmp=f'sc{i:02d}.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
            for f in range(f0,f1):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.replace(tmp,f'sc{i:02d}.mp4')
        await b.close()
asyncio.run(main())
