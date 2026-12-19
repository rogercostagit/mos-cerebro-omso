"""Carrossel "Bertioga" (@omeusite.online), estilo 1 escuro, 1080x1350, 6 slides, layouts próprios (grade, ranking, passos).

py -3 gerar.py        →  slides/bertioga-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/bertioga-02..06.mp4 (a capa fica PNG: a imagem some no thumbnail se animar)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401
from PIL import Image  # noqa: E402

base.SLUG, base.TOTAL, base.IMG = 'bertioga', 6, os.path.join(PASTA, 'imagens')
ROXO = '#3730A3'
_RECORTE = Image.open(os.path.join(PASTA, 'imagens', 'bertioga-recorte.png'))


def cena(x, y, w, fade=None):
    h = round(w * _RECORTE.height / _RECORTE.width)
    im = _RECORTE.resize((w, h), Image.LANCZOS)
    c = f'<image href="{b64img(im, "PNG")}" x="{x}" y="{y}" width="{w}" height="{h}"'
    if fade:
        i = uid('fd')
        a, b = fade
        c = (f'<defs><linearGradient id="{i}g" x1="0" x2="0" y1="{a}" y2="{b}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity="{1 if a > b else 0}"/>'
             f'<stop offset="1" stop-color="#fff" stop-opacity="{0 if a > b else 1}"/></linearGradient><mask id="{i}m"><rect x="0" y="0" width="1080" height="1350" fill="url(#{i}g)"/></mask></defs>') + c + f' mask="url(#{i}m)"'
    return c + '/>'


S = {}

# 01 · Capa
c = fundo(1) + G('img', cena(-90, 90, 1260))
c += G('eyebrow', t1('BERTIOGA, SP', 80, 960, 'r', 22, ACC, extra='letter-spacing="4"'))
t, y = titulo([('Quem chega a Bertioga |', 'm', WHITE), ('começa a procurar pelo ', 'm', WHITE), ('celular.', 'f', ACC)], 1040, 66, 78)
c += G('tit', t) + autor_rodape()
S['01'] = c

# 02 · O forte
c = fundo(2)
t, y = titulo([('Um forte do século 16 |', 'm', WHITE), ('vigia o ', 'm', WHITE), ('canal.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('O Forte de São João protege a entrada do canal de Bertioga desde o início da colonização e é um dos cartões-postais da cidade.', 's', BODY)], y + 70)
c += G('corpo', s) + G('img', cena(30, y + 20, 1020, fade=(y + 150, y + 30))) + cabecalho(2)
S['02'] = c

# 03 · O visitante pesquisa tudo
c = fundo(3)
t, y = titulo([('Todo visitante |', 'm', WHITE), ('pesquisa antes de ', 'm', WHITE), ('chegar.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Onde comer, onde ficar, o que fazer: ', 's', BODY), ('tudo começa na busca.', 'r', WHITE)], y + 70)
c += G('corpo', s)
TILES = [('utensils', 'Onde comer'), ('bed-double', 'Onde ficar'), ('compass', 'O que fazer'), ('sailboat', 'Passeio de barco'), ('shopping-bag', 'Compras'), ('waves', 'Lazer na praia')]
th, tg, ty0 = 190, 22, y + 60
for n, (ic, rot) in enumerate(TILES):
    xx, yy = 80 + (n % 2) * 476, ty0 + (n // 2) * (th + tg)
    c += G(f'tile{n + 1}', card(xx, yy, 444, th), caixinha(xx + 80, yy + th / 2, ic, ACC, 88, 40), t1(rot, xx + 150, yy + th / 2 + 12, 'r', 30, WHITE))
c += cabecalho(3)
S['03'] = c

# 04 · Quem aparece é escolhido
c = fundo(4)
t, y = titulo([('Quem não aparece |', 'm', WHITE), ('não é ', 'm', WHITE), ('escolhido.', 'f', ACC)], 320)
c += G('tit', t)
LINHAS = [('1', 'Pousada Maré Mansa', 'Bertioga, SP · com site'), ('2', 'Restaurante Sabor do Canal', 'Bertioga, SP · com site')]
y0, alto, gap = y + 80, 205, 30
for n, (num, nome, sub) in enumerate(LINHAS):
    yy = y0 + n * (alto + gap)
    c += G(f'lin{n + 1}', card(80, yy, 920, alto), f'<rect x="124" y="{yy + alto / 2 - 36}" width="72" height="72" rx="20" fill="#0C0C0C" stroke="{LINE}" stroke-width="2"/>',
           t1(num, 160, yy + alto / 2 + 14, 'b', 40, ACC, 'middle'), t1(nome, 230, yy + alto / 2 - 4, 'r', 36, WHITE), t1(sub, 230, yy + alto / 2 + 36, 's', 26, BODY))
yy = y0 + 2 * (alto + gap)
c += G('lin3', f'<rect x="80" y="{yy}" width="920" height="{alto}" rx="28" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="14 12"/>',
       lucide('store', 160, yy + alto / 2, 54, MUTED, 2), t1('Seu negócio', 230, yy + alto / 2 - 4, 'r', 36, BODY), t1('ainda sem site: ninguém vê', 230, yy + alto / 2 + 36, 's', 26, MUTED))
c += cabecalho(4)
S['04'] = c

# 05 · Como funciona
c = fundo(5)
t, y = titulo([('Simples assim: |', 'm', WHITE), ('três ', 'm', WHITE), ('passos.', 'f', ACC)], 320)
c += G('tit', t)
PASSOS = [('Você conta sobre o negócio', 'serviços, fotos e como atender'), ('A gente monta o site', 'com a cara do seu negócio'), ('Seu site no ar', 'em até 48 horas')]
ph, pg = 225, 30
py0 = y + 70
c += f'<rect x="150" y="{py0 + 105}" width="3" height="{2 * (ph + pg)}" fill="{LINE}"/>'
for n, (rot, sub) in enumerate(PASSOS):
    yy = py0 + n * (ph + pg)
    c += G(f'passo{n + 1}', card(80, yy, 920, ph), f'<circle cx="152" cy="{yy + ph / 2}" r="44" fill="#0C0C0C" stroke="{ACC}" stroke-width="2.5"/>',
           t1(str(n + 1), 152, yy + ph / 2 + 18, 'b', 50, ACC, 'middle'), t1(rot, 235, yy + ph / 2 - 4, 'r', 38, WHITE), t1(sub, 235, yy + ph / 2 + 40, 's', 28, BODY))
c += cabecalho(5)
S['05'] = c

# 06 · Fecho
c = fundo(6) + G('img', cena(190, 170, 700))
t, y = titulo([('Seu negócio em Bertioga, |', 'm', WHITE), ('no ar em até 48 horas.', 'f', ACC)], 860, 60, 72, 540, 960, 'center')
c += G('tit', t)
s, y = rico([('Conheça os planos em omeusite.online.', 's', BODY)], 540, y + 70, 900, 34, 48, 'center')
c += G('corpo', s)
cta, tw = 'Escolha seu plano', larg('Escolha seu plano', 'b', 44)
ty = y + 110
x0 = 540 - (tw + 70) / 2
c += G('pincel', pincelada(x0 - 22, x0 + tw + 92, ty + 30, 26, cor=ROXO))
c += G('cta', t1(cta, x0, ty, 'b', 44, WHITE), lucide('arrow-right', x0 + tw + 42, ty - 15, 46, WHITE, 2.4)) + cabecalho(6)
S['06'] = c

render(S, PASTA)

ANIM = {
    '02': {'img': ('zoom', 0.2, 1.2)},
    '03': {f'tile{i}': ('sobe', 0.2 + 0.25 * (i - 1), 0.6) for i in range(1, 7)},
    '04': {'lin1': ('sobe', 0.2, 0.6), 'lin2': ('sobe', 0.6, 0.6), 'lin3': ('sobe', 1.2, 0.6)},
    '05': {f'passo{i}': ('sobe', 0.2 + 0.4 * (i - 1), 0.6) for i in (1, 2, 3)},
    '06': {'img': ('zoom', 0.2, 1.2), 'pincel': ('abre', 3.2, 0.8), 'cta': ('aparece', 3.0, 0.5)},
}
if '--mp4' in sys.argv:
    mp4(S, ANIM, PASTA)
