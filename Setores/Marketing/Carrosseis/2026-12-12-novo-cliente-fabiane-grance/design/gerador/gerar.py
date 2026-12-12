"""Post "Novo cliente: Fabiane Grance" (@omeusite.online), estilo 2 (novo cliente), 1080x1350.

py -3 gerar.py  →  slides/novo-cliente-fabiane-grance-01.png e previa.png
Capturas do site (Desktop/fabiane-grance/site) em imagens/site-fabiane/: site.png 1440x860, celular.png 390x844 (2x), pagina-inteira.png.
"""
import os, sys

PASTA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'estilo-2', 'gerador'))
import novo_cliente as nc  # noqa: E402

nc.base.SLUG, nc.base.TOTAL, nc.base.IMG = 'novo-cliente-fabiane-grance', 1, os.path.join(PASTA, 'imagens')
SITE = os.path.join(PASTA, 'imagens', 'site-fabiane')

S = {'01': nc.capa('Fabiane Grance', SITE, 'Maquiadora e especialista em sobrancelhas em Cajamar. | Site novo, feito pela omeusite.online.')}
nc.render(S, PASTA)
