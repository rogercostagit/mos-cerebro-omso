"""Gera animacao/s01..s07.html (1080x1350). Abrir com #fim mostra o último quadro (usado nos PNG)."""
import json, random
from pathlib import Path
A = Path(__file__).parent.parent / 'animacao'
N = 7
# linha roxa contínua: um só desenho de 7560 px, cada slide mostra a sua janela
LINHA = ('M330 470 C520 620 860 420 1080 560 '                                             # 1
         'C1200 640 1230 560 1390 640 C1620 760 1980 660 1860 860 C1760 1030 1330 900 1390 1090 C1430 1230 1900 1080 2160 1190 '  # 2
         'C2340 1270 2460 1290 2660 1250 C2900 1200 3040 1290 3240 1270 '                      # 3
         'C3460 1250 3330 640 3640 700 C4010 770 3560 1080 3900 1010 C4160 960 4150 1240 4320 1262 '  # 4
         'C4600 1325 5100 1325 5400 1262 '                                                  # 5
         'C5560 1225 5640 1100 5800 1110 C6200 1130 6400 1040 6330 900 C6280 800 6400 850 6480 800 '                       # 6
         'C6700 680 6800 560 7020 640 C7300 740 7330 960 7090 1060')                        # 7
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
$('[data-sobe]').forEach(e=>tl.from(e,{y:70,opacity:0,duration:.55,ease:'power3.out'},+e.dataset.sobe));
$('[data-pop]').forEach(e=>tl.from(e,{scale:.5,opacity:0,duration:.5,ease:'back.out(1.8)'},+e.dataset.pop));
$('[data-aparece]').forEach(e=>tl.from(e,{opacity:0,duration:.35},+e.dataset.aparece));
$('[data-boia]').forEach(e=>tl.to(e,{y:-20,duration:D/4,yoyo:true,repeat:3,ease:'sine.inOut'},0));
$('[data-digita]').forEach(e=>{const f=e.dataset.digita,o={n:0},u=()=>{e.textContent=f.slice(0,Math.round(o.n))};u();tl.to(o,{n:f.length,duration:+e.dataset.d,ease:'none',onUpdate:u},+e.dataset.t)});
%s
tl.to({},{duration:.01},D-.01);window.__timelines={main:tl};if(location.hash==='#fim')tl.progress(1);'''

def fundo(i, luz):
    random.seed(40 + i)
    q = ''.join(f'<rect x="{x*135}" y="{y*135}" width="135" height="135" fill="#3730A3" fill-opacity="{random.choice([.012,.02,.03])}"/>'
                for x in range(8) for y in range(10) if random.random() < .4)
    x0 = (i - 1) * 1080
    return (f'<svg class="fundo" viewBox="0 0 1080 1350">{q}</svg><div class="luz" style="left:{luz[0]}px;top:{luz[1]}px"></div>'
            f'<svg class="fundo" viewBox="{x0} 0 1080 1350"><path d="{LINHA}" fill="none" stroke="#3730A3" stroke-width="5" stroke-linecap="round"/></svg>')

def slide(i, dur, corpo, js='', luz=(40, 400), css=''):
    topo = ('<div class="topo"><div class="g"><img src="assets/icone.svg"></div><div class="n">omeusite.online<span>Sites por assinatura</span></div>'
            f'<div class="p">{i:02d}/{N:02d}</div></div>')
    (A / f's{i:02d}.html').write_text(
        '<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1350"/><script src="vendor/gsap.min.js"></script>'
        f'<style>{CSS}{css}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1350">'
        f'{fundo(i, luz)}{topo}{corpo}</div><script>{JS % (dur, js)}</script></body></html>', encoding='utf-8')

# 1 · balão que "digita" sem parar
slide(1, 6, '''<div class="a" data-boia style="left:170px;top:165px;width:740px;height:690px"><img class="obj" src="assets/balao.png" style="width:740px">
<div class="a" style="left:172px;top:228px;display:flex;gap:44px;transform:rotate(-3deg)"><i class="d"></i><i class="d"></i><i class="d"></i></div></div>
<h1 style="top:900px;font-size:112px;letter-spacing:-3.4px">O cliente gostou,<br>mas não <b>chamou</b>?</h1>
<div class="sub" style="top:1168px;width:760px">O problema pode estar no botão de WhatsApp do seu site.</div>
<svg class="a" style="right:70px;top:1196px" width="70" height="44" fill="none" stroke="#3730A3" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 22h60M46 4l18 18-18 18"/></svg>''',
 "$('.d').forEach((e,k)=>tl.fromTo(e,{y:0,opacity:.55},{y:-34,opacity:1,duration:.3,yoyo:true,repeat:7,repeatDelay:.15,ease:'sine.inOut'},.25+k*.18));",
 luz=(40, 40), css='.d{display:block;width:92px;height:92px;border-radius:50%;background:linear-gradient(150deg,#fff,#E3E7FF);box-shadow:0 14px 26px rgba(40,34,130,.35)}')

