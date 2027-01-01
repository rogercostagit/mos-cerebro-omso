from playwright.sync_api import sync_playwright
from pathlib import Path
import base64,subprocess,sys
from clean import clean
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True,args=['--allow-file-access-from-files'])
    page=browser.new_page(viewport={'width':1080,'height':1350})
    page.goto(Path(sys.argv[1]).resolve().as_uri()+'?render')
    page.evaluate('async()=>{await art.decode();await document.fonts.ready}')
    dest=sys.argv[2]
    pipe=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-map_metadata','-1','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',dest+'.mp4'],stdin=subprocess.PIPE)
    for i in range(180):
        data=base64.b64decode(page.evaluate('t=>{frame(t);return canvas.toDataURL().split(",")[1]}',i/30))
        if i==179:
            Path(dest+'.png').write_bytes(data)
            clean(dest+'.png')
        pipe.stdin.write(data)
    pipe.stdin.close()
    assert pipe.wait()==0
    browser.close()


