"""Carrossel "Site que conquista clientes" (@omeusite.online), estilo 1, 1080x1350, 6 slides.

py -3 gerar.py        →  slides/site-que-conquista-clientes-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/...-01..06.mp4 (na capa só o balão se mexe)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

base.SLUG, base.TOTAL, base.IMG = 'site-que-conquista-clientes', 6, os.path.join(PASTA, 'imagens')
ROXO = '#3730A3'
S = {}


def topo(k, num, linhas):
    c = fundo(k)
    if num:
        c += G('num', t1(num, 80, 232, 'r', 26, ACC, extra='letter-spacing="4"'))
    t, y = titulo(linhas, 320)
    return c + G('tit', t), y


def itens(c, y0, lista, alto=165, gap=24):
    for n, (ic, rot, sub) in enumerate(lista):
        yy = y0 + n * (alto + gap)
        yc = yy + alto / 2
        c += G(f'item{n + 1}', card(80, yy, 920, alto), G(f'ic{n + 1}', icone(ic, 146, yc, 80, ic, ACC)),
               t1(rot, 216, yc - 6, 'r', 36, WHITE), t1(sub, 216, yc + 34, 's', 26, BODY))
    return c


# 01 · Capa (fundo preto das imagens some no "lighten"; o balão é uma camada à parte, para flutuar)
bal = Image.open(os.path.join(PASTA, 'imagens', 'capa-balao.jpeg')).convert('RGB')
sil = bal.convert('L').point(lambda v: 255 if v > 30 else 0).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
ImageDraw.floodfill(sil, (0, 0), 128)  # o que o preenchimento de fora não alcança é o balão (inclui sombras internas)
sil = sil.point(lambda v: 0 if v == 128 else 235).filter(ImageFilter.GaussianBlur(1.2))  # 235: vidro quase opaco sobre a tela
bal.putalpha(sil)
bal = bal.crop(sil.point(lambda v: 255 if v > 100 else 0).getbbox())
bw = 385
bh = round(bw * bal.height / bal.width)
im = Image.open(os.path.join(PASTA, 'imagens', 'capa-celular-sem-balao.jpeg')).convert('RGB')
h = round(940 * im.height / im.width)
c = fundo(1)
c += ('<defs><linearGradient id="fdg" x1="0" x2="0" y1="660" y2="900" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/>'
      '<stop offset="1" stop-color="#000"/></linearGradient><mask id="fdm"><rect width="1080" height="1350" fill="url(#fdg)"/></mask></defs>')
c += f'<g mask="url(#fdm)" style="mix-blend-mode:lighten"><image href="{b64img(im.resize((940, h), Image.LANCZOS))}" x="70" y="-20" width="940" height="{h}"/>'
c += G('balao', f'<image href="{b64img(bal.resize((bw, bh), Image.LANCZOS), "PNG")}" x="472" y="352" width="{bw}" height="{bh}"/>') + '</g>'
t, y = titulo([('Seu site é bonito, |', 'm', WHITE), ('mas ninguém ', 'm', WHITE), ('chama?', 'f', ACC)], 960, 76, 88)
c += G('tit', t)
s, y = corpo([('3 coisas que um site precisa para conquistar clientes.', 's', BODY)], y + 70)
S['01'] = c + G('corpo', s) + autor_rodape()

# 02
c, y = topo(2, None, [('Bonito ', 'm', WHITE), ('não basta.', 'f', ACC)])
s, y = corpo([('Quem chega precisa ', 's', BODY), ('descobrir rápido:', 'r', WHITE)], y + 70)
c += G('corpo', s)
c = itens(c, y + 80, [('briefcase', 'O que você faz', 'e para quem'), ('shield-check', 'Por que confiar', 'sinais de que você existe e entrega'),
                      ('message-circle', 'Como falar com você', 'sem precisar procurar')], 190)
S['02'] = c + cabecalho(2)

# 03 · Primeira tela
c, y = topo(3, '01', [('Diga o que você faz na ', 'm', WHITE), ('primeira tela.', 'f', ACC)])
s, y = corpo([('Um modelo para começar:', 's', BODY)], y + 70)
c += G('corpo', s)
cy = y + 50
m, _ = rico([('[serviço] para [cliente] |', 'r', WHITE), ('em [cidade].', 'r', ACC)], 130, cy + 110, 820, 54, 72)
c += G('item1', card(80, cy, 920, 270), m)
c += G('item2', card(80, cy + 300, 920, 200), G('ic2', caixinha(160, cy + 400, 'triangle-alert', ACC)),
       t1('Se a frase serve para qualquer', 230, cy + 390, 's', 34, BODY), t1('empresa, ainda está vaga.', 230, cy + 436, 'r', 34, WHITE))
S['03'] = c + cabecalho(3)

# 04 · Celular
c, y = topo(4, '02', [('Funcione bem no ', 'm', WHITE), ('celular.', 'f', ACC)])
c = itens(c, 400, [('zoom-in', 'Texto que dá para ler', 'sem aproximar com os dedos'), ('pointer', 'Botão fácil de tocar', 'grande e separado dos outros'),
                   ('phone', 'Um toque e pronto', 'telefone liga e endereço abre o mapa')], 205, 28)
S['04'] = c + cabecalho(4)

# 05 · Confiança
c, y = topo(5, '03', [('Dê motivos para ', 'm', WHITE), ('confiar.', 'f', ACC)])
c = itens(c, 400, [('camera', 'Fotos suas', 'no lugar do banco de imagens'), ('star', 'Depoimentos verdadeiros', 'com nome e um detalhe concreto'),
                   ('building-2', 'Dados da empresa', 'CNPJ, endereço e horário')], 205, 28)
S['05'] = c + cabecalho(5)

# 06 · Fecho
c, y = topo(6, None, [('Faltam ', 'm', WHITE), ('5.', 'f', ACC)])
s, y = corpo([('Contato, velocidade, Google e mais, com um ', 's', BODY), ('checklist que dá nota', 'r', WHITE), (' para o seu site.', 's', BODY)], y + 70)
c += G('corpo', s)
cy = y + 70
for n, rot in enumerate(['Explique cada serviço', 'Deixe o contato a um toque', 'Seja rápido e seguro', 'Ajude o Google a entender você', 'Mantenha tudo em dia']):
    yy = cy + n * 92
    c += G(f'item{n + 1}', card(80, yy, 920, 76, 20, False), t1(f'{n + 4:02d}', 120, yy + 49, 'b', 28, ACC), t1(rot, 200, yy + 49, 's', 30, WHITE),
           lucide('lock', 950, yy + 38, 30, MUTED, 2))
tw = larg('Comenta SITE', 'b', 52)
ty = cy + 5 * 92 + 90
x0 = 540 - tw / 2
c += G('pincel', pincelada(x0 - 40, x0 + tw + 40, ty + 30, 26, cor=ROXO))
c += G('cta', t1('Comenta SITE', 540, ty, 'b', 52, WHITE, 'middle'))
c += G('sub', t1('que a gente te manda o guia completo.', 540, ty + 100, 's', 32, BODY, 'middle'))
S['06'] = c + cabecalho(6)

render(S, PASTA)

sobe = lambda n, ini, passo: {f'item{i}': ('sobe', ini + passo * (i - 1), 0.6) for i in range(1, n + 1)}
pops = lambda n, ini, passo: {f'ic{i}': ('pop', ini + passo * (i - 1), 0.5) for i in range(1, n + 1)}
ANIM = {
    '01': {'balao': ('flutua', 0, 1.5)},
    '02': {**sobe(3, 0.2, 0.5), **pops(3, 0.5, 0.5)},
    '03': {**sobe(2, 0.2, 1.1), 'ic2': ('pop', 1.7, 0.5)},
    '04': {**sobe(3, 0.2, 0.5), **pops(3, 0.5, 0.5)},
    '05': {**sobe(3, 0.2, 0.5), **pops(3, 0.5, 0.5)},
    '06': {**sobe(5, 0.2, 0.3), 'pincel': ('abre', 2.4, 0.8), 'cta': ('aparece', 2.2, 0.5), 'sub': ('aparece', 3.0, 0.5)},
}
if '--mp4' in sys.argv:
    mp4(S, ANIM, PASTA)
