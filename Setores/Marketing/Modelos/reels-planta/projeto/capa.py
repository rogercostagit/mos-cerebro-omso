"""Capa do Reels (1080x1920): planta com o título, o navegador desenhado e a cota R$ 0 / mês, tudo no meio 3:4 (y 240 a 1680).
Uso: python capa.py  ->  renders/capa.png"""
import os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'build.py'), encoding='utf-8').read()
exec(src[:src.index('# ---------------- pranchas')])          # helpers de traço
exec(src[src.index('GRADE = '):src.index('html_cenas = ')])      # grade da planta
nav = navegador(860, 560, 0) + wireframe(50, 110, 760, 410, 0)
cot = (L(0, 10, 0, 50, 0) + L(860, 10, 860, 50, 0) + L(0, 30, 860, 30, 0) + P('M18 20 L0 30 L18 40', 0) + P('M842 20 L860 30 L842 40', 0))
CSS = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read()
html = (f'<!doctype html><html><head><meta charset="UTF-8"/><style>{CSS}</style></head><body><div id="root">'
        f'<div class="cena" style="visibility:visible">{GRADE}<div class="vinheta"></div><div class="marca" style="bottom:260px">02</div>'
        '<div class="hd" style="top:300px"><div class="cap mono">prancha 02 · <b>o site</b></div><div class="st"><small class="mono">cota</small>'
        '<span class="mono">R$ 0 / mês</span></div><div class="lin"><em></em><em class="d"></em><i style="width:100%"></i></div></div>'
        '<div style="position:absolute;left:70px;right:70px;top:410px;font-size:112px;line-height:1.02;letter-spacing:-2.5px">'
        'Site <span class="fr" style="color:#1295FB">grátis</span> no seu domínio</div>'
        f'<div style="position:absolute;left:110px;top:790px"><svg class="dw" width="860" height="560" viewBox="0 0 860 560">{nav}</svg></div>'
        '<div class="url mono" style="position:absolute;left:260px;top:808px;font-size:26px"><span class="az">https://</span>suaempresa.com.br</div>'
        f'<div style="position:absolute;left:110px;top:1400px"><svg class="dw" width="860" height="60" viewBox="-4 0 868 60">{cot}</svg>'
        '<div class="cota mono" style="position:absolute;left:0;right:0;top:6px">R$ 0 / mês</div></div>'
        '<div style="position:absolute;left:70px;top:1560px"><span class="chip mono">parte 2 · depois do e-mail</span></div>'
        '</div></div></body></html>')
open(os.path.join(AQUI, 'capa.html'), 'w', encoding='utf-8').write(html)
saida = os.path.join(AQUI, 'renders', 'capa.png')
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                '--force-device-scale-factor=1', '--window-size=1080,1920', '--virtual-time-budget=3000',
                f'--screenshot={saida}', 'file:///' + os.path.join(AQUI, 'capa.html').replace(os.sep, '/')], check=True)
print(saida)
