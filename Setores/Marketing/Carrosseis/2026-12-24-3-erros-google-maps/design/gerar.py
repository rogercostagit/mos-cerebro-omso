"""Gera animacao/s01..s05.html (1080x1350). Abrir com #fim mostra o último quadro (usado nos PNG)."""
import json, random
from pathlib import Path
A = Path(__file__).parent.parent / 'animacao'
N = 5
# linha roxa contínua: um só desenho de 7560 px, cada slide mostra a sua janela
LINHA = ('M300 660 C520 800 860 520 1080 640 C1300 760 1180 900 1480 930 C1900 970 2000 600 2160 690 '
         'C2400 830 2300 1300 2700 1290 C3000 1280 3100 560 3240 620 C3420 700 3350 1010 3800 1010 '
         'C4100 1010 4200 700 4320 760 C4520 860 4480 940 4700 900 C5000 850 5100 640 4860 560')
CSS = '''@font-face{font-family:"Albert Sans";src:url("assets/AlbertSans.ttf") format("truetype");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;background:#fff}
#root{position:relative;isolation:isolate;width:1080px;height:1350px;overflow:hidden;background:#fff;color:#111;font-family:"Albert Sans",sans-serif;font-weight:300}
b{font-weight:500}.a{position:absolute}.r{color:#3730A3;font-weight:500}
.luz{position:absolute;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,rgba(165,180,252,.42) 0%,rgba(165,180,252,.15) 42%,rgba(165,180,252,0) 70%)}
.fundo{position:absolute;inset:0}
.topo{position:absolute;left:70px;right:70px;top:64px;height:64px;display:flex;align-items:center;gap:18px;z-index:20}
.topo .g{width:64px;height:64px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center}.topo img{width:34px}
.topo .n{font-size:26px;font-weight:600;line-height:1.15}.topo .n span{display:block;font-size:21px;font-weight:300;color:#666}.topo .p{margin-left:auto;font-size:26px;font-weight:500}
h1{position:absolute;left:70px;right:70px;top:180px;font-size:88px;line-height:1.05;letter-spacing:-2.4px;font-weight:300;z-index:10}h1 b{color:#3730A3}
.sub{position:absolute;left:70px;font-size:38px;line-height:1.32;color:#555;z-index:10}.sub b{color:#111}
.v{background:linear-gradient(140deg,#fff,#EBEEFF);border:2px solid #fff;box-shadow:0 30px 70px rgba(55,48,163,.17),0 4px 14px rgba(55,48,163,.09),inset 0 -2px 10px rgba(165,180,252,.3)}
.roxo{background:linear-gradient(140deg,#5B54D6,#3730A3);color:#fff;border:2px solid rgba(255,255,255,.55);box-shadow:0 30px 60px rgba(55,48,163,.34),inset 0 2px 0 rgba(255,255,255,.35)}
.obj{position:absolute;filter:drop-shadow(0 34px 34px rgba(55,48,163,.24))}
.bl{position:absolute;border-radius:44px;padding:32px 38px;font-size:38px;line-height:1.3;z-index:5}
'''
JS = '''const tl=gsap.timeline({paused:true}),D=%s,$=s=>[...document.querySelectorAll(s)];
tl.fromTo('.linha',{clipPath:'inset(0 100%% 0 0)'},{clipPath:'inset(0 0%% 0 0)',duration:1.6,ease:'power2.inOut'},0);
$('[data-sobe]').forEach(e=>tl.from(e,{y:70,opacity:0,duration:.55,ease:'power3.out'},+e.dataset.sobe));
$('[data-pop]').forEach(e=>tl.from(e,{scale:.5,opacity:0,duration:.5,ease:'back.out(1.8)'},+e.dataset.pop));
$('[data-aparece]').forEach(e=>tl.from(e,{opacity:0,duration:.35},+e.dataset.aparece));
$('[data-boia]').forEach(e=>tl.to(e,{y:-34,rotation:3,duration:D/4,yoyo:true,repeat:3,ease:'sine.inOut'},0));
$('[data-digita]').forEach(e=>{const f=e.dataset.digita,o={n:0},u=()=>{e.textContent=f.slice(0,Math.round(o.n))};u();tl.to(o,{n:f.length,duration:+e.dataset.d,ease:'none',onUpdate:u},+e.dataset.t)});
%s
tl.to({},{duration:.01},D-.01);window.__timelines={main:tl};if(location.hash==='#fim')tl.progress(1);'''

