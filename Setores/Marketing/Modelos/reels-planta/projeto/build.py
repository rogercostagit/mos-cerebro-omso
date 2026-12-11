"""Reels "site grátis no seu domínio" (@rogercostadev), parte 2 do Mailflare. 1080x1920, estilo planta técnica:
fundo azul-marinho com grade, cada prancha desliza para o lado, tudo em traço branco que se desenha no tempo da fala,
cotas com medidas, frase em Albert Sans 300 com destaque em Fraunces azul (#1295FB), régua de progresso no topo.

python build.py  ->  index.html (HyperFrames) e sfx.json (efeitos para a mixagem)
"""
import json, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
LUC = r'C:\Users\Roger Costa\mos-recursos\icones\lucide'
AZUL = '#1295FB'
PAL0 = json.load(open(os.path.join(AQUI, 'fonte', 'palavras-final.json'), encoding='utf-8'))
DUR_VOZ = float(open(os.path.join(AQUI, 'fonte', 'dur-voz.txt')).read())
DUR = round(DUR_VOZ + 2.9, 2)
# correções da transcrição: o que ele falou de fato, com os nomes certos (todas as ocorrências)
CORR = [(('cloud', 'code'), ['Claude', 'Code']), (('a', 'yacht'), ['A', 'IA']), (('hospede',), ['hospeda']),
        (('email',), ['e-mail']), (('meu', 'site'), ['MEUSITE'])]


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))


PAL = [dict(p) for p in PAL0]
for k, v in CORR:
    achou, i = False, 0
    while i < len(PAL):
        if [norm(p['w']) for p in PAL[i:i + len(k)]] == list(k):
            a, b = PAL[i]['t'], PAL[i + len(k) - 1]['f']
            pont = re.search(r'[^\w]*$', PAL[i + len(k) - 1]['w']).group(0)
            novo = v[:-1] + [v[-1] + pont]
            passo = (b - a) / len(novo)
            PAL[i:i + len(k)] = [{'w': w, 't': round(a + j * passo, 3), 'f': round(a + (j + 1) * passo, 3)} for j, w in enumerate(novo)]
            achou, i = True, i + len(novo)
        else:
            i += 1
    if not achou:
        raise SystemExit(f'correção não achada: {k}')
NW = [norm(p['w']) for p in PAL]


def idx(frase, k=0):
    alvo = [norm(x) for x in frase.split()]
    achados = [i for i in range(len(NW)) if NW[i:i + len(alvo)] == alvo]
    if len(achados) <= k:
        raise SystemExit(f'frase não achada: {frase}')
    return achados[k], len(alvo)


def W(frase, fim=False, k=0):
    i, n = idx(frase, k)
    return PAL[i + n - 1]['f'] if fim else PAL[i]['t']


def svg_arquivo(caminho, cor=None):
    s = open(caminho, encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '', s[s.index('<svg'):])
    return re.sub(r'<svg', '<svg width="100%" height="100%"' + (f' fill="{cor}"' if cor else ''), s, count=1)


