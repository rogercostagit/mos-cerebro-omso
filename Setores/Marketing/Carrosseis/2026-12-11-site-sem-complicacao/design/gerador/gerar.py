"""Carrossel "Seu site no ar, sem complicação" (@omeusite.online), estilo 1, 1080x1350, 6 slides. Teste do estilo copiado do roger-os.

py -3 gerar.py        →  slides/site-sem-complicacao-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/site-sem-complicacao-02..06.mp4 (capa é PNG; título, texto e cabeçalho parados)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401

base.SLUG, base.TOTAL, base.IMG = 'site-sem-complicacao', 6, os.path.join(PASTA, 'imagens')
ROXO = '#3730A3'


SITE = os.path.join(PASTA, 'imagens', 'site-fabiane')  # camadas do hero do site da Fabiane Grance (cliente), capturadas em 1440x860
_cache = {}


def camada(nome):
    if nome not in _cache:
        from PIL import Image
        im = Image.open(os.path.join(SITE, nome))
        _cache[nome] = b64img(im, 'JPEG' if nome.endswith('.jpg') else 'PNG')
    return _cache[nome]


def nav_altura(w):
    return round(w * 0.085) + w * 860 / 1440


def navegador(x, y, w, p='n'):
    """Janela de navegador com o site da Fabiane Grance dentro, em camadas para animar:
    <p>car (barra de carregamento), <p>hdr (menu), <p>foto (foto do hero), <p>tit (título), <p>txt (texto e botões)."""
    bar = round(w * 0.085)
    ch = w * 860 / 1440
    h = bar + ch
    r = 26 if w > 700 else 18
    k = bar / 70
    c = sombra(x, y, w, h, r) + card(x, y, w, h, r, False)
    c += f'<path d="M{x} {y + r} Q{x} {y} {x + r} {y} L{x + w - r} {y} Q{x + w} {y} {x + w} {y + r} L{x + w} {y + bar} L{x} {y + bar} Z" fill="#1C1C1C"/>'
    c += ''.join(f'<circle cx="{x + 36 * k + i * 26 * k}" cy="{y + bar / 2}" r="{8 * k}" fill="#3A3A3A"/>' for i in range(3))
    pw = w - 260 * k
    c += f'<rect x="{x + 130 * k}" y="{y + 20 * k}" width="{pw}" height="{30 * k}" rx="{15 * k}" fill="#111"/>'
    tw = larg('Fabiane Grance', 's', 18 * k)
    c += lucide('lock', x + w / 2 - tw / 2 - 14 * k, y + bar / 2, 16 * k, MUTED) + t1('Fabiane Grance', x + w / 2 + 6 * k, y + bar / 2 + 6 * k, 's', 18 * k, MUTED, 'middle')
    cy = y + bar
    cid = uid('nv')
    c += (f'<defs><clipPath id="{cid}"><path d="M{x} {cy} L{x + w} {cy} L{x + w} {y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} '
          f'L{x + r} {y + h} Q{x} {y + h} {x} {y + h - r} Z"/></clipPath></defs>')
    # página em branco com o hero ainda vazio (o que aparece enquanto carrega)
    m = w * 10 / 1440
    esq = (f'<rect x="{x}" y="{cy}" width="{w}" height="{ch}" fill="#FFFFFF"/>'
           f'<rect x="{x + m}" y="{cy + m}" width="{w - 2 * m}" height="{ch - 2 * m}" rx="{w * 24 / 1440}" fill="#2A2422"/>')
    img = lambda nome: f'<image href="{camada(nome)}" x="{x}" y="{cy}" width="{w}" height="{ch}" preserveAspectRatio="none"/>'
    dentro = esq + G(p + 'foto', img('fundo.jpg')) + G(p + 'hdr', img('header.png')) + G(p + 'tit', img('titulo.png')) + G(p + 'txt', img('aside.png'))
    c += f'<g clip-path="url(#{cid})">{dentro}</g>'
    c += G(p + 'car', f'<rect x="{x}" y="{cy}" width="{w}" height="{max(3, 5 * k)}" fill="{ACC}" opacity="0"/>')
    return c


def anim_site(t0=0.3, p='n'):
    """Moldura parada; dentro, o site carrega: barra, menu, foto, título e texto."""
    return {p + 'car': ('carrega', t0, 1.1), p + 'hdr': ('aparece', t0 + 0.5, 0.5), p + 'foto': ('zoom', t0 + 1.0, 1.1),
            p + 'tit': ('sobe', t0 + 1.8, 0.7), p + 'txt': ('sobe', t0 + 2.2, 0.7)}


S = {}

# 01 · Capa: navegador com o site da Fabiane Grance (cliente) carregando; título e texto parados
c = fundo(1)
c += navegador(130, 170, 820)
t, y = titulo([('Seu site no ar, |', 'm', WHITE), ('sem complicação.', 'f', ACC)], 900, 72, 84, 540, 960, 'center')
c += G('tit', t)
s, y = rico([('O que vem na assinatura da omeusite.online.', 's', BODY)], 540, y + 72, 900, 32, 46, 'center')
c += G('corpo', s) + autor_rodape()
S['01'] = c

# 02 · A promessa (texto da landing)
c = fundo(2)
t, y = titulo([('Você cuida do negócio. |', 'm', WHITE), ('A gente cuida do site.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Site profissional, suporte de verdade e uma mensalidade que cabe no seu negócio.', 's', BODY),
              ('Sem susto no fim do mês.', 'r', WHITE)], y + 70)
nw = min(920, (1250 - y - 80) / (0.085 + 860 / 1440))
c += G('corpo', s) + navegador(540 - nw / 2, y + 80, nw) + cabecalho(2)
S['02'] = c

# 03 · O que vem nos dois planos
ITENS = [('site', 'smartphone', 'Site profissional', 'funciona no celular e no computador'),
         ('seguranca', 'shield-check', 'Hospedagem e segurança', 'certificado de segurança incluso'),
         ('whatsapp', 'message-circle', 'Botão de WhatsApp', 'o cliente chama direto do site'),
         ('suporte', 'life-buoy', 'Suporte de verdade', 'precisou de um ajuste? a gente resolve')]
c = fundo(3)
t, y = titulo([('O que vem |', 'm', WHITE), ('nos dois planos:', 'f', ACC)], 320)
c += G('tit', t)
y0, alto, gap, tam = 480, 160, 22, 80
for n, (arq, ic, rot, sub) in enumerate(ITENS):
    yy = y0 + n * (alto + gap)
    yc = yy + alto / 2
    c += G(f'item{n + 1}', card(80, yy, 920, alto), G(f'ic{n + 1}', icone(arq, 80 + 26 + tam / 2, yc, tam, ic, ACC)),
           t1(rot, 80 + 26 + tam + 30, yc - 6, 'r', 38, WHITE), t1(sub, 80 + 26 + tam + 30, yc + 32, 's', 26, BODY))
c += cabecalho(3)
S['03'] = c

# 04 · Os dois planos
c = fundo(4)
t, y = titulo([('Dois planos, |', 'm', WHITE), ('preço fixo por mês.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Mensalidade previsível. Cancele quando quiser.', 's', BODY)], y + 70)
c += G('corpo', s)
PLANOS = [('template', 'layout-template', 'Template Fixo', '97', 'Você escolhe um template profissional e troca pelas informações do seu negócio.'),
          ('layout', 'palette', 'Layout Adaptado', '150', 'Um layout de template adaptado ao seu negócio, com ajustes e atualizações mensais.')]
cy, cw, ch = y + 90, 450, 560
for n, (arq, ic, nome, preco, txt) in enumerate(PLANOS):
    cx = 80 + n * (cw + 20)
    tx, _ = rico([(txt, 's', BODY)], cx + 40, cy + 380, cw - 80, 28, 40)
    c += G(f'plano{n + 1}', card(cx, cy, cw, ch), G(f'ic{n + 1}', icone(arq, cx + 40 + 40, cy + 80, 80, ic, ACC)),
           t1(nome, cx + 40, cy + 190, 'r', 40, WHITE), tx)
    c += G(f'preco{n + 1}', t1('R$', cx + 40, cy + 300, 's', 30, BODY), t1(preco, cx + 40 + larg('R$', 's', 30) + 10, cy + 300, 'm', 84, WHITE),
           t1('/mês', cx + 40 + larg('R$', 's', 30) + 10 + larg(preco, 'm', 84) + 8, cy + 300, 's', 30, BODY))
c += cabecalho(4)
S['04'] = c

# 05 · Precisou de um ajuste?
c = fundo(5)
t, y = titulo([('Precisou de um ajuste? |', 'm', WHITE), ('A gente resolve.', 'f', ACC)], 320)
c += G('tit', t)
s, y = corpo([('Uma equipe próxima cuida do seu site.', 's', BODY), ('Você pede, a gente faz.', 'r', WHITE)], y + 70)
c += G('corpo', s)
PASSOS = [('send', 'Você pede', 'pelo WhatsApp ou pelo suporte'), ('wrench', 'A gente ajusta', 'texto, foto, horário, o que precisar'),
          ('globe', 'Seu site no ar', 'atualizado, sem você mexer em nada')]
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
c += G('nav', navegador(270, 190, 540))
t, y = titulo([('Conheça os planos |', 'm', WHITE), ('em omeusite.online.', 'f', ACC)], 820, 66, 78, 540, 960, 'center')
c += G('tit', t)
s, y = rico([('Do plano ao site no ar.', 's', BODY)], 540, y + 84, 900, 36, 50, 'center')
c += G('corpo', s)
cta = 'Escolha seu plano'
tw = larg(cta, 'b', 44)
ty = y + 120
x0 = 540 - (tw + 70) / 2
c += G('pincel', pincelada(x0 - 22, x0 + tw + 92, ty + 30, 26, cor=ROXO))
c += G('cta', t1(cta, x0, ty, 'b', 44, WHITE), lucide('arrow-right', x0 + tw + 42, ty - 15, 46, WHITE, 2.4))
c += cabecalho(6)
S['06'] = c

render(S, PASTA)

ANIM = {
    '02': anim_site(),
    '03': {**{f'item{i}': ('sobe', 0.2 + 0.3 * (i - 1), 0.6) for i in range(1, 5)}, **{f'ic{i}': ('pop', 0.5 + 0.3 * (i - 1), 0.5) for i in range(1, 5)}},
    '04': {'plano1': ('sobe', 0.2, 0.6), 'plano2': ('sobe', 0.6, 0.6), 'ic1': ('pop', 0.6, 0.5), 'ic2': ('pop', 1.0, 0.5),
           'preco1': ('pop', 1.3, 0.45), 'preco2': ('pop', 1.6, 0.45)},
    '05': {**{f'passo{i}': ('sobe', 0.2 + 0.35 * (i - 1), 0.6) for i in (1, 2, 3)}, **{f'ic{i}': ('pop', 0.5 + 0.35 * (i - 1), 0.5) for i in (1, 2, 3)},
           **{f'ck{i}': ('pop', 1.6 + 0.3 * (i - 1), 0.45) for i in (1, 2, 3)}},
    '06': {'nav': ('sobe', 0.1, 0.6), **anim_site(0.5), 'pincel': ('abre', 3.2, 0.8), 'cta': ('aparece', 3.0, 0.5)},
}
if '--mp4' in sys.argv:
    mp4(S, ANIM, PASTA)
