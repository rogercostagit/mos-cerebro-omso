"""Reels "4 sinais de que o seu site está espantando cliente" (@rogercostadev), estilo abas (cerebro: Modelos/reels-abas).
python build.py -> index.html (HyperFrames) e sfx.json (efeitos para a mixagem)"""
import json, os, re, unicodedata, random

AQUI = os.path.dirname(os.path.abspath(__file__))
LUC = r'C:\Users\Roger Costa\mos-recursos\icones\lucide'
K = '#A3E635'  # verde lime (pedido do Roger para este Reels)
PAL = json.load(open(os.path.join(AQUI, 'fonte', 'palavras-final.json'), encoding='utf-8'))
DUR_VOZ = round(PAL[-1]['f'] + 0.3, 2)
DUR = round(DUR_VOZ + 2.2, 2)
SFX = []


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))


# o que ele falou de fato
for i in range(len(PAL) - 1):
    if norm(PAL[i]['w']) == 'precisar' and norm(PAL[i + 1]['w']) == 'da':
        PAL[i]['w'], PAL[i + 1]['w'] = 'precisa', 'dar'
NW = [norm(p['w']) for p in PAL]


def W(frase, fim=False, k=0):
    alvo = [norm(x) for x in frase.split()]
    ach = [i for i in range(len(NW)) if NW[i:i + len(alvo)] == alvo]
    if len(ach) <= k:
        raise SystemExit(f'frase não achada: {frase}')
    i = ach[k]
    return PAL[i + len(alvo) - 1]['f'] if fim else PAL[i]['t']


