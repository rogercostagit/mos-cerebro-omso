"""Gera design/post.html (1080x1350) no estilo do carrossel WhatsApp no site, em vermelho de Natal."""
import random
from pathlib import Path
random.seed(41)
V = '#C8102E'
q = ''.join(f'<rect x="{x*135}" y="{y*135}" width="135" height="135" fill="{V}" fill-opacity="{random.choice([.012,.02,.03])}"/>'
            for x in range(8) for y in range(10) if random.random() < .4)
(Path(__file__).parent / 'post.html').write_text(f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><style>
@font-face{{font-family:"Albert Sans";src:url("assets/AlbertSans.ttf") format("truetype");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff;color:#111;font-family:"Albert Sans",sans-serif;font-weight:300}}
.fundo{{position:absolute;inset:0}}
.luz{{position:absolute;left:40px;top:20px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,rgba(255,120,130,.34) 0%,rgba(255,150,155,.13) 45%,rgba(255,150,155,0) 70%)}}
.rena{{position:absolute;left:35px;top:20px;width:1010px;mix-blend-mode:multiply}}
.topo{{position:absolute;left:70px;top:64px;display:flex;align-items:center;gap:18px}}
.g{{width:64px;height:64px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center}}.g img{{width:34px}}
.n{{font-size:26px;font-weight:600;line-height:1.15}}.n span{{display:block;font-size:21px;font-weight:300;color:#666}}
h1{{position:absolute;left:70px;top:958px;font-size:98px;line-height:1.05;letter-spacing:-3.4px;font-weight:300;white-space:nowrap}}h1 b{{color:{V};font-weight:500}}
.sub{{position:absolute;left:70px;top:1196px;font-size:38px;line-height:1.32;color:#555}}
</style></head><body><svg class="fundo" viewBox="0 0 1080 1350">{q}</svg><div class="luz"></div><img class="rena" src="assets/rena.png">
<div class="topo"><div class="g"><img src="assets/icone.svg"></div><div class="n">omeusite.online<span>Sites por assinatura</span></div></div>
<h1>Neste Natal, descanse.<br>Seu site fica <b>no ar</b>.</h1>
<div class="sub">Feliz Natal da equipe omeusite.online.</div></body></html>''', encoding='utf-8')