# 2 · caminho sinuoso, cada passo mais apagado
def passo(n, img, x, y, h, tx, ty, txt, op, cor, t):
    return (f'<div class="a passo" data-op="{op}" data-t="{t}" style="left:{x}px;top:{y}px"><img style="height:{h}px;position:absolute;filter:brightness(0) invert(1)" src="assets/{img}.png"><img class="obj" style="height:{h}px;position:relative" src="assets/{img}.png"></div>'
            f'<div class="a" data-aparece="{t}" style="left:{tx}px;top:{ty}px;font-size:52px;line-height:1.12;letter-spacing:-1px;color:{cor};z-index:6"><b>{txt}</b></div>')
slide(2, 6, '<h1>Cada passo a mais é uma chance de <b>desistir</b>.</h1>'
 + passo(1, 'telefone', 150, 520, 260, 450, 500, 'Procurar<br>o telefone', 1, '#111', .3)
 + passo(2, 'agenda', 690, 720, 270, 380, 800, 'Salvar<br>o contato', .62, '#555', 1.2)
 + passo(3, 'lapis', 170, 980, 260, 480, 1010, 'Pensar no<br>que escrever', .34, '#767676', 2.1),
 "$('.passo').forEach(e=>{const t=+e.dataset.t;tl.from(e,{scale:.5,opacity:0,duration:.5,ease:'back.out(1.8)'},t);tl.to(e.lastChild,{opacity:+e.dataset.op,duration:.8},t+1);});",
 luz=(40, 420))

# 3 · celular com o site rolando; os botões acendem
bt = lambda c, t, s='': f'<div class="bt {c}" style="{s}">{t}</div>'
rot = lambda k, y, a, b, t: (f'<div class="a rot" data-t="{t}" style="left:70px;top:{y}px;width:400px;z-index:6"><div style="font-size:50px;letter-spacing:-1px;line-height:1.1"><b class="r">{a}</b></div><div style="font-size:34px;color:#555;margin-top:8px;line-height:1.25">{b}</div></div>')
slide(3, 7, '<h1>Um botão só<br>costuma ser <b>pouco</b>.</h1>'
 + rot(1, 560, 'No serviço', 'ao lado do que a pessoa acabou de ler', 2.0)
 + rot(2, 800, 'No fim da página', 'para quem leu tudo', 3.9)
 + rot(3, 1010, 'Flutuante', 'em todas as páginas', .4)
 + '''<div class="a cel v"><div class="tela"><div id="pag">
<div class="hero"><small>o site da empresa</small><strong>Clínica Sorriso</strong><i></i><i style="width:60%"></i></div>
<div class="foto"></div><div class="tx"><i></i><i></i><i style="width:50%"></i></div>
<div class="serv v"><strong>Clareamento dental</strong><i></i><i style="width:70%"></i>''' + bt('b1', 'Pedir preço') + '''</div>
<div class="fimp"><strong>Vamos conversar?</strong><i></i>''' + bt('b2', 'Agendar avaliação') + '''</div></div>
<div class="flut b3"><svg viewBox="0 0 24 24" width="50" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/></svg></div></div></div>''',
 '''tl.to('#pag',{y:-250,duration:1,ease:'power2.inOut'},1);tl.to('#pag',{y:-500,duration:1,ease:'power2.inOut'},2.9);
[['.b3',.4],['.b1',2],['.b2',3.9]].forEach(([s,t])=>{if(s!=='.b3')tl.from(s,{filter:'grayscale(1) opacity(.35)',duration:.3},t);tl.to(s,{scale:1.12,duration:.22,yoyo:true,repeat:3,ease:'sine.inOut'},t);});
$('.rot').forEach(e=>tl.from(e,{opacity:.22,duration:.35},+e.dataset.t));''', luz=(300, 380),
 css='''.cel{left:500px;top:440px;width:510px;height:960px;border-radius:76px;padding:20px;z-index:4;transform:rotate(2deg)}.tela{position:relative;width:100%;height:100%;border-radius:58px;overflow:hidden;background:#fff}
#pag{padding:44px 34px}#pag i{display:block;height:16px;border-radius:8px;background:#E4E5EE;margin-top:16px}#pag strong{display:block;font-size:40px;font-weight:500;letter-spacing:-.8px;line-height:1.1}#pag small{font-size:26px;color:#777;display:block;margin-bottom:10px}
.hero{height:200px}.foto{height:270px;border-radius:32px;background:linear-gradient(140deg,#DDE2FF,#A5B4FC 60%,#6E67D8)}.tx{height:130px;padding-top:10px}
.serv{border-radius:36px;padding:32px;margin:12px 0 34px;height:270px}.serv strong{font-size:36px!important;white-space:nowrap}.fimp{padding:26px 32px;height:330px}
.bt{display:inline-block;margin-top:26px;border-radius:40px;white-space:nowrap;padding:18px 30px;font-size:31px;font-weight:500;color:#fff;background:linear-gradient(140deg,#5B54D6,#3730A3);box-shadow:0 14px 26px rgba(55,48,163,.3)}
.flut{position:absolute;right:28px;bottom:80px;width:104px;height:104px;border-radius:50%;background:linear-gradient(140deg,#5B54D6,#3730A3);display:flex;align-items:center;justify-content:center;box-shadow:0 18px 34px rgba(55,48,163,.4)}''')

