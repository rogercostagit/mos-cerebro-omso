"""Capa do Reels (1080x1920): título do gancho em cima, foto do Roger fundida ao fundo embaixo, balão "site lento".
O que importa fica no meio 3:4 (y 240 a 1680), que é o que aparece na grade. Uso: python capa.py -> renders/capa.png"""
import os, re, random, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
K = '#A3E635'
LUC = r'C:\Users\Roger Costa\mos-recursos\icones\lucide'


def ic(nome, cor, sw, tam):
    s = open(os.path.join(LUC, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    return f'<svg viewBox="0 0 24 24" style="width:{tam}px;height:{tam}px" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'


rnd = random.Random(7)
rects = ''.join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="{rnd.choice(["#050505", "#080808", "#0B0B0B", "#0E0E0E", "#111111"])}"/>'
                for y in range(0, 1920, 120) for x in range(0, 1080, 120))
grade = ''.join(f'<path d="M{x} 0V1920" stroke="rgba(255,255,255,.03)"/>' for x in range(120, 1080, 120))
grade += ''.join(f'<path d="M0 {y}H1080" stroke="rgba(255,255,255,.03)"/>' for y in range(120, 1920, 120))
CSS = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read().replace('%K%', K)
html = f'''<!doctype html><html><head><meta charset="UTF-8"/><style>{CSS}
.foto{{position:absolute;left:0;top:800px;width:1080px;height:1080px;filter:contrast(1.06);
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 30%,#000 82%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 30%,#000 82%,transparent 100%)}}
.balao{{position:absolute;left:600px;top:930px;padding:26px 36px;border-radius:40px 40px 40px 10px;background:{K};color:#0b0b0b;
  font-size:58px;font-weight:500;letter-spacing:-1.5px;display:flex;align-items:center;gap:18px;transform:rotate(-4deg);
  box-shadow:0 0 70px color-mix(in srgb,{K} 40%,transparent),0 20px 50px rgba(0,0,0,.5)}}
.balao:after{{content:"";position:absolute;left:28px;bottom:-30px;border-left:22px solid transparent;border-right:22px solid transparent;border-top:40px solid {K};transform:rotate(18deg)}}
</style></head><body><div id="root">
<svg class="fundo" viewBox="0 0 1080 1920">{rects}{grade}</svg><div class="brilho"></div>
<img class="foto" src="midia/roger.jpg"/><div class="vinheta"></div>
<div class="rot mono" style="top:290px">sites para negócio local</div>
<div class="big" style="top:350px"><span class="n4">4</span><span>sinais</span></div>
<div class="tit grande" style="top:640px">seu site está<br><b>espantando cliente</b></div>
<div class="balao">{ic("loader-circle", "#0b0b0b", 2.6, 54)} site lento…</div>
</div></body></html>'''
open(os.path.join(AQUI, 'capa.html'), 'w', encoding='utf-8').write(html)
saida = os.path.join(AQUI, 'renders', 'capa.png')
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                '--force-device-scale-factor=1', '--window-size=1080,1920', '--virtual-time-budget=3000',
                f'--screenshot={saida}', 'file:///' + os.path.join(AQUI, 'capa.html').replace(os.sep, '/')], check=True)
print(saida)
