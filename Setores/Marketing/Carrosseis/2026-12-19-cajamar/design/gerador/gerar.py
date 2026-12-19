"""Carrossel "Cajamar" (@omeusite.online), estilo 1 em versão CLARA, 1080x1350, 6 slides.

py -3 gerar.py        →  slides/cajamar-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/cajamar-02..06.mp4 (a capa fica PNG: a imagem some no thumbnail se animar)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401
from PIL import Image  # noqa: E402

# versão clara: as funções de base.py leem estas cores na hora de desenhar
LUZ, DARK, SOFT, ROXO, LAV = '#F7F6FB', '#1B1A33', '#5B5A73', '#3730A3', '#E3E1F5'
base.SLUG, base.TOTAL, base.IMG = 'cajamar', 6, os.path.join(PASTA, 'imagens')
base.FUNDO, base.WHITE, base.BODY = LUZ, DARK, SOFT
_IMG = Image.open(os.path.join(PASTA, 'imagens', 'cajamar-museu.jpeg')).convert('RGB').point(lambda v: min(255, round(v * 255 / 238)))  # branco quase-puro vira puro: some a borda da foto no multiply


def cena(x, y, w):
    """Imagem do museu: o fundo é branco puro, então 'multiply' a funde ao fundo claro sem recorte."""
    h = round(w * _IMG.height / _IMG.width)
    return f'<image href="{b64img(_IMG.resize((w, h), Image.LANCZOS), "JPEG")}" x="{x}" y="{y}" width="{w}" height="{h}" style="mix-blend-mode:multiply"/>'


def fundo_l():
    return ('<defs><radialGradient id="gl" cx="0.85" cy="0.05" r="0.7"><stop offset="0" stop-color="#C7C3F2" stop-opacity="0.55"/>'
            '<stop offset="1" stop-color="#F7F6FB" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1350" fill="url(#gl)"/>')


def cab(k):
    return G('cab', avatar(120, 104, 40), t1('omeusite.online', 180, 100, 'b', 30, DARK), t1('Sites por assinatura', 180, 132, 's', 22, SOFT),
             t1(f'{k:02d}/06', 1000, 112, 'b', 28, DARK, 'end'))


def rodape():
    return G('rodape', avatar(108, 1276, 28), t1('omeusite.online', 150, 1272, 'b', 24, DARK), t1('Sites por assinatura', 150, 1298, 's', 18, SOFT),
             lucide('arrow-right', 976, 1280, 44, DARK, 2))


def pixels(x, y, w, h, i, lado=16, gap=5):
    """Quadradinhos do estilo 1 em tons de lavanda, no canto direito da caixa e sumindo para a esquerda."""
    import random as _r
    rnd = _r.Random(i)
    x0 = x + w * 0.45
    q = ''
    for yy in range(int(y) + 6, int(y + h), lado + gap):
        for xx in range(int(x + w) - 6 - lado, int(x0), -(lado + gap)):
            if rnd.random() < 0.28:
                continue
            q += (f'<rect class="q" data-v="{rnd.randint(1, 3)}" data-w="{rnd.uniform(0.4, 0.9):.2f}" x="{xx}" y="{yy}" width="{lado}" height="{lado}" rx="3" '
                  f'fill="#{rnd.choice(["E6E3F8", "DEDAF5", "D6D2F1", "EDEAFA", "E1DDF6"])}"/>')
    return (f'<defs><linearGradient id="{i}g" x1="{x0}" x2="{x + w}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#fff"/></linearGradient><mask id="{i}m"><rect x="{x0}" y="{y}" width="{x + w - x0}" height="{h}" fill="url(#{i}g)"/></mask></defs>'
            f'<g clip-path="url(#{i})" mask="url(#{i}m)">{q}</g>')


def cx(x, y, w, h, r=30, fill='#FFFFFF', borda=LAV):
    i = uid('sh')
    return (f'<defs><filter id="{i}f" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#3730A3" flood-opacity="0.12"/></filter>'
            f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" filter="url(#{i}f)"/>' + pixels(x, y, w, h, i) +
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{borda}" stroke-width="2"/>')


def bolinha(cx_, cy, nome, cor=ROXO, fundo='#ECEAFB', tam=76, ic=36):
    return f'<rect x="{cx_ - tam / 2}" y="{cy - tam / 2}" width="{tam}" height="{tam}" rx="22" fill="{fundo}"/>' + lucide(nome, cx_, cy, ic, cor, 2.2)


def tit(runs, y, **k):
    return titulo(runs, y, **k)


S = {}

# 01 · Capa
c = fundo_l() + G('img', cena(-50, 100, 1180))
c += G('eyebrow', t1('CAJAMAR, SP', 80, 995, 'r', 22, ROXO, extra='letter-spacing="4"'))
t, y = tit([('Cajamar guarda a memória. |', 'm', DARK), ('Seu negócio precisa de ', 'm', DARK), ('site.', 'f', ROXO)], 1090, size=66, lh=74)
c += G('tit', t)
S['01'] = c

# 02 · A Casa da Memória
c = fundo_l()
t, y = tit([('Um casarão que conta |', 'm', DARK), ('a história da ', 'm', DARK), ('cidade.', 'f', ROXO)], 320)
c += G('tit', t)
s, y = corpo([('O Museu Municipal Casa da Memória funciona num casarão do início do século passado. Guarda documentos, fotos e obras que contam a história de Cajamar.', 's', SOFT)], y + 70)
c += G('corpo', s) + G('img', cena(-20, y + 40, 1120)) + cab(2)
S['02'] = c

# 03 · Busca no celular
c = fundo_l()
t, y = tit([('Hoje, quem procura |', 'm', DARK), ('começa pelo ', 'm', DARK), ('celular.', 'f', ROXO)], 320)
c += G('tit', t)
s, y = corpo([('Maquiadora, salão, oficina: o cliente pesquisa ', 's', SOFT), ('antes de sair de casa.', 'r', DARK)], y + 70)
c += G('corpo', s)
cy = y + 70
c += G('busca', cx(80, cy, 920, 600),
       f'<rect x="120" y="{cy + 36}" width="840" height="88" rx="44" fill="#F1F0FA" stroke="{LAV}" stroke-width="2"/>',
       lucide('search', 175, cy + 80, 36, ROXO, 2.4), t1('maquiadora perto de mim', 220, cy + 91, 's', 32, DARK))
RES = [('Fabiane Grance', 'Maquiadora · Cajamar, SP'), ('Ateliê Face Linda', 'Maquiagem · Cajamar, SP'), ('Studio Rosa Nude', 'Maquiagem e noivas · Cajamar, SP')]
for n, (nome, sub) in enumerate(RES):
    yy = cy + 175 + n * 135
    c += G(f'res{n + 1}', bolinha(165, yy + 36, 'map-pin', tam=64, ic=30), t1(nome, 220, yy + 28, 'r', 32, DARK), t1(sub, 220, yy + 64, 's', 24, SOFT),
           lucide('chevron-right', 950, yy + 36, 34, '#A9A7C9', 2.2))
c += cab(3)
S['03'] = c

# 04 · Sem site x com site
c = fundo_l()
t, y = tit([('Sem site, seu negócio |', 'm', DARK), ('fica fora da ', 'm', DARK), ('conversa.', 'f', ROXO)], 320)
c += G('tit', t)
LISTA = [('Sem site', '#B42318', 'x', ['Só aparece para quem já conhece', 'Endereço e horário espalhados por aí', 'O cliente desiste e chama outro']),
         ('Com site', '#16794C', 'check', ['Endereço, serviços e horário num só lugar', 'Botão de WhatsApp à mão do cliente', 'Atende até quando você está fechado'])]
y0 = y + 70
for n, (rot, cor, ic, itens) in enumerate(LISTA):
    yy = y0 + n * 370
    c += G(f'bloco{n + 1}', cx(80, yy, 920, 340), t1(rot, 130, yy + 74, 'b', 38, cor), lucide(ic, 940, yy + 62, 44, cor, 3),
           *[t1(it, 130, yy + 150 + k * 66, 'r', 31, DARK) + f'<circle cx="112" cy="{yy + 140 + k * 66}" r="6" fill="{cor}"/>' for k, it in enumerate(itens)])
c += cab(4)
S['04'] = c

# 05 · Tudo incluso
c = fundo_l()
t, y = tit([('Tudo isso, numa |', 'm', DARK), ('mensalidade ', 'm', DARK), ('fixa.', 'f', ROXO)], 320)
c += G('tit', t)
s, y = corpo([('Você cuida do negócio. ', 'r', DARK), ('A gente cuida do site.', 's', SOFT)], y + 70)
c += G('corpo', s)
TILES = [('layout-template', 'Site profissional', 'com a cara do seu negócio'), ('server', 'Hospedagem', 'o site sempre no ar'),
         ('message-circle', 'Botão de WhatsApp', 'o cliente chama direto'), ('life-buoy', 'Suporte', 'ajuda quando você precisar')]
ty0, th, tg = y + 70, 340, 28
for n, (ic, rot, sub) in enumerate(TILES):
    xx, yy = 80 + (n % 2) * 476, ty0 + (n // 2) * (th + tg)
    c += G(f'tile{n + 1}', cx(xx, yy, 444, th), bolinha(xx + 70, yy + 100, ic, tam=96, ic=46), t1(rot, xx + 36, yy + 224, 'b', 32, DARK), t1(sub, xx + 36, yy + 268, 's', 24, SOFT))
c += cab(5)
S['05'] = c

# 06 · Fecho
c = fundo_l() + G('img', cena(140, 150, 800))
t, y = tit([('Seu negócio em Cajamar, |', 'm', DARK), ('no ar em até 48 horas.', 'f', ROXO)], 900, size=60, lh=72, x=540, maxw=960, align='center')
c += G('tit', t)
s, y = rico([('Conheça os planos em omeusite.online.', 's', SOFT)], 540, y + 70, 900, 34, 48, 'center')
c += G('corpo', s)
cta, tw = 'Escolha seu plano', larg('Escolha seu plano', 'b', 44)
ty = y + 110
x0 = 540 - (tw + 70) / 2
c += G('pincel', pincelada(x0 - 22, x0 + tw + 92, ty + 30, 26, cor='#B9B4EE'))
c += G('cta', t1(cta, x0, ty, 'b', 44, DARK), lucide('arrow-right', x0 + tw + 42, ty - 15, 46, DARK, 2.4)) + cab(6)
S['06'] = c

S['01'] = S['01'] + cab(1) + rodape()
render(S, PASTA)

ANIM = {
    '02': {'img': ('sobe', 0.3, 0.8)},
    '03': {'busca': ('sobe', 0.2, 0.6), **{f'res{i}': ('sobe', 0.9 + 0.3 * (i - 1), 0.6) for i in (1, 2, 3)}},
    '04': {'bloco1': ('sobe', 0.2, 0.6), 'bloco2': ('sobe', 0.9, 0.6)},
    '05': {f'tile{i}': ('sobe', 0.2 + 0.3 * (i - 1), 0.6) for i in range(1, 5)},
    '06': {'img': ('zoom', 0.2, 1.2), 'pincel': ('abre', 3.2, 0.8), 'cta': ('aparece', 3.0, 0.5)},
}
if '--mp4' in sys.argv:
    mp4(S, ANIM, PASTA)
