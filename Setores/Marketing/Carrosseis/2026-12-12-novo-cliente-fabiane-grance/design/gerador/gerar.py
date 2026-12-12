"""Carrossel "Novo cliente: Fabiane Grance" (@omeusite.online), modelo case-01, 1080x1350, 4 slides.

py -3 gerar.py        →  slides/novo-cliente-fabiane-grance-NN.png e previa.png
py -3 gerar.py --mp4  →  slides/novo-cliente-fabiane-grance-NN.mp4 (os 4; último quadro = PNG)
Capturas do site (Desktop/fabiane-grance/site) em imagens/site-fabiane/: site.png, celular.png, pagina-inteira.png e os recortes servicos.png, agendamento.png.
"""
import os, sys

PASTA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(PASTA, '..', '..', 'Modelos', 'case-01', 'gerador'))
import novo_cliente as nc  # noqa: E402
from novo_cliente import WHITE, BODY, ACC  # noqa: E402

nc.base.SLUG, nc.base.TOTAL, nc.base.IMG = 'novo-cliente-fabiane-grance', 4, os.path.join(PASTA, 'imagens')
SITE = os.path.join(PASTA, 'imagens', 'site-fabiane')

S = {
    '01': nc.capa('Fabiane Grance', SITE, 'Maquiadora e especialista em sobrancelhas em Cajamar. | Site novo, feito pela omeusite.online.'),
    '02': nc.pagina(2, [('Serviços e valores, |', 'm', WHITE), ('tudo à vista.', 'f', ACC)],
                    [('A cliente escolhe o serviço, vê o valor e monta o agendamento. |', 's', BODY), ('Tudo confirmado direto com a Fabiane.', 'r', WHITE)],
                    SITE, 'servicos.png', 'Fabiane Grance'),
    '03': nc.pagina(3, [('Do serviço ao horário, |', 'm', WHITE), ('direto no WhatsApp.', 'f', ACC)],
                    [('Escolhe o serviço, agenda pelo WhatsApp e é atendida. |', 's', BODY), ('E ainda conhece a história da Fabiane.', 'r', WHITE)],
                    SITE, 'agendamento.png', 'Fabiane Grance'),
    '04': nc.cta(4),
}
nc.render(S, PASTA)
if '--mp4' in sys.argv:
    nc.mp4(S, {'01': nc.ANIM_CAPA, '02': nc.ANIM_PAGINA, '03': nc.ANIM_PAGINA, '04': nc.ANIM_CTA}, PASTA)