def fundo(i, luz):
    random.seed(40 + i)
    q = ''.join(f'<rect x="{x*135}" y="{y*135}" width="135" height="135" fill="#3730A3" fill-opacity="{random.choice([.012,.02,.03])}"/>'
                for x in range(8) for y in range(10) if random.random() < .4)
    x0 = (i - 1) * 1080
    return (f'<svg class="fundo" viewBox="0 0 1080 1350">{q}</svg><div class="luz" style="left:{luz[0]}px;top:{luz[1]}px"></div>'
            f'<svg class="fundo linha" viewBox="{x0} 0 1080 1350"><path d="{LINHA}" fill="none" stroke="#3730A3" stroke-width="5" stroke-linecap="round"/></svg>')

ESCURO = '''#root,html,body{background:#3730A3}#root{color:#fff}.topo .g{background:#fff}.topo .g img{filter:invert(1)}.topo .n span{color:#C7CBFF}
h1 b,.ey{color:#A5B4FC}.sub{color:#D9DCFF}.sub b{color:#fff}.fundo rect{fill:#fff}.fundo path{stroke:#A5B4FC}.v{color:#111}.v b{color:#3730A3}
.luz{background:radial-gradient(circle,rgba(165,180,252,.45) 0%,rgba(165,180,252,.14) 42%,rgba(165,180,252,0) 70%)}'''

def slide(i, dur, corpo, js='', luz=(40, 400), css=''):
    if i % 2 == 0: css += ESCURO
    topo = ('<div class="topo"><div class="g"><img src="assets/icone.svg"></div><div class="n">omeusite.online<span>Sites por assinatura</span></div>'
            f'<div class="p">{i:02d}/{N:02d}</div></div>')
    (A / f's{i:02d}.html').write_text(
        '<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1350"/><script src="vendor/gsap.min.js"></script>'
        f'<style>{CSS}{css}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1350">'
        f'{fundo(i, luz)}{topo}{corpo}</div><script>{JS % (dur, js)}</script></body></html>', encoding='utf-8')

ey = lambda n: f'<div class="ey">Erro {n}</div>'
EY = '.ey{position:absolute;left:70px;top:168px;font-size:28px;font-weight:500;letter-spacing:5px;text-transform:uppercase;color:#3730A3}h1{top:222px}'
seta = '<svg class="a" style="right:70px;top:1226px" width="70" height="44" fill="none" stroke="#3730A3" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 22h60M46 4l18 18-18 18"/></svg>'

# 1 · capa
slide(1, 6, '''<div class="a" data-boia style="left:220px;top:235px"><img class="obj" style="position:static;width:640px" src="assets/mapa.png"></div>
<h1 style="top:800px;font-size:96px;line-height:1.04;letter-spacing:-3px">3 erros que<br><b>escondem</b> sua<br>empresa no<br><b>Google Maps</b></h1>
<div class="sub" style="top:1230px">Veja se algum deles está no seu perfil.</div>''' + seta, luz=(40, 0))

# 2 · erro 1
slide(2, 6, ey(1) + '''<h1>Não <b>verificar</b><br>o perfil.</h1>
<div class="a" data-boia style="left:250px;top:460px"><img class="obj" data-pop=".3" style="position:static;width:580px" src="assets/selo.png"></div>
<div class="a v" data-sobe="1.2" style="left:70px;top:1080px;width:940px;border-radius:48px;padding:38px 46px;font-size:40px;line-height:1.32;z-index:5">Sem verificação, suas <b>fotos e posts não aparecem</b> para o público, e você <b>não consegue responder</b> avaliações.</div>''',
 luz=(40, 300), css=EY)