# 4 · dois botões gigantes
slide(4, 5, '''<h1>Escreva a <b>ação</b><br>no botão.</h1><div class="sub" style="top:392px"><b>“Clique aqui”</b> diz pouco. <b>“Pedir orçamento”</b> diz tudo.</div>
<div class="a" style="left:70px;top:560px;transform:rotate(-4deg)"><div class="cinza" data-pop=".2">Clique aqui</div></div>
<div class="a" style="left:120px;top:850px;transform:rotate(-4deg);z-index:5"><div id="cta" class="roxo" data-pop=".7">Pedir orçamento</div><div id="onda"></div></div>
<svg id="dedo" class="a" style="left:800px;top:1010px;z-index:8;filter:drop-shadow(0 16px 18px rgba(20,16,80,.35))" width="170" viewBox="0 0 24 24" fill="#fff" stroke="#111" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"><path d="M9 11.5V4.2a1.7 1.7 0 0 1 3.4 0v5.6l5.6 1.1c1.5.3 2.5 1.6 2.3 3.1l-.6 4.3A4.3 4.3 0 0 1 15.4 22h-2.6c-1.3 0-2.5-.6-3.3-1.6l-4.3-5.5a1.6 1.6 0 0 1 2.4-2.1L9 14Z"/></svg>''',
 '''tl.from('#dedo',{x:260,y:260,opacity:0,duration:.9,ease:'power3.out'},1.1);
[2.1,3.5].forEach(t=>{tl.to('#dedo',{scale:.88,transformOrigin:'40% 10%',duration:.13,yoyo:true,repeat:1},t);tl.to('#cta',{scale:.95,duration:.13,yoyo:true,repeat:1},t);
tl.fromTo('#onda',{opacity:.7,scale:1},{opacity:0,scale:1.16,duration:.7,ease:'power2.out',immediateRender:false},t+.13);});''', luz=(60, 460),
 css='''.cinza,#cta{border-radius:110px;white-space:nowrap;letter-spacing:-2px}.cinza{padding:48px 76px;font-size:84px;color:#777;background:linear-gradient(140deg,#F6F6F8,#E6E6EC);border:2px solid #fff;box-shadow:0 20px 44px rgba(0,0,0,.08)}
#cta{position:relative;padding:66px 84px;font-size:104px;font-weight:500}#onda{position:absolute;inset:0;border-radius:130px;border:6px solid #5B54D6;opacity:0;z-index:-1}''')

