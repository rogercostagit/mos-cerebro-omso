"""Carrossel "Novo cliente: Eleprotech Auto" (@omeusite.online), modelo case-01, 1080x1350, 5 slides.

py -3 gerar.py        →  slides/novo-cliente-eleprotech-auto-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/...-NN.mp4 (os 5; último quadro = PNG)
Capturas de https://eleprotechauto.com.br em imagens/site-eleprotech/ (site, celular, servicos, avaliacoes, sobre, contato).
"""
import os, sys

PASTA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'case-01', 'gerador'))
import novo_cliente as nc  # noqa: E402
from novo_cliente import WHITE, BODY, ACC  # noqa: E402

nc.base.SLUG, nc.base.TOTAL, nc.base.IMG = 'novo-cliente-eleprotech-auto', 5, os.path.join(PASTA, 'imagens')
SITE = os.path.join(PASTA, 'imagens', 'site-eleprotech')
R = 'eleprotechauto.com.br'

S = {
    '01': nc.capa('Eleprotech Auto', SITE, 'Mecânica e diagnóstico eletrônico em Cajamar. | Site novo, feito pela omeusite.online.', R),
    '02': nc.pagina(2, [('Do diagnóstico |', 'm', WHITE), ('à revisão completa.', 'f', ACC)],
                    [('Revisão, injeção, freio, suspensão e mais, cada serviço com botão de agendar. |', 's', BODY), ('O cliente chama direto no WhatsApp.', 'r', WHITE)],
                    SITE, 'servicos.png', R),
    '03': nc.pagina(3, [('A confiança de quem |', 'm', WHITE), ('já cuidou do carro.', 'f', ACC)],
                    [('Avaliações reais do Google, direto no site. |', 's', BODY), ('Quem chega já vê quem confia no Pablo.', 'r', WHITE)],
                    SITE, 'avaliacoes.png', R),
    '04': nc.pagina(4, [('Quem está |', 'm', WHITE), ('por trás do serviço.', 'f', ACC)],
                    [('O site apresenta o Pablo Prieto, especialista | em diagnóstico eletrônico. |', 's', BODY), ('E o jeito dele de trabalhar.', 'r', WHITE)],
                    SITE, 'sobre.png', R),
    '05': nc.cta(5),
}
nc.render(S, PASTA)
if '--mp4' in sys.argv:
    nc.mp4(S, {'01': nc.ANIM_CAPA, '02': nc.ANIM_PAGINA, '03': nc.ANIM_PAGINA, '04': nc.ANIM_PAGINA, '05': nc.ANIM_CTA}, PASTA)