def ic(nome, cor='#fff', sw=2.0, tam=None):
    s = open(os.path.join(LUC, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    st = f' style="width:{tam}px;height:{tam}px"' if tam else ''
    return (f'<svg viewBox="0 0 24 24"{st} fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>')


T0 = 0.0
T1, T2, T3, T4 = W('Primeiro'), W('Segundo'), W('Terceiro'), W('Quarto')
T5, TC = W('Faz o teste'), W('Achou algum')
TABS_IN = W('cada um')
ABAS = [('01', 'Celular', T1, T2), ('02', 'Demora', T2, T3), ('03', 'Contato', T3, T4),
        ('04', 'Info velha', T4, T5), ('05', 'O teste', T5, TC)]


def jan(nome, tag, corpo, t, y, h, extra=''):
    """Janela tipo app: três bolinhas, nome, etiqueta mono à direita."""
    SFX.append(('whoosh_curto', t, 0.16))
    return (f'<div class="jan e" data-t="{t:.3f}" style="top:{y}px;height:{h}px{extra}">'
            f'<div class="jb"><i></i><i></i><i></i><span>{nome}</span><em class="mono">{tag}</em></div>'
            f'<div class="jc">{corpo}</div></div>')


def cab(rot, tit, t):
    return (f'<div class="rot mono e" data-t="{t + 0.05:.3f}">{rot}</div>'
            f'<div class="tit e" data-t="{t + 0.12:.3f}">{tit}</div>')


CENAS = []

# ---------- gancho ----------
t = T0
gancho = (f'<div class="rot mono e" data-t="0.05" style="top:430px">sites para negócio local</div>'
          f'<div class="big e" data-t="0.1"><span class="n4">4</span><span>sinais</span></div>'
          f'<div class="tit grande e" data-t="{W("seu site"):.3f}">seu site está<br><b>espantando cliente</b></div>'
          f'<div class="fluxo e" data-t="{W("cliente"):.3f}"><span>cliente</span>{ic("arrow-right", "#777", 2, 34)}'
          f'<span class="k">seu site</span>{ic("arrow-right", "#777", 2, 34)}<span>foi embora</span></div>')
CENAS.append((T0, T1, gancho))

# ---------- 01 celular ----------
# site de computador inteiro dentro da tela, em 25%: o texto fica minúsculo
desk = ('<div class="desk">'
        '<div class="dk-nav"><b>Padaria do Bairro</b><span>Início</span><span>Cardápio</span><span>Encomendas</span><span>Sobre</span><span>Contato</span></div>'
        '<div class="dk-hero"><h1>Pão quentinho todo dia, feito do jeito de casa</h1>'
        '<p id="dk-p">Desde 1998 a gente acorda cedo para você tomar café com pão fresco. Encomendas de bolos, salgados e cestas '
        'para aniversários, reuniões e datas especiais. Retire na loja ou receba em casa no bairro.</p>'
        '<div class="dk-bt">Fazer encomenda</div></div>'
        '<div class="dk-img"><i></i><i></i><i></i></div>'
        '<div class="dk-cards">' + ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in [
            ('Pães', 'Francês, australiano, integral e de fermentação natural, saindo do forno a cada duas horas.'),
            ('Bolos', 'Bolos caseiros e de festa sob encomenda, com dois dias de antecedência.'),
            ('Cafés', 'Café da manhã e da tarde com mesa para você sentar e trabalhar.')]) + '</div>'
        '<div class="dk-enc"><h2>Encomendas da semana</h2>' + ''.join(f'<div class="dk-row"><span>{a}</span><span>{b}</span><b>{c}</b></div>' for a, b, c in [
            ('Bolo de cenoura com chocolate', 'serve 12 pessoas', 'sob consulta'), ('Cesta de café da manhã', 'para 2 pessoas', 'sob consulta'),
            ('Salgados para festa', 'cento', 'sob consulta'), ('Pão de fermentação natural', 'unidade', 'sob consulta')]) + '</div>'
        '<div class="dk-mapa"><div class="dk-m"></div><div><h3>Venha nos visitar</h3><p>Estacionamento na rua, entrada acessível e mesas na calçada.</p></div></div>'
        '<div class="dk-foot"><p>Rua das Flores, 120 · Centro · Aberto de segunda a sábado, das 6h às 20h · Domingo das 7h às 12h</p></div>'
        # contornos no tamanho do site (escalam junto)
        f'<svg class="ol" style="left:40px;top:300px;width:940px;height:185px"><rect class="traco" data-t="{W("pequeno"):.3f}" x="0" y="0" width="940" height="185" rx="22"/></svg>'
        f'<svg class="ol" style="left:40px;top:575px;width:1340px;height:455px"><rect class="traco" data-t="{W("torto"):.3f}" x="0" y="0" width="1340" height="455" rx="22"/></svg>'
        f'<svg class="ol" style="left:40px;top:1045px;width:1160px;height:330px"><rect class="traco" data-t="{W("torto"):.3f}" x="0" y="0" width="1160" height="330" rx="22"/></svg>'
        '</div>')
tela_ok = ('<div class="mob"><div class="mb-nav"><b>Padaria do Bairro</b><span><i></i><i></i><i></i></span></div>'
           '<div class="mb-hero"><h1>Pão quentinho todo dia</h1><p>Encomendas de bolos, salgados e cestas. Retire na loja ou receba em casa.</p>'
           '<div class="mb-bt">Pedir pelo WhatsApp</div><div class="mb-bt2">Ligar agora</div></div>'
           '<div class="mb-img"></div><div class="mb-inf">Aberto hoje · 6h às 20h</div></div>')
celular = (f'<div class="fone"><div class="notch"></div>'
           f'<div class="tela torta" data-fim="{W("E é pelo celular"):.3f}"><div class="zoomer" data-zoom="{W("zoom"):.3f}">{desk}</div></div>'
           f'<div class="tela ok" data-mostra="{W("E é pelo celular"):.3f}">{tela_ok}</div></div>'
           f'<div class="lado">'
           f'<div class="pil ruim e" data-t="{W("pequeno"):.3f}">{ic("x", "#FF6B5B", 3, 26)} pequeno</div>'
           f'<div class="pil ruim e" data-t="{W("torto"):.3f}">{ic("x", "#FF6B5B", 3, 26)} torto</div>'
           f'<div class="pil ruim e" data-t="{W("zoom"):.3f}">{ic("x", "#FF6B5B", 3, 26)} precisa de zoom</div>'
           f'<div class="pil sai e" data-t="{W("vai embora"):.3f}">{ic("log-out", "#fff", 2.2, 26)} cliente foi embora</div>'
           f'<div class="pil bom e" data-t="{W("pelo celular que"):.3f}">{ic("check", "#0b0b0b", 3, 26)} assim ele fica</div></div>')
c1 = cab('01 / no celular', 'abre no <b>celular</b>', T1) + jan('Seu site no celular', 'teste rápido', f'<div class="dupla">{celular}</div>', W('Abre o seu site'), 620, 820)
CENAS.append((T1, T2, c1))
for p in ['pequeno', 'torto', 'zoom']:
    SFX.append(('clique', W(p), 0.25))

# ---------- 02 demora ----------
dem = (f'<div class="nav"><div class="url mono">{ic("search", "#888", 2, 26)} seusite.com.br</div></div>'
       f'<div class="carr"><div class="spin" data-gira="{W("carregando"):.3f}">{ic("loader-circle", K, 2.4, 88)}</div>'
       f'<div class="barra"><i data-carrega="{W("carregando"):.3f}" data-ate="{W("Ninguém", True):.3f}"></i></div>'
       f'<div class="seg mono"><span data-conta="0,9" data-t="{W("carregando"):.3f}" data-d="{W("esperar", True) - W("carregando"):.2f}">0</span> s carregando…</div></div>')
lista = ''.join(f'<div class="res{" alvo" if i == 1 else ""}" {"data-acende=" + chr(34) + format(W("clica"), ".3f") + chr(34) if i == 1 else ""}>'
                f'<b>{n}</b><span class="mono">{u}</span></div>'
                for i, (n, u) in enumerate([('Seu negócio', 'seusite.com.br'), ('O concorrente', 'concorrente.com.br'),
                                            ('Outro da lista', 'outro.com.br')]))
c2 = (cab('02 / velocidade', 'a <b>demora</b>', T2)
      + jan('Abrindo o seu site', 'no 4G', dem, W('Se a página'), 640, 400)
      + jan('Resultados da busca', 'ele volta', f'<div class="lista">{lista}</div>'
            f'<div class="cur" data-cursor="{W("volta"):.3f}" data-clique="{W("clica"):.3f}">{ic("mouse-pointer-2", "#fff", 1.6, 60)}</div>',
            W('volta'), 1062, 390))
CENAS.append((T2, T3, c2))
SFX.append(('clique2', W('clica'), 0.35))

# ---------- 03 contato ----------
bal = (f'<div class="bal e" data-t="{W("Ele quer perguntar"):.3f}">vocês abrem sábado?</div>'
       f'<div class="bal r e" data-t="{W("não acha"):.3f}"><span class="mono">sem resposta</span> {ic("x", "#FF6B5B", 3, 24)}</div>')
botoes = (f'<div class="cadê e" data-t="{W("Terceiro"):.3f}">{ic("message-square-more", "#666", 2, 90)}<span>nenhum jeito de falar com você</span></div>'
          f'<div class="bts"><div class="bt zap pop" data-t="{W("WhatsApp"):.3f}">{ic("message-circle", "#fff", 2.4, 40)} WhatsApp</div>'
          f'<div class="bt lig pop" data-t="{W("telefone"):.3f}">{ic("phone", "#0b0b0b", 2.4, 38)} Ligar agora</div></div>')
c3 = (cab('03 / contato', 'cadê o <b>botão?</b>', T3)
      + jan('Seu site', 'o que falta', botoes, W('não tem como'), 640, 430)
      + jan('Seu cliente', 'quer perguntar', bal, W('Ele quer perguntar'), 1094, 356))
CENAS.append((T3, T4, c3))
SFX += [('clique', W('WhatsApp'), 0.3), ('clique', W('telefone'), 0.3)]

# ---------- 04 info velha ----------
linhas = [('clock', 'Horário', 'seg a sáb, 8h às 18h', W('Horário')), ('map-pin', 'Endereço', 'rua do endereço antigo', W('endereço')),
          ('tag', 'Preço', 'tabela de 2 anos atrás', W('preço'))]
info = ''.join(f'<div class="inf e" data-t="{t:.3f}">{ic(i, "#999", 2, 40)}<b>{n}</b><span>{v}<i class="risco" data-risca="{t + 0.35:.3f}"></i></span>'
               f'<em class="pop" data-t="{t + 0.4:.3f}">{ic("triangle-alert", "#FF6B5B", 2.4, 34)}</em></div>' for i, n, v, t in linhas)
placa = (f'<div class="placa pop" data-t="{W("encontra fechado"):.3f}"><div class="corda"></div><div class="pl">fechado</div></div>'
         f'<div class="pil sai e" data-t="{W("não volta"):.3f}" style="display:flex;margin:0 auto">{ic("log-out", "#fff", 2.2, 26)} e não volta</div>')
c4 = (cab('04 / informação velha', 'informação <b>velha</b>', T4)
      + jan('Seu site', 'desatualizado', info, W('Horário'), 640, 400)
      + jan('Na porta', 'o cliente chega', placa, W('O cliente vai até'), 1060, 400))
CENAS.append((T4, T5, c4))
for _, _, _, t in linhas:
    SFX.append(('clique', t + 0.35, 0.2))
SFX.append(('impacto_grave', W('encontra fechado'), 0.35))

# ---------- 05 o teste ----------
itens = [('smartphone', 'abre bem no celular'), ('hourglass', 'carrega rápido'), ('message-circle', 'tem botão de contato'),
         ('clock', 'informação em dia')]
tq = W('confere'); passo = (W('quatro', True) + 0.6 - tq) / 4
chk = ''.join(f'<div class="ck"><div class="box" data-marca="{tq + k * passo:.3f}">{ic("check", "#0b0b0b", 3.4, 40)}</div>'
              f'{ic(i, "#aaa", 2, 38)}<span>{n}</span></div>' for k, (i, n) in enumerate(itens))
fone2 = (f'<div class="minifone e" data-t="{W("Abre o seu site", k=1):.3f}">{ic("smartphone", K, 1.6, 120)}'
         f'<span class="mono">abre agora</span></div>')
c5 = (cab('05 / o teste', 'faz o <b>teste agora</b>', T5) + fone2
      + jan('Checklist do seu site', '4 de 4', f'<div class="cks">{chk}</div>', W('confere'), 860, 590))
CENAS.append((T5, TC, c5))
for k in range(4):
    SFX.append(('check', tq + k * passo, 0.35))

# ---------- CTA ----------
cta = (f'<div class="cta e" data-t="{TC + 0.05:.3f}">{ic("message-circle", K, 2, 90)}<div class="ct1">achou algum?</div></div>'
       f'<div class="cta2 e" data-t="{W("Comenta"):.3f}"><span>comenta</span><div class="pk">qual foi</div></div>'
       f'<div class="cta3 e" data-t="{W("E eu te digo"):.3f}">1, 2, 3 ou 4 e eu te digo<br><b>como resolver</b></div>')
CENAS.append((TC, DUR, cta))
SFX.append(('impacto_grave', W('Comenta'), 0.3))

# ---------- legenda: 2 a 4 palavras, quebra na pontuação ----------
KEYS = {norm(x) for x in 'espantando celular zoom embora demora esperar whatsapp telefone informação velha fechado volta teste quatro comenta resolver'.split()}
leg, cur = [], []
for p in PAL:
    cur.append(p)
    if p['w'][-1] in '.,?!' or len(cur) >= 3:
        leg.append(cur); cur = []
if cur:
    leg.append(cur)
html_leg = ''
for j, ch in enumerate(leg):
    a = ch[0]['t'] - 0.04
    b = min(leg[j + 1][0]['t'] - 0.04 if j + 1 < len(leg) else DUR, ch[-1]['f'] + 0.7)
    ws = ''.join(f'<span class="{"k" if norm(p["w"]) in KEYS else ""}">{p["w"].rstrip(".,")}</span> ' for p in ch)
    html_leg += f'<div class="lg" data-ini="{a:.3f}" data-fim="{b:.3f}">{ws.strip()}</div>'

# ---------- fundo ----------
rnd = random.Random(7)
rects = ''.join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="{rnd.choice(["#050505", "#080808", "#0B0B0B", "#0E0E0E", "#111111"])}"/>'
                for y in range(0, 1920, 120) for x in range(0, 1080, 120))