def lucide(nome, cor='#fff', sw=2.0):
    s = open(os.path.join(LUC, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>')


LOGO = {
    'cloudflare': lambda: svg_arquivo(os.path.join(AQUI, 'midia/logos/cloudflare.svg'), '#F38020'),
    'claude': lambda: svg_arquivo(os.path.join(AQUI, 'midia/logos/claude.svg'), '#D97757'),
    'openai': lambda: svg_arquivo(os.path.join(AQUI, 'midia/logos/openai.svg'), '#FFFFFF'),
    'mailflare': lambda: '<img src="midia/logos/mailflare.png"/>',
}

SFX = []          # (arquivo, tempo, volume)


def O(id_, html, x, y, w, t, fx='sobe', z=2, som='clique2', vol=0.16, attrs=''):
    if som:
        SFX.append((som, t, vol))
    return (f'<div id="{id_}" class="o" style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}" data-fx="{fx}" data-t="{t:.3f}" '
            f'{attrs}>{html}</div>')


# ---------- desenho em traço (planta) ----------
def _tr(tag, attrs, t, d, az=False):
    return f'<{tag} class="traco{" az" if az else ""}" data-t="{t:.3f}" data-d="{d:.2f}" {attrs}/>'


def R(x, y, w, h, t, d=0.6, rx=14, az=False):
    return _tr('rect', f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"', t, d, az)


def L(x1, y1, x2, y2, t, d=0.3, az=False):
    return _tr('line', f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"', t, d, az)


def C(cx, cy, r, t, d=0.3, az=False):
    return _tr('circle', f'cx="{cx}" cy="{cy}" r="{r}"', t, d, az)


def P(dd, t, d=0.5, az=False):
    return _tr('path', f'd="{dd}"', t, d, az)


def TX(x, y, txt, t, size=30, cls='mono', anchor='start', cor='#fff'):
    return (f'<text class="{cls}" data-surge="{t:.3f}" x="{x}" y="{y}" font-size="{size}" fill="{cor}" '
            f'text-anchor="{anchor}">{txt}</text>')


def DW(id_, x, y, w, h, inner, t, som=None, vol=0.12, z=2):
    """Desenho: o container aparece seco em t; cada traço se desenha no próprio tempo."""
    return O(id_, f'<svg class="dw" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>', x, y, w, t, 'nada', z=z, som=som, vol=vol)


def navegador(w, h, t, d=0.7, url_y=None):
    """Janela de navegador em traço: moldura, barra com 3 bolinhas e a barra de endereço."""
    s = R(2, 2, w - 4, h - 4, t, d, 18)
    s += L(2, 70, w - 2, 70, t + d * 0.6, 0.3)
    s += ''.join(C(36 + i * 30, 36, 8, t + d * 0.6 + i * 0.05, 0.2) for i in range(3))
    s += R(140, 18, w - 170, 36, t + d * 0.8, 0.35, 18)
    return s


def wireframe(x, y, w, h, t, cor=False):
    """O site de uma página dentro do navegador (proporcional a w x h): topo, título, texto, botão e 3 cards. cor=True pinta o destaque."""
    Y = lambda f: round(y + h * f, 1)
    s = L(x, Y(.05), x + 90, Y(.05), t, 0.2) + ''.join(L(x + w - 200 + i * 70, Y(.05), x + w - 150 + i * 70, Y(.05), t + 0.05, 0.15) for i in range(3))
    s += L(x, Y(.22), x + w * 0.72, Y(.22), t + 0.15, 0.3, az=cor) + L(x, Y(.32), x + w * 0.5, Y(.32), t + 0.22, 0.25, az=cor)
    s += L(x, Y(.43), x + w * 0.8, Y(.43), t + 0.3, 0.2) + L(x, Y(.49), x + w * 0.62, Y(.49), t + 0.34, 0.2)
    s += R(x, Y(.56), min(220, w * .5), h * .11, t + 0.4, 0.3, h * .055, az=cor)
    cw = (w - 40) / 3
    s += ''.join(R(x + i * (cw + 20), Y(.76), cw, h * .24, t + 0.5 + i * 0.08, 0.35, 12) for i in range(3))
    return s


def cota(id_, x, y, w, rotulo, t, z=3):
    """Linha de cota com setas nas pontas e a medida no meio."""
    s = (L(0, 10, 0, 50, t, 0.15) + L(w, 10, w, 50, t, 0.15) + L(0, 30, w, 30, t + 0.1, 0.4)
         + P('M18 20 L0 30 L18 40', t + 0.1, 0.15) + P(f'M{w - 18} 20 L{w} 30 L{w - 18} 40', t + 0.4, 0.15))
    SFX.append(('swish', t, 0.1))
    return (O(id_ + '-l', f'<svg class="dw" width="{w}" height="60" viewBox="-4 0 {w + 8} 60">{s}</svg>', x, y, w, t, 'nada', z=z, som=None)
            + O(id_, f'<div class="cota mono">{rotulo}</div>', x, y + 6, w, t + 0.35, 'pop', z=z + 1, som='impacto_grave', vol=0.14))


def check(id_, x, y, t, tam=96):
    SFX.append(('check', t, 0.22))
    return O(id_, (f'<svg viewBox="0 0 44 44" width="{tam}" height="{tam}"><circle cx="22" cy="22" r="20" fill="{AZUL}"/>'
                   f'<path class="traco br" data-t="{t + 0.1:.3f}" data-d="0.3" d="M12 22.5 L19 29.5 L32 15" stroke-width="4.5"/></svg>'),
             x, y, tam, t, 'pop', z=6, som=None)


def mes(i):
    return ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'][i]


# ---------------- pranchas ----------------
CENAS = []   # (ini, fim, numero, nome, [(t, status)], [(frase de início, {destaques})], objetos)


def cena(ini, fim, num, nome, status, blocos, objs):
    CENAS.append((ini, fim, num, nome, status, blocos, objs))


T2, T3, T3B, T4 = W('Muitas'), W('No último'), W('Agora'), W('A Cloudflare')
T5, T6, T6B, T7 = W('Você só'), W('E não precisa saber'), W('A IA faz'), W('Comenta')

# 01 · a conta: boleto de hospedagem riscado, navegador vazio, cota R$ 0 / mês
t0 = 0.15
bol = (R(2, 2, 376, 516, t0, 0.8, 16) + TX(34, 70, 'hospedagem', t0 + 0.3, 40, 'bri') + TX(34, 110, 'plano de site', t0 + 0.4, 26)
       + L(34, 150, 346, 150, t0 + 0.5, 0.3) + TX(34, 200, 'vencimento', t0 + 0.55, 24) + TX(346, 200, 'todo mês', t0 + 0.6, 24, anchor='end')
       + TX(34, 250, 'valor', t0 + 0.65, 24) + TX(346, 250, 'R$ ••• / mês', t0 + 0.7, 24, anchor='end')
       + ''.join(L(34 + i * 13, 330, 34 + i * 13, 330 + (90 if i % 3 else 110), t0 + 0.7 + i * 0.01, 0.12) for i in range(24))
       + L(34, 480, 346, 480, t0 + 0.9, 0.3))
t_risca = W('pagar') + 0.1
risco = P('M-10 40 L390 480', t_risca, 0.35, az=True) + P('M390 40 L-10 480', t_risca + 0.18, 0.35, az=True)
SFX += [('swish', t_risca, 0.22), ('swish', t_risca + 0.18, 0.18)]
t_nav = W('site') - 0.05
cena(0.0, T2, '01', 'a conta', [(0.0, 'hospedagem?'), (W('empresa'), 'R$ 0 / mês')],
     [('Você', {'hospedagem'})],
     [DW('p1-bol', 110, 650, 380, 520, bol, t0, som='swish', vol=0.1),
      O('p1-ris', f'<svg class="dw" width="400" height="520" viewBox="0 0 380 520" style="overflow:visible">{risco}</svg>', 100, 650, 400, t_risca, 'nada', z=4, som=None),
      DW('p1-nav', 560, 690, 420, 440, navegador(420, 440, t_nav) + wireframe(40, 110, 340, 300, t_nav + 0.6), t_nav, som='swish', vol=0.1),
      cota('p1-cota', 110, 1250, 870, 'R$ 0 / mês', W('empresa') - 0.1)])

# 02 · hoje: 12 meses com mensalidade, visitas rente ao chão
t_cal = T2 + 0.2
t_tag = W('todo mês')
cal = ''.join(R(4 + (i % 4) * 215, 4 + (i // 4) * 150, 200, 130, t_cal + i * 0.04, 0.35, 12) + TX(24 + (i % 4) * 215, 44 + (i // 4) * 150, mes(i), t_cal + 0.2 + i * 0.04, 24)
              for i in range(12))
tags = ''.join(f'<span class="tag mono" style="left:{24 + (i % 4) * 215}px;top:{70 + (i // 4) * 150}px" data-pop="{t_tag + i * 0.07:.3f}">mensalidade</span>' for i in range(12))
SFX += [('clique2', t_tag + i * 0.07, 0.06) for i in range(0, 12, 2)]
t_vis = W('poucas') - 0.1
alt = [10, 6, 14, 8, 5, 12, 7, 9, 4, 11, 6, 8, 5, 10]
graf = (L(40, 20, 40, 290, t_vis, 0.3) + L(40, 290, 860, 290, t_vis + 0.1, 0.4) + TX(60, 30, 'visitas por dia', t_vis + 0.1, 24)
        + ''.join(R(70 + i * 56, 290 - h * 2, 34, h * 2, t_vis + 0.3 + i * 0.03, 0.2, 4, az=True) for i, h in enumerate(alt))
        + P('M40 40 L860 40', t_vis + 0.4, 0.4) + TX(860, 30, 'capacidade', t_vis + 0.5, 24, anchor='end', cor='rgba(255,255,255,.55)'))
cena(T2, T3, '02', 'hoje', [(T2, 'todo mês'), (W('poucas'), 'poucas visitas')],
     [('Muitas', {'todo', 'mês'}), ('uma plataforma', {'poucas', 'visitas'})],
     [O('p2-cal', f'<div style="position:relative"><svg class="dw" width="870" height="460" viewBox="0 0 870 460">{cal}</svg>{tags}</div>', 105, 630, 870, t_cal, 'nada', som='swish', vol=0.1),
      DW('p2-graf', 90, 1150, 900, 310, graf, t_vis, som='swish', vol=0.1)])

# 03 · parte 1: a caixa do Mailflare com check
t_cx = T3 + 0.15
caixa = (R(2, 2, 856, 536, t_cx, 0.7, 18) + L(2, 130, 858, 130, t_cx + 0.4, 0.3) + L(260, 130, 260, 538, t_cx + 0.45, 0.3)
         + ''.join(TX(40, 190 + i * 60, n, t_cx + 0.55 + i * 0.06, 26) for i, n in enumerate(['entrada', 'enviados', 'vendas@', 'suporte@']))
         + ''.join(C(310, 195 + i * 105, 22, t_cx + 0.6 + i * 0.12, 0.2) + L(350, 185 + i * 105, 800, 185 + i * 105, t_cx + 0.65 + i * 0.12, 0.25)
                   + L(350, 215 + i * 105, 680 - i * 60, 215 + i * 105, t_cx + 0.7 + i * 0.12, 0.25) for i in range(3)))
mf = f'<div class="mf"><div class="lg">{LOGO["mailflare"]()}</div><div><b>Mailflare</b><span class="mono">contato@suaempresa.com.br</span></div></div>'
cena(T3, T3B, '03', 'parte 1', [(T3, 'e-mail'), (W('gratuito'), 'e-mail ✓')],
     [('No último', {'e-mail'})],
     [DW('p3-cx', 110, 650, 860, 540, caixa, t_cx, som='swish', vol=0.1),
      O('p3-mf', mf, 140, 672, 800, t_cx + 0.35, 'aparece', z=3, som=None),
      O('p3-tag', '<span class="chip mono">parte 1</span>', 110, 1230, 300, t_cx + 0.6, 'pop', som=None),
      check('p3-ck', 880, 600, W('gratuito'))])

# 03 · parte 2: navegador vazio com "?" e o arquivo do prompt
t_n2 = T3B + 0.1
arq = (P('M2 2 L190 2 L258 70 L258 338 L2 338 Z', W('prompt'), 0.6) + P('M190 2 L190 70 L258 70', W('prompt') + 0.4, 0.2)
       + ''.join(L(34, 130 + i * 40, 226 - (i % 2) * 50, 130 + i * 40, W('prompt') + 0.5 + i * 0.05, 0.15) for i in range(5)))
cena(T3B, T4, '03', 'parte 2', [(T3B, 'site ?')],
     [('Agora', {'prompt', 'site'})],
     [DW('p3b-nav', 110, 700, 560, 520, navegador(560, 520, t_n2), t_n2, som='swish', vol=0.1),
      O('p3b-q', '<div class="interroga">?</div>', 110, 830, 560, t_n2 + 0.5, 'pop', som='impacto_grave', vol=0.12),
      O('p3-tag2', '<span class="chip mono">parte 2</span>', 110, 1260, 300, t_n2 + 0.6, 'pop', som=None),
      DW('p3b-arq', 720, 760, 262, 342, arq, W('prompt') - 0.05, som='whoosh_curto', vol=0.16),
      O('p3b-an', '<div class="mono rot">prompt-site.md</div>', 690, 1120, 330, W('prompt') + 0.5, 'aparece', som=None)])

# 04 · onde fica: Cloudflare, o site se desenha, R$ 0, ∞ visitas, https com check
t_cf = W('Cloudflare')
t_hos = W('hospeda')
nav4 = navegador(860, 520, T4 + 0.3) + wireframe(50, 105, 760, 385, t_hos)
SFX.append(('digitacao_1_5s', t_hos, 0.1))
t_seg = W('seguro') - 0.15
cena(T4, T5, '04', 'onde fica', [(T4, 'cloudflare'), (W('nada'), 'grátis'), (W('visita.'), '∞ visitas'), (t_seg, 'https')],
     [('A Cloudflare', {'cloudflare'}), ('Ela não', {'nada', 'visita'}), ('E é', {'seguro'})],
     [O('p4-cf', f'<div class="marcabox"><div class="lg">{LOGO["cloudflare"]()}</div><span>Cloudflare</span></div>', 110, 610, 600, t_cf, 'sobe', som='whoosh_curto', vol=0.18),
      DW('p4-nav', 110, 800, 860, 520, nav4, T4 + 0.3, som='swish', vol=0.1),
      O('p4-https', f'<div class="url mono"><span class="az">https://</span></div>', 260, 818, 600, t_seg, 'aparece', z=4, som=None),
      check('p4-ck', 900, 776, t_seg + 0.15, 70),
      cota('p4-c1', 110, 1360, 410, 'R$ 0', W('nada')),
      cota('p4-c2', 560, 1360, 410, '∞ visitas', W('visita.'))])

# 05 · 1 requisito: o domínio digitando; 12 meses e só um marcado
t_dom = W('domínio')
SFX.append(('digitacao_1_5s', t_dom, 0.16))
t_ano = W('uma vez')
cal5 = ''.join(R(4 + (i % 6) * 143, 4 + (i // 6) * 120, 128, 104, T5 + 0.3 + i * 0.03, 0.3, 12, az=(i == 0)) + TX(22 + (i % 6) * 143, 40 + (i // 6) * 120, mes(i), T5 + 0.5 + i * 0.03, 22)
               for i in range(12))
cena(T5, T6, '05', '1 requisito', [(T5, '1 requisito'), (t_ano, '1× por ano')],
     [('Você só', {'domínio'}), ('que você paga', {'uma', 'vez'})],
     [O('p5-url', (f'<div class="barra"><span class="mono az">https://</span><span class="mono" data-digita="suaempresa.com.br" data-t="{t_dom:.3f}" data-d="1.0"></span>'
                   f'<i class="car" data-t="{t_dom:.3f}"></i></div>'), 110, 660, 860, T5 + 0.1, 'sobe', som='whoosh_curto', vol=0.16),
      cota('p5-cota', 330, 810, 520, 'seu domínio', t_dom + 1.0),
      O('p5-cal', f'<svg class="dw" width="860" height="240" viewBox="0 0 860 240">{cal5}</svg>', 110, 980, 860, T5 + 0.3, 'nada', som=None),
      check('p5-ck', 78, 948, t_ano, 72),
      O('p5-tag', '<span class="chip grande mono">1× por ano</span>', 110, 1290, 500, t_ano + 0.2, 'pop', som='impacto_grave', vol=0.14)])

# 06 · a montagem (1): sem código, o prompt, Claude Code e Codex
t_prog = W('programar')
t_pre = W('Eu preparei')
arq6 = (P('M2 2 L190 2 L258 70 L258 338 L2 338 Z', t_pre, 0.6) + P('M190 2 L190 70 L258 70', t_pre + 0.4, 0.2)
        + ''.join(L(34, 130 + i * 40, 226 - (i % 2) * 50, 130 + i * 40, t_pre + 0.5 + i * 0.05, 0.15) for i in range(5)))
t_jog = W('jogar')
seta = P('M0 40 C 60 40, 80 40, 130 40', t_jog, 0.3) + P('M112 26 L132 40 L112 54', t_jog + 0.25, 0.15)
t_cl, t_cx6 = W('Claude'), W('Codex')
cena(T6, T6B, '06', 'a montagem', [(T6, 'sem código'), (t_pre, '1 prompt')],
     [('E não precisa', {'programar'}), ('Eu preparei', {'claude', 'code', 'codex'})],
     [O('p6-cod', '<span class="chip grande mono">&lt;/&gt; código</span>', 110, 630, 500, T6 + 0.1, 'pop', som='clique2', vol=0.14),
      O('p6-ris', f'<svg class="dw" width="360" height="100" viewBox="0 0 360 100">{P("M-6 50 L350 50", t_prog + 0.15, 0.3, az=True)}</svg>', 110, 630, 360, t_prog + 0.15, 'nada', z=4, som='swish', vol=0.2),
      DW('p6-arq', 110, 820, 262, 342, arq6, t_pre, som='whoosh_curto', vol=0.16),
      O('p6-an', '<div class="mono rot">prompt-site.md</div>', 80, 1180, 330, t_pre + 0.5, 'aparece', som=None),
      DW('p6-seta', 390, 930, 140, 80, seta, t_jog, som=None),
      O('p6-cl', f'<div class="marca2"><div class="lg">{LOGO["claude"]()}</div><span>Claude Code</span></div>', 560, 780, 420, t_cl, 'sobe', som='whoosh_curto', vol=0.18),
      O('p6-cx', f'<div class="marca2"><div class="lg">{LOGO["openai"]()}</div><span>Codex</span></div>', 560, 1010, 420, t_cx6, 'sobe', som='whoosh_curto', vol=0.18)])

# 06 · a montagem (2): perguntas da IA, o site ganha cor, no ar, passo a passo
t_per = W('pergunta') - 0.1
bal = ''.join(f'<div class="bal" data-entra="{t_per + i * 0.75:.3f}"><span class="mono" data-digita="{q}" data-t="{t_per + i * 0.75 + 0.15:.3f}" data-d="0.5"></span></div>'
              for i, q in enumerate(['nome da empresa?', 'tem fotos dos produtos?', 'tem site antigo?']))
SFX += [('digitacao_1_5s', t_per + i * 0.75 + 0.15, 0.08) for i in range(3)]
t_mon, t_ar, t_pas = W('monta'), W('coloca'), W('passo a passo')
nav6 = navegador(400, 470, T6B + 0.2) + wireframe(30, 100, 340, 340, t_mon, cor=True)
SFX.append(('swish', t_mon, 0.14))
passos = ''.join(f'<div class="ps" data-pop="{t_pas + i * 0.22:.3f}"><b>{i + 1}</b><span class="mono">{n}</span></div>'
                 for i, n in enumerate(['perguntas', 'monta', 'publica']))
SFX += [('clique2', t_pas + i * 0.22, 0.14) for i in range(3)]
cena(T6B, T7, '06', 'a montagem', [(T6B, 'perguntas'), (t_mon, 'montando'), (t_ar, 'no ar')],
     [('A IA faz', {'empresa'}), ('monta o site', {'no', 'ar'})],
     [O('p6b-bal', f'<div class="bals">{bal}</div>', 90, 640, 520, t_per, 'aparece', som=None),
      DW('p6b-nav', 600, 640, 400, 470, nav6, T6B + 0.2, som='swish', vol=0.1),
      O('p6b-ar', '<span class="noar mono"><i></i>no ar</span>', 640, 1140, 320, t_ar, 'pop', som='check', vol=0.22),
      O('p6b-ps', f'<div class="passos">{passos}</div>', 90, 1290, 900, t_pas - 0.05, 'aparece', som=None)])

# 07 · o prompt: comentário MEUSITE, Publicar acende, DM com o link
t_kw = W('MEUSITE')
t_pub = t_kw + 0.95
t_dm = W('envio') - 0.1
coment = (f'<div class="cbox"><img src="midia/roger.jpg"/><div class="txt"><span class="mono" data-digita="MEUSITE" data-t="{t_kw + 0.05:.3f}" data-d="0.55"></span>'
          f'<i class="car" data-t="{T7:.3f}"></i></div><span class="pub" data-acende="{t_pub:.3f}">Publicar</span></div>')
SFX += [('digitacao_1_5s', t_kw + 0.05, 0.12), ('clique', t_pub, 0.3)]
dm = (f'<div class="dm"><div class="cab"><img src="midia/roger.jpg"/><div><b>Roger Costa</b><span class="mono">mensagem</span></div></div>'
      f'<div class="msg" data-entra="{t_dm + 0.25:.3f}">Aqui está o prompt do site.<br/><span class="mono link">materiais.rogercosta.com.br</span></div></div>')
cena(T7, DUR, '07', 'o prompt', [(T7, 'comenta meusite')],
     [('Comenta', {'meusite'})],
     [O('p7-c', coment, 90, 660, 900, T7 + 0.1, 'sobe', som='whoosh_curto', vol=0.18),
      O('p7-dm', dm, 90, 900, 900, t_dm, 'sobe', som='whoosh_curto', vol=0.18)])

# ---------------- html ----------------
GRADE = ('<svg class="grade" viewBox="0 0 1080 1920" width="1080" height="1920">'
         + ''.join(f'<path d="M{x} 0 V1920" class="{"g2" if x % 120 == 0 else "g1"}"/>' for x in range(0, 1081, 30))
         + ''.join(f'<path d="M0 {y} H1080" class="{"g2" if y % 120 == 0 else "g1"}"/>' for y in range(0, 1921, 30)) + '</svg>')

html_cenas = ''
for i, (a, b, num, nome, status, blocos, objs) in enumerate(CENAS):
    inis = [W(f) if not (i == 0 and j == 0) else 0.0 for j, (f, _) in enumerate(blocos)]
    tbs = ''
    for j, (f, hl) in enumerate(blocos):
        ini = inis[j]
        fim = inis[j + 1] if j + 1 < len(blocos) else b
        i0 = idx(f)[0] if not (i == 0 and j == 0) else 0
        ws = [p for p in PAL[i0:] if p['t'] < fim - 0.02]
        hl = {norm(x) for x in hl}
        spans = ''.join(f'<span class="w{" k" if norm(p["w"]) in hl else ""}" data-t="{p["t"]:.3f}">{p["w"]}</span>' for p in ws)
        tbs += f'<div class="tb" data-ini="{ini:.3f}" data-fim="{fim:.3f}">{spans}</div>'
    sts = ''
    for j, (t, s) in enumerate(status):
        f = status[j + 1][0] if j + 1 < len(status) else (b + 0.5 if b < DUR else DUR)
        sts += f'<span class="mono" data-t="{max(t, a) + 0.1:.3f}" data-f="{f:.3f}">{s}</span>'
    hd = (f'<div class="hd"><div class="cap mono">prancha {num} · <b>{nome}</b></div><div class="st"><small class="mono">cota</small>{sts}</div>'
          f'<div class="lin"><em></em><em class="d"></em><i></i></div></div>')
    selo = (f'<div class="selo mono"><div><small>prancha</small>{num} / 07</div><div><small>rev.</small>a</div>'
            f'<div><small>data</small>08.12.26</div><div class="r"><small>desenho</small>roger costa · sites &amp; ia</div></div>')
    html_cenas += (f'<div class="cena" data-ini="{a:.3f}" data-fim="{b:.3f}">{GRADE}<div class="vinheta"></div><div class="marca">{num}</div>'
                   f'{hd}<div class="tit">{tbs}</div><div class="miolo">{"".join(objs)}</div>{selo}</div>')
    if i:
        SFX.append(('whoosh', a - 0.05, 0.14))

CSS = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read()
JS = open(os.path.join(AQUI, 'anima.js'), encoding='utf-8').read().replace('%DUR%', str(DUR))
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="vendor/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{html_cenas}
</div><script>{JS}</script></body></html>'''
open(os.path.join(AQUI, 'index.html'), 'w', encoding='utf-8').write(html)
json.dump(sorted(SFX, key=lambda s: s[1]), open(os.path.join(AQUI, 'sfx.json'), 'w'))
print(len(CENAS), 'pranchas,', len(SFX), 'efeitos, DUR', DUR)
for a, b, num, nome, *_ in CENAS:
    print(f'{a:6.2f}-{b:6.2f} {num} {nome}')
