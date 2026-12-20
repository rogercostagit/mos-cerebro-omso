"""Capa do Reels "site por assinatura" (1080x1920), sem depender da pasta de trabalho do vídeo.
Fundo escuro de pixels, título com destaque em Fraunces, navegador com o site da Fabiane, 3 ícones de vidro juntos no centro e a frase final sem caixa.
Uso: py -3 capa.py  ->  capa.png (nesta pasta)"""
import os, random, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
MODELOS = os.path.normpath(os.path.join(AQUI, '..', '..', 'Modelos'))
FONTS = os.path.join(MODELOS, 'reels-sistema', 'projeto', 'fonts').replace(os.sep, '/')
sys.path.insert(0, os.path.join(MODELOS, 'estilo-1', 'gerador'))
import base as e1  # noqa: E402  (vidro(): o ícone de vidro do estilo 1)

GLOW = '#A5B4FC'
rnd = random.Random(11)
pix = ''.join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="{rnd.choice(["#0B0B0B", "#0E0E0E", "#111111", "#131313", "#161616"])}"/>'
              for y in range(0, 1920, 120) for x in range(0, 1080, 120))
pix += ''.join(f'<path d="M{x} 0 V1920" stroke="rgba(255,255,255,.035)"/>' for x in range(120, 1080, 120))
pix += ''.join(f'<path d="M0 {y} H1080" stroke="rgba(255,255,255,.035)"/>' for y in range(120, 1920, 120))


def vidro(nome, tam):
    return (f'<div class="gl" style="width:{tam}px;height:{tam}px"><svg viewBox="0 0 200 200" width="{tam}" height="{tam}" style="overflow:visible">'
            f'{e1.vidro(nome, 100, 104, 120, GLOW)}</svg></div>')


icones = ''.join(f'<div class="it">{vidro(ic, 150)}<span>{nm}</span></div>'
                 for ic, nm in [('globe', 'Site no ar'), ('server', 'Hospedagem'), ('headset', 'Suporte')])
CSS = f'''
@font-face{{font-family:"Albert Sans";src:url("file:///{FONTS}/AlbertSans.ttf");font-weight:100 900}}
@font-face{{font-family:"Fraunces";src:url("file:///{FONTS}/Fraunces-Italic.ttf");font-weight:100 900;font-style:italic}}
@font-face{{font-family:"Plex Mono";src:url("file:///{FONTS}/IBMPlexMono-Regular.ttf");font-weight:400}}
@font-face{{font-family:"Plex Mono";src:url("file:///{FONTS}/IBMPlexMono-Medium.ttf");font-weight:500}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#0E0E0E;color:#F4F4F0;font-family:"Albert Sans";font-weight:300;position:relative}}
.pix,.vin{{position:absolute;inset:0}}
.vin{{background:radial-gradient(ellipse 80% 70% at 50% 45%,transparent 40%,rgba(0,0,0,.55) 100%)}}
.mono{{font-family:"Plex Mono",monospace}}
.fr{{font-family:"Fraunces",serif;font-style:italic;font-weight:300;color:{GLOW}}}
.hd{{position:absolute;left:70px;right:70px;top:300px;height:70px}}
.hd .cap{{position:absolute;left:0;bottom:16px;font-size:30px;line-height:1;color:rgba(244,244,240,.55)}}
.hd small{{position:absolute;right:0;bottom:56px;font-size:18px;line-height:1;letter-spacing:3px;color:rgba(244,244,240,.55)}}
.hd b{{position:absolute;right:0;bottom:16px;font-size:30px;line-height:1;font-weight:500;color:{GLOW}}}
.hd i{{position:absolute;left:0;right:0;bottom:0;height:4px;border-radius:2px;background:{GLOW}}}
.tit{{position:absolute;left:70px;right:70px;top:420px;font-size:110px;line-height:1.04;letter-spacing:-2px}}
.ics{{position:absolute;left:0;right:0;top:1345px;display:flex;justify-content:center;gap:56px}}
.it{{display:flex;flex-direction:column;align-items:center;gap:18px}}
.it span{{font-size:30px;color:#C9C9C9}}
.gl{{position:relative;border-radius:28%;background:radial-gradient(120% 120% at 30% 20%,#232323,#0C0C0C 70%);box-shadow:0 18px 40px rgba(0,0,0,.35),inset 0 0 0 2px rgba(255,255,255,.06);overflow:hidden}}
.gl svg{{position:absolute;inset:0}}
.fim{{position:absolute;left:0;right:0;top:1580px;text-align:center;font-size:60px;letter-spacing:-.5px;color:#fff}}
.nav{{position:absolute;left:100px;width:880px;top:705px;border-radius:24px;overflow:hidden;background:#1C1C1C;border:2px solid #2C2C2C;box-shadow:0 30px 70px rgba(0,0,0,.6),0 0 90px rgba(165,180,252,.12)}}
.nav .bar{{height:52px;display:flex;align-items:center;gap:10px;padding:0 20px}}
.nav .bar i{{width:14px;height:14px;border-radius:50%;background:#3A3A3A}}
.nav .url{{margin-left:22px;flex:1;max-width:440px;background:#2A2A2A;border-radius:16px;padding:6px 18px;font-size:20px;color:#9A9A9A}}
.nav img{{display:block;width:100%}}
'''
html = (f'<!doctype html><html><head><meta charset="UTF-8"/><style>{CSS}</style></head><body>'
        f'<svg class="pix" viewBox="0 0 1080 1920" width="1080" height="1920">{pix}</svg><div class="vin"></div>'
        '<div class="hd"><div class="cap mono">// site por assinatura</div><small class="mono">status</small><b class="mono">@omeusite.online</b><i></i></div>'
        '<div class="tit">Seu site no ar por <span class="fr">R$ 97</span> por mês</div>'
        '<div class="nav"><div class="bar"><i></i><i></i><i></i><span class="url mono">fabianegrance.com.br</span></div>'
        f'<img src="file:///{os.path.join(AQUI, "imagens", "fabiane-hero.jpg").replace(os.sep, "/")}"/></div>'
        f'<div class="ics">{icones}</div>'
        '<div class="fim">Instalação <span class="fr">grátis</span> no anual</div>'
        '</body></html>')
tmp = os.path.join(AQUI, '_capa.html')
open(tmp, 'w', encoding='utf-8').write(html)
saida = os.path.join(AQUI, 'capa.png')
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                '--allow-file-access-from-files', '--force-device-scale-factor=1', '--window-size=1080,1920', '--virtual-time-budget=3000',
                f'--screenshot={saida}', 'file:///' + tmp.replace(os.sep, '/')], check=True)
os.remove(tmp)
print(saida)