grade = ''.join(f'<path d="M{x} 0V1920" stroke="rgba(255,255,255,.03)"/>' for x in range(120, 1080, 120))
grade += ''.join(f'<path d="M0 {y}H1080" stroke="rgba(255,255,255,.03)"/>' for y in range(120, 1920, 120))
vivos = ''.join(f'<rect class="viva" x="{rnd.randrange(0, 9) * 120}" y="{rnd.randrange(0, 16) * 120}" width="120" height="120" fill="#151515" '
                f'data-t="{rnd.uniform(0, DUR - 3):.2f}"/>' for _ in range(26))
fundo = f'<svg class="fundo" viewBox="0 0 1080 1920">{rects}{vivos}{grade}</svg>'
CIRC = [('M0 860H70l60 60h110', 240, 920), ('M1080 700h-60l-50 50h-120', 850, 750), ('M0 1330h120l50-50h70', 240, 1280),
        ('M1080 1180h-90l-60 60h-60', 870, 1240)]


def circuito(i):
    a, b = CIRC[i % 4], CIRC[(i + 2) % 4]
    return ''.join(f'<path d="{d}" stroke="rgba(255,255,255,.09)" stroke-width="2" fill="none"/><circle cx="{x}" cy="{y}" r="5" fill="rgba(255,255,255,.25)"/>'
                   for d, x, y in (a, b))


