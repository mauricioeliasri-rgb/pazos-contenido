import asyncio, subprocess, os
from playwright.async_api import async_playwright
FPS=30; S=[(0,3.4),(3.4,7.6),(7.6,12.2),(12.2,16.0)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/pazos/reels/prueba/reel.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        for i,(a,z) in enumerate(S,1):
            tmp=f'scene{i}.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
            n=round((z-a)*FPS)
            for f in range(n):
                await pg.evaluate(f'render({a+f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.replace(tmp,f'scene{i}.mp4'); print('scene',i,n,'frames')
        await b.close()
asyncio.run(main())