# 5 · a mesma conversa, dividida ao meio
slide(5, 7, '''<div class="a" style="left:0;top:470px;width:540px;height:880px;z-index:-1;background:#F3F3F5"></div><div class="a" style="left:540px;top:470px;width:540px;height:880px;z-index:-1;background:linear-gradient(180deg,#E9ECFF,#F6F7FF)"></div>
<h1>Deixe a primeira mensagem <b>pronta</b>.</h1>
<div class="sub" style="left:50px;top:510px">Sem ela</div><div class="sub r" style="left:590px;top:510px;color:#3730A3">Com ela</div>
<div class="bl g" data-pop=".3" style="right:590px;top:590px">oi</div>
<div class="bl v" data-sobe="1.1" style="left:50px;top:728px;width:380px">Olá! Como posso ajudar?</div>
<div class="bl g" data-pop="2" style="right:590px;top:916px;width:360px">queria saber o preço</div>
<div class="bl v" data-sobe="2.9" style="left:50px;top:1104px;width:340px">De qual serviço?</div>
<div class="bl roxo" data-pop="3.7" style="right:50px;top:590px;width:440px">Olá! Vim pelo site e quero um orçamento de <b>instalação</b>.</div>
<div class="bl v" data-sobe="4.7" style="left:590px;top:900px;width:420px">Oi! Qual é o seu bairro? <b>Já passo o valor.</b></div>''', luz=(400, 300),
 css='.g{background:#DEDEE4;color:#333}.bl{font-size:40px;font-weight:400}')

# 6 · três mensagens para copiar
def msg(x, y, w, rotulo, t, cls, txt):
    return (f'<div class="a" data-sobe="{t}" style="left:{x}px;top:{y}px;width:{w}px;z-index:5"><div style="font-size:32px;font-weight:500;color:#3730A3;margin:0 0 12px 34px">{rotulo}</div>'
            f'<div class="{cls}" style="border-radius:46px;padding:34px 42px;font-size:42px;line-height:1.28">{txt}</div></div>')
slide(6, 5, '<h1>Copie e <b>adapte</b>.</h1><div class="sub" style="top:292px">Salve este post para usar depois.</div>'
 + msg(70, 400, 740, 'Orçamento', .2, 'v', 'Olá! Vim pelo site e quero um orçamento de <b class="r">[serviço]</b>.')
 + msg(250, 665, 760, 'Agendamento', .8, 'roxo', 'Olá! Vim pelo site e quero agendar <b>[serviço]</b>. Quais horários vocês têm?')
 + msg(70, 985, 780, 'Dúvida', 1.4, 'v', 'Olá! Estava vendo <b class="r">[produto]</b> no site e fiquei com uma dúvida.'), luz=(40, 380))

# 7 · chamada
slide(7, 6, '''<h1>Falta criar o seu <b>link</b>.</h1>
<div class="sub" style="top:300px;width:900px">O guia tem o <b>gerador de link</b>, as <b>respostas automáticas</b> e um <b>checklist que dá nota</b>.</div>
<div class="a" data-boia style="left:300px;top:440px"><img class="obj" style="height:500px;position:static" src="assets/elos.png"></div>
<div class="a v" style="left:70px;top:1010px;width:940px;height:136px;border-radius:68px;display:flex;align-items:center;padding:0 22px 0 24px;gap:24px;z-index:6">
<div style="width:92px;height:92px;border-radius:50%;background:linear-gradient(140deg,#DDE2FF,#A5B4FC)"></div><div style="flex:1;font-size:60px;letter-spacing:1px"><b data-digita="WHATS" data-t=".8" data-d="1"></b><span id="car"></span></div>
<div id="pub" class="roxo" style="border-radius:46px;padding:22px 38px;font-size:38px;font-weight:500">Publicar</div></div>
<div class="a" style="left:70px;right:70px;top:1184px;text-align:center;font-size:42px;color:#555;z-index:6">Comenta <b class="r">WHATS</b> que a gente te manda.</div>''',
 "tl.to('#car',{opacity:0,duration:.02,yoyo:true,repeat:9,repeatDelay:.4},1.9);tl.to('#pub',{scale:1.09,duration:.25,yoyo:true,repeat:3,ease:'sine.inOut'},2.4);", luz=(40, 220),
 css='#car{display:inline-block;width:4px;height:60px;background:#3730A3;margin-left:8px;vertical-align:-8px}')
