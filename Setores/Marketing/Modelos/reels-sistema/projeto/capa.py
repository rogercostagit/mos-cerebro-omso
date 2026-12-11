"""Capa do Reels (1080x1920): o time de 8 (7 robôs + a foto) com o título, tudo no meio 3:4 (y 240 a 1680).
Uso: python capa.py  ->  renders/capa.png"""
import os, re, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'build.py'), encoding='utf-8').read()
exec(src[:src.index('# ---------------- cenas')])         # helpers e logos do build.py
exec(src[src.index('rnd = random.Random'):src.index('html_cenas = ')])   # pixels()
vagas = ''.join(
    f'<div style="position:absolute;left:{95 + (i % 4) * 230}px;top:{860 + (i // 4) * 230}px"><div class="vaga"><span class="n mono">0{i + 1}</span>'
    + (f'<div class="rob" style="opacity:1">{robo(i)}</div>' if i < 7 else '<div class="foto" style="opacity:1"><img src="midia/roger.jpg"/><b>eu</b></div>')
    + '</div></div>' for i in range(8))
CSS = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read()
html = (f'<!doctype html><html><head><meta charset="UTF-8"/><style>{CSS}</style></head><body><div id="root">'
        f'<div class="cena escuro" style="visibility:visible;border-radius:0">{pixels("escuro")}<div class="vinheta"></div><div class="marca" style="bottom:300px">8</div>'
        '<div class="hd" style="top:300px"><div class="cap mono">// <b>o time</b></div><div class="st"><small class="mono">status</small>'
        '<span class="mono">7 ia + 1 eu</span></div><div class="lin"><i></i></div></div>'
        '<div style="position:absolute;left:70px;right:70px;top:410px;font-size:104px;line-height:1.04;letter-spacing:-2px">'
        'Meu time de marketing: 7 <span class="fr" style="color:#9C8BFF">IAs</span> e eu</div>'
        f'{vagas}<div style="position:absolute;left:470px;top:1370px;transform:rotate(-6deg)"><div class="carimbo">7 <span class="fr">ia</span> + 1 eu</div></div>'
        '</div></div></body></html>')
open(os.path.join(AQUI, 'capa.html'), 'w', encoding='utf-8').write(html)
saida = os.path.join(AQUI, 'renders', 'capa.png')
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                '--force-device-scale-factor=1', '--window-size=1080,1920', '--virtual-time-budget=3000',
                f'--screenshot={saida}', 'file:///' + os.path.join(AQUI, 'capa.html').replace(os.sep, '/')], check=True)
print(saida)
