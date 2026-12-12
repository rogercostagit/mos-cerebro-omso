"""Estilo 2 · Novo cliente (omeusite.online). Parte do estilo 1 (mesmo fundo, fontes, cabeçalho e animação) e acrescenta a CAPA "Novo cliente no ar".

Uso, a partir do gerar.py da pasta do carrossel:
    sys.path.insert(0, '<...>/Modelos/estilo-2/gerador'); import novo_cliente as nc
    S['01'] = nc.capa('Nome do negócio', 'imagens/site-cliente', 'Uma frase sobre o negócio, com fato real.')

A pasta de camadas do site tem 1440x860: ou `site.png` (captura única) ou 4 camadas
fundo.jpg, header.png, titulo.png, aside.png (para o site carregar no vídeo).
Com `celular.png` (captura 390x844) na mesma pasta, a capa mostra também o celular.
"""
import os, sys

_AQUI = os.path.dirname(os.path.abspath(__file__))  # nome próprio: o import * do base traz um AQUI do estilo 1
sys.path.insert(0, os.path.join(_AQUI, '..', '..', 'estilo-1', 'gerador'))
import base  # noqa: E402
from base import *  # noqa: E402,F401

_cache = {}


def _camada(pasta, nome):
    k = (pasta, nome)
    if k not in _cache:
        from PIL import Image
        _cache[k] = b64img(Image.open(os.path.join(pasta, nome)), 'JPEG' if nome.endswith('.jpg') else 'PNG')
    return _cache[k]


def navegador(x, y, w, pasta, rotulo, p='n'):
    """Janela de navegador com o site do cliente. Camadas animáveis: <p>car, <p>hdr, <p>foto, <p>tit, <p>txt (ou só <p>site)."""
    bar = round(w * 0.085)
    ch = w * 860 / 1440
    h = bar + ch
    r = 26 if w > 700 else 18
    k = bar / 70
    c = sombra(x, y, w, h, r) + card(x, y, w, h, r, False)
    c += f'<path d="M{x} {y + r} Q{x} {y} {x + r} {y} L{x + w - r} {y} Q{x + w} {y} {x + w} {y + r} L{x + w} {y + bar} L{x} {y + bar} Z" fill="#1C1C1C"/>'
    c += ''.join(f'<circle cx="{x + 36 * k + i * 26 * k}" cy="{y + bar / 2}" r="{8 * k}" fill="#3A3A3A"/>' for i in range(3))
    c += f'<rect x="{x + 130 * k}" y="{y + 20 * k}" width="{w - 260 * k}" height="{30 * k}" rx="{15 * k}" fill="#111"/>'
    tw = larg(rotulo, 's', 18 * k)
    c += lucide('lock', x + w / 2 - tw / 2 - 14 * k, y + bar / 2, 16 * k, MUTED) + t1(rotulo, x + w / 2 + 6 * k, y + bar / 2 + 6 * k, 's', 18 * k, MUTED, 'middle')
    cy, cid = y + bar, uid('nv')
    c += (f'<defs><clipPath id="{cid}"><path d="M{x} {cy} L{x + w} {cy} L{x + w} {y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} '
          f'L{x + r} {y + h} Q{x} {y + h} {x} {y + h - r} Z"/></clipPath></defs>')
    img = lambda nome: f'<image href="{_camada(pasta, nome)}" x="{x}" y="{cy}" width="{w}" height="{ch}" preserveAspectRatio="none"/>'
    if os.path.exists(os.path.join(pasta, 'site.png')):
        dentro = G(p + 'site', img('site.png'))
    else:
        m = w * 10 / 1440
        dentro = (f'<rect x="{x}" y="{cy}" width="{w}" height="{ch}" fill="#FFFFFF"/>'
                  f'<rect x="{x + m}" y="{cy + m}" width="{w - 2 * m}" height="{ch - 2 * m}" rx="{w * 24 / 1440}" fill="#2A2422"/>'
                  + G(p + 'foto', img('fundo.jpg')) + G(p + 'hdr', img('header.png')) + G(p + 'tit', img('titulo.png')) + G(p + 'txt', img('aside.png')))
    c += f'<g clip-path="url(#{cid})">{dentro}</g>'
    c += G(p + 'car', f'<rect x="{x}" y="{cy}" width="{w}" height="{max(3, 5 * k)}" fill="{ACC}" opacity="0"/>')
    return c


def anim_site(t0=0.3, p='n'):
    """Moldura parada; dentro, o site carrega: barra, menu, foto, título e texto (só para site em 4 camadas)."""
    return {p + 'car': ('carrega', t0, 1.1), p + 'hdr': ('aparece', t0 + 0.5, 0.5), p + 'foto': ('zoom', t0 + 1.0, 1.1),
            p + 'tit': ('sobe', t0 + 1.8, 0.7), p + 'txt': ('sobe', t0 + 2.2, 0.7)}


def selo(texto, cx, cy):
    """Pílula com ponto verde: 'Novo cliente no ar'."""
    tw = larg(texto, 'r', 28)
    w, h = tw + 96, 64
    x, y = cx - w / 2, cy - h / 2
    return (card(x, y, w, h, 32, False) + f'<circle cx="{x + 38}" cy="{cy}" r="16" fill="{VERDE}" opacity="0.22"/>'
            f'<circle cx="{x + 38}" cy="{cy}" r="8" fill="{VERDE}"/>' + t1(texto, x + 64, cy + 10, 'r', 28, WHITE))


def celular(x, y, w, arq, p='cel'):
    """Celular com a captura do site no celular (arq, proporção 390x844)."""
    from PIL import Image
    im = Image.open(arq)
    sw, pad = w - 20, 10
    sh = sw * im.height / im.width
    h, cid = sh + 2 * pad, uid('cl')
    return G(p, sombra(x, y, w, h, 40), f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="#0B0B0B" stroke="#2C2C2C" stroke-width="2"/>',
             f'<defs><clipPath id="{cid}"><rect x="{x + pad}" y="{y + pad}" width="{sw}" height="{sh}" rx="31"/></clipPath></defs>',
             f'<image href="{b64img(im, "PNG")}" x="{x + pad}" y="{y + pad}" width="{sw}" height="{sh}" preserveAspectRatio="none" clip-path="url(#{cid})"/>')


def capa(cliente, pasta_site, apoio, rotulo=None):
    """Capa 1080x1350: selo, navegador com o site do cliente (+ celular se houver celular.png), título '<cliente> agora está no ar.' e apoio. Parada (PNG)."""
    c = fundo(1) + G('selo', selo('Novo cliente no ar', 540, 130))
    cel = os.path.join(pasta_site, 'celular.png')
    if os.path.exists(cel):
        c += navegador(90, 205, 760, pasta_site, rotulo or cliente) + celular(780, 360, 220, cel)
    else:
        c += navegador(130, 215, 820, pasta_site, rotulo or cliente)
    t, y = titulo([(cliente + ' |', 'm', WHITE), ('agora está no ar.', 'f', ACC)], 935, 72, 84, 540, 960, 'center')
    c += G('tit', t)
    s, y = rico([(apoio, 's', BODY)], 540, y + 72, 900, 32, 46, 'center')
    return c + G('corpo', s) + autor_rodape()
