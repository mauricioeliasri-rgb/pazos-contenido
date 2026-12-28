# Render del reel «¿Cuánto cobró cada quien ayer?» (SÁB 2 ene 2027)
# B = inicio de cada escena S1..S12 y el final. ÚNICA lista de cortes: reel.html la recibe con setCuts(B).
# Hoy son los segundos estimados del guion (no hay voz). Para resincronizar con la voz real:
#   ffmpeg -i voz.mp3 -af silencedetect=n=-38dB:d=0.18 -f null -   y pon aquí el centro de cada silencio.
import asyncio, subprocess, os, sys
FPS=30
B=[0,3.4,6.4,7.4,10.4,13.6,15.8,19.2,21.2,23.2,25.0,28.0,31.0]
DIR=os.path.dirname(os.path.abspath(__file__))
URL='file://'+DIR+'/reel.html'   # file:///home/claude/pazos/reels/sab02_cadaquien/reel.html

async def open_page(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.goto(URL); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
    await pg.evaluate(f'setCuts({B})')
    return b,pg

async def main(only):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b,pg=await open_page(p)
        for i in range(len(B)-1):
            f0=round(B[i]*FPS); f1=round(B[i+1]*FPS)
            if only and i not in only: continue
            tmp=os.path.join(DIR,f'sc{i:02d}.tmp.mp4')
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
            for f in range(f0,f1):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.replace(tmp,os.path.join(DIR,f'sc{i:02d}.mp4'))
            print('escena',i+1,'lista',flush=True)
        await b.close()
    with open(os.path.join(DIR,'list.txt'),'w') as f:
        for i in range(len(B)-1): f.write(f"file 'sc{i:02d}.mp4'\n")

if __name__=='__main__':
    asyncio.run(main(set(int(x) for x in sys.argv[1:])))
