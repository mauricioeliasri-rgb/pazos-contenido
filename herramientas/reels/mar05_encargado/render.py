"""Render del reel «Desde que tu encargado abre» (MAR 5 ene 2027).

B es la ÚNICA lista de cortes (segundos). reel.html la recibe con setCuts(B): cada escena
S1..S14 va de B[i] a B[i+1], el texto de cada frase también, y las animaciones se escalan
a la duración de su escena. Hoy B son los segundos estimados del guion (no hubo voz).

Uso:
  python3 render.py                 # renderiza todas las escenas (sc00.mp4 … sc13.mp4)
  python3 render.py 3 7             # rehace solo esas escenas
  python3 render.py silencios voz.mp3   # propone una B nueva a partir de los silencios de la voz
  python3 render.py unir [voz.mp3]  # une escenas -> mar05_reel_encargado.mp4 (sin voz: pista silenciosa)
"""
import asyncio, subprocess, os, sys, re
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
FPS=30
B=[0,2.9,4.6,5.9,7.2,10.0,11.4,13.2,15.0,16.8,19.0,23.0,25.6,27.8,31.0]
URL='file:///home/claude/pazos/reels/mar05_encargado/reel.html'
OUT='mar05_reel_encargado.mp4'

async def page(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.goto(URL); await pg.evaluate('document.fonts.ready')
    await pg.evaluate(f'setCuts({B})'); await pg.wait_for_timeout(400)
    return b,pg

async def main(only):
    async with async_playwright() as p:
        b,pg=await page(p)
        for i in range(len(B)-1):
            if only and i not in only: continue
            f0=round(B[i]*FPS); f1=round(B[i+1]*FPS)
            tmp=os.path.join(HERE,f'sc{i:02d}.tmp.mp4')
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
            for f in range(f0,f1):
                await pg.evaluate(f'render({f/FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            os.replace(tmp,os.path.join(HERE,f'sc{i:02d}.mp4'))
        await b.close()

def silencios(audio,n=len(B)-1):
    """Corta en el centro de los silencios más largos de la voz (silencedetect -38dB, 0.18 s)."""
    r=subprocess.run(['ffmpeg','-i',audio,'-af','silencedetect=n=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio],capture_output=True,text=True).stdout)
    gaps=[(e-s,(s+e)/2) for s,e in zip(st,en) if s>0.3 and e<dur-0.3]
    cuts=sorted(m for _,m in sorted(gaps,reverse=True)[:n-1])
    print('silencios encontrados:',len(gaps),'· escenas:',n)
    print('B=['+','.join(f'{x:.2f}' for x in [0]+cuts+[round(dur+0.6,2)])+']   # revisa a oído y pega en render.py')

def unir(audio=None):
    with open(os.path.join(HERE,'list.txt'),'w') as f:
        for i in range(len(B)-1): f.write(f"file 'sc{i:02d}.mp4'\n")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','list.txt','-c','copy','video.tmp.mp4'],cwd=HERE,check=True)
    a=['-i',audio] if audio else ['-f','lavfi','-i','anullsrc=r=44100:cl=stereo']
    br='192k' if audio else '128k'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','video.tmp.mp4',*a,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a',br,'-shortest','-movflags','+faststart',OUT],cwd=HERE,check=True)
    os.remove(os.path.join(HERE,'video.tmp.mp4'))

if __name__=='__main__':
    if sys.argv[1:2]==['silencios']: silencios(sys.argv[2])
    elif sys.argv[1:2]==['unir']: unir(sys.argv[2] if len(sys.argv)>2 else None)
    else: asyncio.run(main(set(int(x) for x in sys.argv[1:])))
