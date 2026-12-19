"""Carrossel "São Vicente" (@omeusite.online), estilo 1, 1080x1350, 6 slides.

py -3 gerar.py        →  slides/sao-vicente-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/sao-vicente-03..06.mp4 (a capa é PNG: a imagem vem do fade e animada some no thumbnail; 2 e 6 animam só a imagem)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401
from PIL import Image  # noqa: E402

base.SLUG, base.TOTAL, base.IMG = 'sao-vicente', 6, os.path.join(PASTA, 'imagens')
ROXO = '#3730A3'
_RECORTE = Image.open(os.path.join(PASTA, 'imagens', 'sao-vicente-recorte.png'))


def cena(x, y, w, fade=None):
    """Imagem de São Vicente (vidro fosco, recortada do branco) com largura w; fade = (de, ate) em y: some de cima para baixo ou ao contrário."""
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
c = fundo(1)
c += G('img', cena(-90, 90, 1260))
c += G('eyebrow', t1('SÃO VICENTE, SP', 80, 960, 'r', 22, ACC, extra='letter-spacing="4"'))
t, y = titulo([('A primeira vila do Brasil |', 'm', WHITE), ('também precisa de ', 'm', WHITE), ('site.', 'f', ACC)], 1040, 70, 82)
c += G('tit', t) + autor_rodape()
S['01'] = c

# 02 · 1532
c = fundo(2)
c += G('img', cena(0, 520, 1080, fade=(800, 620)))
t, y = titulo([('São Vicente |', 'm', WHITE), ('nasceu em ', 'm', WHITE), ('1532.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Fundada por Martim Afonso de Sousa, foi a primeira vila criada pelos portugueses no Brasil.', 's', BODY)], y + 70)
c += G('corpo', s) + cabecalho(2)
S['02'] = c

# 03 · A cidade se descobre pelo celular
c = fundo(3)
t, y = titulo([('Hoje, a cidade se descobre ', 'm', WHITE), ('pelo celular.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Quem visita a Ponte Pênsil ou mora aqui procura restaurante, salão e clínica ', 's', BODY), ('antes de sair de casa.', 'r', WHITE)], y + 70)
c += G('corpo', s)
cy = y + 80
c += G('busca', card(80, cy, 920, 430),
       f'<rect x="120" y="{cy + 40}" width="840" height="90" rx="45" fill="#0C0C0C" stroke="{LINE}" stroke-width="2"/>',
       lucide('search', 175, cy + 85, 36, ACC, 2.2), t1('restaurante em São Vicente', 220, cy + 96, 's', 32, WHITE))
RES = [('Sabor da Vila', 'R. Frei Gaspar, 40'), ('Cantinho do Mar', 'Av. Antonio Emmerick, 120'), ('Casa do Porto', 'R. XV de Novembro, 302')]
for n, (nome, rua) in enumerate(RES):
    yy = cy + 170 + n * 82
    c += G(f'res{n + 1}', caixinha(165, yy + 30, 'map-pin', ACC, 64, 30), t1(nome, 220, yy + 24, 'r', 30, WHITE), t1(rua, 220, yy + 56, 's', 24, BODY))
c += cabecalho(3)
S['03'] = c

# 04 · Quem não aparece
ITENS = [('utensils', 'Restaurantes e quiosques'), ('scissors', 'Salões e barbearias'),
         ('stethoscope', 'Clínicas e consultórios'), ('store', 'Lojas e prestadores de serviço')]
c = fundo(4)
t, y = titulo([('Quem não aparece, |', 'm', WHITE), ('fica de fora da busca.', 'f', ACC)], 320)
c += G('tit', t)
y0, alto, gap = 520, 165, 24
for n, (ic, rot) in enumerate(ITENS):
    yy = y0 + n * (alto + gap)
    yc = yy + alto / 2
    c += G(f'item{n + 1}', card(80, yy, 920, alto), G(f'ic{n + 1}', icone(ic, 80 + 26 + 40, yc, 80, ic, ACC)), t1(rot, 80 + 26 + 80 + 30, yc + 12, 'r', 38, WHITE))
c += cabecalho(4)
S['04'] = c

# 05 · Um site coloca seu negócio no mapa
c = fundo(5)
t, y = titulo([('Um site coloca |', 'm', WHITE), ('seu negócio no mapa.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Você cuida do negócio. ', 'r', WHITE), ('A gente cuida do site.', 's', BODY)], y + 70)
c += G('corpo', s)
PASSOS = [('map-pin', 'Endereço', 'onde o cliente encontra você'), ('clipboard-list', 'Serviços', 'o que você oferece, tudo à vista'),
          ('message-circle', 'Botão de WhatsApp', 'o cliente chama direto do site')]
ph = (1250 - y - 80 - 2 * 24) / 3
for n, (ic, rot, sub) in enumerate(PASSOS):
    py_ = y + 80 + n * (ph + 24)
    yc = py_ + ph / 2
    c += G(f'passo{n + 1}', card(80, py_, 920, ph), G(f'ic{n + 1}', caixinha(160, yc, ic, ACC)), t1(rot, 230, yc - 6, 'r', 36, WHITE), t1(sub, 230, yc + 32, 's', 26, BODY))
    c += G(f'ck{n + 1}', ok(930, yc, 22, ACC))
c += cabecalho(5)
S['05'] = c

# 06 · Fecho
c = fundo(6)
c += G('img', cena(190, 170, 700))
t, y = titulo([('Seu negócio em São Vicente, |', 'm', WHITE), ('no ar em até 48 horas.', 'f', ACC)], 860, 60, 72, 540, 960, 'center')
c += G('tit', t)
s, y = rico([('Conheça os planos em omeusite.online.', 's', BODY)], 540, y + 70, 900, 34, 48, 'center')
c += G('corpo', s)
cta = 'Escolha seu plano'
tw = larg(cta, 'b', 44)
ty = y + 110
x0 = 540 - (tw + 70) / 2
c += G('pincel', pincelada(x0 - 22, x0 + tw + 92, ty + 30, 26, cor=ROXO))
c += G('cta', t1(cta, x0, ty, 'b', 44, WHITE), lucide('arrow-right', x0 + tw + 42, ty - 15, 46, WHITE, 2.4))
c += cabecalho(6)
S['06'] = c

render(S, PASTA)

ANIM = {
    '02': {'img': ('zoom', 0.2, 1.2)},
    '03': {'busca': ('sobe', 0.2, 0.6), **{f'res{i}': ('sobe', 0.9 + 0.3 * (i - 1), 0.6) for i in (1, 2, 3)}},
    '04': {**{f'item{i}': ('sobe', 0.2 + 0.3 * (i - 1), 0.6) for i in range(1, 5)}, **{f'ic{i}': ('pop', 0.5 + 0.3 * (i - 1), 0.5) for i in range(1, 5)}},
    '05': {**{f'passo{i}': ('sobe', 0.2 + 0.35 * (i - 1), 0.6) for i in (1, 2, 3)}, **{f'ic{i}': ('pop', 0.5 + 0.35 * (i - 1), 0.5) for i in (1, 2, 3)},
           **{f'ck{i}': ('pop', 1.6 + 0.3 * (i - 1), 0.45) for i in (1, 2, 3)}},
    '06': {'img': ('zoom', 0.2, 1.2), 'pincel': ('abre', 3.2, 0.8), 'cta': ('aparece', 3.0, 0.5)},
}
if '--mp4' in sys.argv:
    mp4(S, ANIM, PASTA)