html_cenas = ''
for i, (a, b, corpo) in enumerate(CENAS):
    html_cenas += (f'<div class="cena" data-ini="{a:.3f}" data-fim="{b:.3f}"><svg class="circ" viewBox="0 0 1080 1920">{circuito(i)}</svg>'
                   f'{corpo}</div>')
    if i:
        SFX.append(('whoosh', a - 0.08, 0.14))

abas = ''.join(f'<div class="aba" data-ini="{a:.3f}" data-fim="{b:.3f}"><small class="mono">{n}</small>{nome}<i></i></div>'
               for n, nome, a, b in ABAS)
for _, _, a, _ in ABAS:
    SFX.append(('clique2', a, 0.22))

CSS = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read().replace('%K%', K)
JS = (open(os.path.join(AQUI, 'anima.js'), encoding='utf-8').read().replace('%DUR%', str(DUR))
      .replace('%TABS%', f'{TABS_IN:.3f}').replace('%K%', K))
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="vendor/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{fundo}<div class="brilho"></div><div class="vinheta"></div>
{html_cenas}
<div class="abas">{abas}</div>
<div class="legs">{html_leg}</div>
</div><script>{JS}</script></body></html>'''
open(os.path.join(AQUI, 'index.html'), 'w', encoding='utf-8').write(html)
json.dump(sorted(SFX, key=lambda s: s[1]), open(os.path.join(AQUI, 'sfx.json'), 'w'))
print('DUR', DUR, '| cenas', [round(c[0], 2) for c in CENAS], '| efeitos', len(SFX), '| legendas', len(leg))