# 3 · erro 2
def par(y, bom, ruim, t):
    return (f'<div class="a" style="left:70px;right:70px;top:{y}px;display:flex;align-items:center;justify-content:space-between;z-index:5">'
            f'<div class="roxo pil" data-pop="{t}">{bom}</div><div class="q" data-aparece="{t+.3}">é melhor que</div><div class="cinza pil" data-pop="{t+.5}">{ruim}</div></div>')
slide(3, 6, ey(2) + '''<h1>Usar uma categoria<br><b>genérica</b>.</h1>
<div class="a" data-boia style="left:330px;top:450px"><img class="obj" data-pop=".3" style="position:static;height:470px" src="assets/etiquetas.png"></div>'''
 + par(980, 'Pizzaria', 'Restaurante', 1.1) + par(1140, 'Ortodontista', 'Clínica', 2.2), luz=(300, 300),
 css=EY + '.pil{border-radius:70px;padding:26px 34px;font-size:42px;font-weight:500;white-space:nowrap;width:340px;text-align:center}.cinza{color:#777;background:linear-gradient(140deg,#F6F6F8,#E6E6EC);border:2px solid #fff;box-shadow:0 20px 44px rgba(0,0,0,.08)}.q{font-size:30px;color:#555}')

# 4 · erro 3
def linha(nome, cheio, t):
    m = (f'<div class="m roxo" data-pop="{t+.6}"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg></div>'
         if cheio else '<div class="m vazio"></div>')
    return f'<div class="ln" data-aparece="{t}"><span class="{"" if cheio else "falta"}">{nome}</span>{m}</div>'
slide(4, 6, ey(3) + '''<h1>Deixar o perfil<br><b>pela metade</b>.</h1>
<div class="sub" style="top:440px;width:940px">Preencha horários, serviços, descrição e fotos suas.</div>
<div class="a v" data-sobe=".3" style="left:120px;top:530px;width:840px;border-radius:56px;padding:20px 56px;z-index:5">''' + linha('Horários', 1, .7) + linha('Serviços', 1, 1.1) + linha('Descrição', 0, 1.5) + linha('Fotos suas', 0, 1.9) + '''</div>
<div class="sub" style="top:1140px;width:940px">Segundo o Google, <b>informação completa aumenta a chance de aparecer</b>.</div>''', luz=(40, 420),
 css=EY + '.ln{height:135px;display:flex;align-items:center;justify-content:space-between;font-size:50px;border-bottom:2px solid #E4E5EE}.ln:last-child{border:0}.falta{color:#888}.m{width:68px;height:68px;border-radius:50%;display:flex;align-items:center;justify-content:center}.vazio{border:4px dashed #A5B4FC}')

# 5 · chamada
slide(5, 6, '''<h1>Confira o seu<br>perfil <b>inteiro</b>.</h1>
<div class="sub" style="top:400px;width:940px">Receba o guia completo, com o <b>checklist para dar uma nota</b> ao seu perfil.</div>
<div class="a" data-boia style="left:310px;top:540px"><img class="obj" data-pop=".3" style="position:static;height:430px" src="assets/lupa.png"></div>
<div class="a v" style="left:70px;top:1030px;width:940px;height:136px;border-radius:68px;display:flex;align-items:center;padding:0 22px 0 24px;gap:24px;z-index:6">
<div style="width:92px;height:92px;border-radius:50%;background:linear-gradient(140deg,#DDE2FF,#A5B4FC)"></div><div style="flex:1;font-size:60px;letter-spacing:1px"><b data-digita="MAPS" data-t=".8" data-d="1"></b><span id="car"></span></div>
<div id="pub" class="roxo" style="border-radius:46px;padding:22px 38px;font-size:38px;font-weight:500">Publicar</div></div>
<div class="a" style="left:70px;right:70px;top:1204px;text-align:center;font-size:42px;color:#555;z-index:6">Comenta <b class="r">MAPS</b> que a gente te manda.</div>''',
 "tl.to('#car',{opacity:0,duration:.02,yoyo:true,repeat:9,repeatDelay:.4},1.9);tl.to('#pub',{scale:1.09,duration:.25,yoyo:true,repeat:3,ease:'sine.inOut'},2.4);", luz=(40, 300),
 css='#car{display:inline-block;width:4px;height:60px;background:#3730A3;margin-left:8px;vertical-align:-8px}')
