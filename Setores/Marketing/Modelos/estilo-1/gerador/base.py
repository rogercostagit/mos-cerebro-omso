"""Estilo 1 · Blocos (copiado do roger-os em 2026-12-11), na marca da omeusite.online. 1080x1350.

Cada carrossel faz:  import sys; sys.path.insert(0, <esta pasta>); from base import *
depois define SLUG, TOTAL, IMG (pasta de imagens do carrossel), monta S = {'01': svg, ...} e chama render(S, PASTA)
e, para os vídeos, mp4(S, ANIM, PASTA).  Regras do estilo: ../estilo-1.md.
"""
import os, re, sys, io, math, random, base64, subprocess
from PIL import Image, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO = os.path.normpath(os.path.join(AQUI, '..'))
SLUG = 'estilo-1'
IMG = ''          # cada carrossel aponta para a sua pasta imagens/
CEREBRO = os.path.normpath(os.path.join(AQUI, '..', '..', '..', '..', '..'))
sys.path.insert(0, AQUI)
import fundo_pixels as fp  # noqa: E402

ALBERT = os.path.join(CEREBRO, 'Memoria', 'visual', 'fonts', 'AlbertSans.ttf')
FRAUN = os.path.join(MODELO, 'fontes', 'Fraunces-Italic.ttf')
AVATAR = os.path.join(CEREBRO, 'Memoria', 'visual', 'avatar-instagram.png')   # símbolo branco no preto
LUCIDE = os.path.join(os.path.expanduser('~'), 'mos-recursos', 'icones', 'lucide')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
GAP = 0.22

W, H = 1080, 1350
BG = '#000000'
WHITE, BODY, MUTED = '#F5F5F5', '#A3A3A3', '#737373'
CARD, LINE = '#161616', '#262626'
ACC = '#A5B4FC'   # destaque da marca no escuro (o roxo #3730A3 some no fundo preto)
VERDE = '#5DBB63'
TOTAL = 8

# estilo: (arquivo, peso, itálico, família)
EST = {'m': (ALBERT, 300, False, 'Albert Sans'), 'f': (FRAUN, 300, True, 'Fraunces'),
       's': (ALBERT, 400, False, 'Albert Sans'), 'r': (ALBERT, 500, False, 'Albert Sans'),
       'b': (ALBERT, 700, False, 'Albert Sans')}
_fc = {}


def fonte(est, size):
    k = (est, size)
    if k not in _fc:
        arq, peso, it, fam = EST[est]
        f = ImageFont.truetype(arq, size)
        eixos = [min(max(size, 9), 144), peso, 0, 1] if fam == 'Fraunces' else [peso]
        f.set_variation_by_axes(eixos)
        _fc[k] = f
    return _fc[k]


def larg(t, est, size):
    return fonte(est, size).getlength(t) * 1.015


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')


def t1(t, x, y, est, size, cor, anchor='start', extra=''):
    _, peso, it, fam = EST[est]
    st = ' font-style="italic"' if it else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" font-weight="{peso}"{st} '
            f'fill="{cor}" text-anchor="{anchor}" {extra}>{esc(t)}</text>')


def rico(runs, x, y, maxw, size, lh, align='left', ls=''):
    """runs: [(texto, estilo, cor)]; '|' força quebra. Devolve (svg, y da última linha)."""
    pal = [(w, e, c) for texto, e, c in runs for w in texto.split()]
    linhas, atual, wa = [], [], 0
    for w, e, c in pal:
        if w == '|':
            if atual:
                linhas.append(atual)
            atual, wa = [], 0
            continue
        ww = larg(w, e, size)
        esp = larg(' ', e, size) if atual else 0
        if atual and wa + esp + ww > maxw:
            linhas.append(atual); atual, wa, esp = [], 0, 0
        atual.append((w, e, c)); wa += esp + ww
    if atual:
        linhas.append(atual)
    out = ''
    for i, ln in enumerate(linhas):
        segs = []
        for w, e, c in ln:
            if segs and segs[-1][1] == e and segs[-1][2] == c:
                segs[-1][0] += ' ' + w
            else:
                segs.append([w, e, c])
        gap = lambda j: size * (0.04 if 'f' in (segs[j][1], segs[j - 1][1]) else GAP)   # Albert Sans → Fraunces: só o espaço, a folga dos pesos sobra
        tot = sum(larg(s, e, size) for s, e, c in segs) + sum(larg(' ', segs[j][1], size) + gap(j) for j in range(1, len(segs)))
        cx = x - tot / 2 if align == 'center' else x
        out += '<g class="ln">'
        for j, (s, e, c) in enumerate(segs):
            if j:
                cx += larg(' ', e, size) + gap(j)
            out += t1(s, cx, y + i * lh, e, size, c, extra=ls)
            cx += larg(s, e, size)
        out += '</g>'
    return out, y + (len(linhas) - 1) * lh


_n = [0]


def uid(p):
    _n[0] += 1
    return f'{p}{_n[0]}'


def G(i, *partes):
    return f'<g id="{i}">' + ''.join(partes) + '</g>'


def b64img(im, fmt='JPEG'):
    buf = io.BytesIO()
    im.save(buf, fmt, quality=90) if fmt == 'JPEG' else im.save(buf, fmt)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(buf.getvalue()).decode()


def lucide(nome, cx, cy, size, cor, sw=2):
    s = open(os.path.join(LUCIDE, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    k = size / 24
    return (f'<g transform="translate({cx - size/2:.1f},{cy - size/2:.1f}) scale({k:.4f})" fill="none" stroke="{cor}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def logo(nome, cx, cy, size, cor):
    s = open(os.path.join(AQUI, 'logos', nome + '.svg'), encoding='utf-8').read()
    d = re.search(r' d="([^"]+)"', s).group(1)
    k = size / 24
    return f'<g transform="translate({cx - size / 2:.1f},{cy - size / 2:.1f}) scale({k:.4f})"><path d="{d}" fill="{cor}"/></g>'


def card(x, y, w, h, r=28, fundo=CARD, borda=LINE, sw=2, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fundo}" stroke="{borda}" stroke-width="{sw}" {extra}/>'


def sombra(x, y, w, h, r=28):
    return f'<rect x="{x + 14}" y="{y + 20}" width="{w}" height="{h}" rx="{r}" fill="#000" fill-opacity="0.45"/>'


def barra(x, y, w, h=14, cor='#2A2A2A'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{cor}"/>'


def foto_fundida(arq, caixa, x, y, w, h, nucleo=0.55):
    """Imagem recortada (caixa = l, t, r, b no arquivo) que some nas bordas, sem moldura, fundida ao fundo."""
    im = Image.open(arq).convert('RGB').crop(caixa).resize((round(w), round(h)), Image.LANCZOS)
    gid, mid = uid('gr'), uid('mk')
    return (f'<defs><radialGradient id="{gid}" cx="0.5" cy="0.5" r="0.5"><stop offset="{nucleo}" stop-color="#fff"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<mask id="{mid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/></mask></defs>'
            f'<image href="{b64img(im)}" x="{x}" y="{y}" width="{w}" height="{h}" mask="url(#{mid})"/>')


def _blocos(k):
    buf = io.BytesIO()
    fp.quadro(0, fp.campo(f'{SLUG}-{k:02d}'), fp.fundo_liso(), 8).convert('RGB').save(buf, 'PNG')
    return f'<image href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" x="0" y="-45" width="1080" height="1440"/>'


def avatar(cx, cy, r):
    cid = uid('av')
    im = Image.open(AVATAR).convert('RGB').resize((4 * r, 4 * r), Image.LANCZOS)
    return (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<image href="{b64img(im)}" x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>')


def cabecalho(k):
    return G('cab', avatar(120, 104, 40), t1('omeusite.online', 180, 100, 'b', 30, WHITE), t1('Sites por assinatura', 180, 132, 's', 22, BODY),
             t1(f'{k:02d}/{TOTAL:02d}', 1000, 112, 'b', 28, WHITE, 'end'))


def autor_rodape():
    return G('rodape', avatar(108, 1276, 28), t1('omeusite.online', 150, 1272, 'b', 24, WHITE), t1('Sites por assinatura', 150, 1298, 's', 18, BODY),
             lucide('arrow-right', 976, 1280, 44, WHITE, 2))


def titulo(runs, y, size=66, lh=76, x=80, maxw=920, align='left'):
    return rico(runs, x, y, maxw, size, lh, align, 'letter-spacing="-1"')


def corpo(runs, y, size=32, lh=46):
    return rico(runs, 80, y, 900, size, lh)


def cursor(x, y, s=54):
    """Seta do mouse branca com contorno escuro, ponta em (x, y)."""
    k = s / 24
    return (f'<g transform="translate({x - 4.04 * k:.1f},{y - 3.7 * k:.1f}) scale({k:.4f})">'
            f'<path d="M4.037 4.688a.495.495 0 0 1 .651-.651l16 6.5a.5.5 0 0 1-.063.947l-6.124 1.58a2 2 0 0 0-1.438 1.435l-1.579 6.126a.5.5 0 0 1-.947.063z" '
            f'fill="{WHITE}" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/></g>')


def janela(x, y, w, h, titulo_txt=None):
    """Painel claro-escuro tipo tela do Google, com barra de título."""
    c = sombra(x, y, w, h, 26) + card(x, y, w, h, 26, '#151515', '#2C2C2C')
    if titulo_txt:
        c += (f'<path d="M{x} {y + 26} Q{x} {y} {x + 26} {y} L{x + w - 26} {y} Q{x + w} {y} {x + w} {y + 26} L{x + w} {y + 84} L{x} {y + 84} Z" fill="#1E1E1E"/>'
              + t1(titulo_txt, x + 40, y + 54, 'r', 30, WHITE) + lucide('x', x + w - 50, y + 43, 30, MUTED, 2))
    return c


def pincelada(xa, xb, yc, esp, semente=7, cor=ACC):
    rnd = random.Random(semente)
    n = 46
    ruido = [0.0]
    for _ in range(n + 1):
        ruido.append(ruido[-1] * 0.6 + rnd.uniform(-1, 1))
    topo, base_ = [], []
    for i in range(n + 1):
        t = i / n
        x = xa + (xb - xa) * t
        curva = math.sin(t * math.pi * 1.1 + 0.3) * 5 - t * 6
        afina = min(1, t / 0.06) ** 0.6 * min(1, (1 - t) / 0.12) ** 0.8
        h = esp / 2 * (0.55 + 0.45 * afina)
        topo.append((x, yc + curva - h + ruido[i] * 1.2))
        base_.append((x, yc + curva + h + ruido[n - i] * 1.8))
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in topo + base_[::-1]) + ' Z'
    c = f'<path d="{d}" fill="{cor}" fill-opacity="0.92"/>'
    for k in range(4):
        yk = yc + (k - 1.5) * esp * 0.22 + rnd.uniform(-2, 2)
        xs, xe = xa + (xb - xa) * rnd.uniform(0.35, 0.6), xb - (xb - xa) * rnd.uniform(0.02, 0.12)
        c += f'<path d="M{xs:.1f} {yk:.1f} L{xe:.1f} {yk - 4:.1f}" stroke="#000" stroke-opacity="0.16" stroke-width="2.2" stroke-linecap="round"/>'
    return c



# ---------- estilo 1 atual (caixas de vidro, fundo a 25%) ----------
FUNDO = '#101010'
VERMELHO, AMARELO = '#EA4335', '#FBBC04'


def fundo(k):
    """Blocos a 25% sobre o #101010 (regra do estilo 1); id "fundo" para as caixas desfocarem."""
    return _blocos(k).replace('<image ', '<image id="fundo" opacity="0.25" ', 1)


def lucide(nome, cx, cy, size, cor, sw=2, preenche='none'):
    s = open(os.path.join(LUCIDE, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    k = size / 24
    return (f'<g transform="translate({cx - size / 2:.1f},{cy - size / 2:.1f}) scale({k:.4f})" fill="{preenche}" stroke="{cor}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def quadradinhos(x, y, w, h, i, lado=16, gap=5):
    """Grade de quadradinhos no canto direito da caixa, sumindo para a esquerda (referencia/quadradinhos-box.png)."""
    rnd = random.Random(i)
    x0 = x + w * 0.45
    q = ''
    for yy in range(int(y) + 6, int(y + h), lado + gap):
        for xx in range(int(x + w) - 6 - lado, int(x0), -(lado + gap)):
            if rnd.random() < 0.28:
                continue
            q += (f'<rect class="q" data-v="{rnd.randint(1, 3)}" data-w="{rnd.uniform(0.4, 0.9):.2f}" x="{xx}" y="{yy}" width="{lado}" height="{lado}" rx="3" '
                  f'fill="#{rnd.choice(["1f1f1f", "242424", "282828", "2c2c2c", "313131"])}"/>')
    return (f'<defs><linearGradient id="{i}g" x1="{x0}" x2="{x + w}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#fff"/></linearGradient><mask id="{i}m"><rect x="{x0}" y="{y}" width="{x + w - x0}" height="{h}" fill="url(#{i}g)"/></mask></defs>'
            f'<g clip-path="url(#{i})" mask="url(#{i}m)">{q}</g>')


def card(x, y, w, h, r=28, quad=True, borda=LINE, extra=''):
    """Caixa de vidro: fundo desfocado por trás (backdrop-filter: blur(10px)), #161616 a 60%, quadradinhos e borda."""
    i = uid('cx')
    return (f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
            f'<filter id="{i}b" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="10"/></filter></defs>'
            f'<g clip-path="url(#{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{FUNDO}"/><use href="#fundo" filter="url(#{i}b)"/></g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#161616" fill-opacity="0.6"/>'
            + (quadradinhos(x, y, w, h, i) if quad else '') +
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{borda}" stroke-width="2" {extra}/>')


def icone(nome, cx, cy, tam, lucide_nome=None, cor=None):
    """Ícone 3D em vidro (imagens/icone-<nome>.png do carrossel); sem o arquivo, o vidro em SVG com o ícone Lucide."""
    arq = os.path.join(IMG, f'icone-{nome}.png')
    if not os.path.exists(arq):
        return vidro(lucide_nome or nome, cx, cy, tam, cor or ACC)
    im = Image.open(arq).convert('RGBA').resize((tam * 2, tam * 2), Image.LANCZOS)
    return f'<image href="{b64img(im, "PNG")}" x="{cx - tam / 2}" y="{cy - tam / 2}" width="{tam}" height="{tam}"/>'


def caixinha(cx, cy, nome, cor, tam=88, ic=40):
    """Ícone Lucide numa caixinha escura (dentro das telas desenhadas)."""
    return (f'<rect x="{cx - tam / 2}" y="{cy - tam / 2}" width="{tam}" height="{tam}" rx="22" fill="#0C0C0C" stroke="{LINE}" stroke-width="2"/>'
            + lucide(nome, cx, cy, ic, cor, 2))


def ok(cx, cy, r=22, cor=VERDE, ic='check'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}"/>' + lucide(ic, cx, cy, r * 1.2, '#0C0C0C', 3)


def estrela(cx, cy, tam, cheia):
    return lucide('star', cx, cy, tam, AMARELO if cheia else '#3A3A3A', 1.6, AMARELO if cheia else 'none')



def lucide_vidro(nome, cx, cy, size, sw=2.3):
    s = open(os.path.join(LUCIDE, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    k = size / 24
    return (f'translate({cx - size / 2:.1f},{cy - size / 2:.1f}) scale({k:.4f})', body, sw)


def vidro(nome, cx, cy, tam, cor):
    """Ícone em vidro: sombra, luz colorida atrás, placa translúcida, borda de luz, brilho e ícone com glow."""
    i = uid('v')
    x, y, r = cx - tam / 2, cy - tam / 2, tam * 0.3
    tr, body, sw = lucide_vidro(nome, cx, cy, tam * 0.5)
    icone = lambda extra: f'<g transform="{tr}" fill="none" stroke-linecap="round" stroke-linejoin="round" {extra}>{body}</g>'
    return f'''<defs>
<filter id="{i}b1" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="{tam * .2:.1f}"/></filter>
<filter id="{i}b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{tam * .1:.1f}"/></filter>
<filter id="{i}b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="{i}b4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter>
<clipPath id="{i}c"><rect x="{x}" y="{y}" width="{tam}" height="{tam}" rx="{r}"/></clipPath>
<linearGradient id="{i}f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".55" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity=".14"/></linearGradient>
<linearGradient id="{i}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".35" stop-color="#fff" stop-opacity=".10"/><stop offset=".7" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="{cor}" stop-opacity=".75"/></linearGradient>
<linearGradient id="{i}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="{i}u" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="{cor}" stop-opacity="0"/><stop offset="1" stop-color="{cor}" stop-opacity=".8"/></linearGradient>
<linearGradient id="{i}i" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity=".78"/></linearGradient>
</defs>
<rect x="{x + 4}" y="{y + tam * .16}" width="{tam - 8}" height="{tam}" rx="{r}" fill="#000" fill-opacity=".55" filter="url(#{i}b1)"/>
<circle cx="{cx + tam * .05}" cy="{cy + tam * .12}" r="{tam * .62}" fill="{cor}" fill-opacity=".50" filter="url(#{i}b1)"/>
<rect x="{x}" y="{y}" width="{tam}" height="{tam}" rx="{r}" fill="#0c0c0c" fill-opacity=".22"/>
<g clip-path="url(#{i}c)">
<circle cx="{cx - tam * .22}" cy="{cy + tam * .26}" r="{tam * .34}" fill="{cor}" fill-opacity=".32" filter="url(#{i}b2)"/>
<circle cx="{cx + tam * .3}" cy="{cy - tam * .3}" r="{tam * .2}" fill="#fff" fill-opacity=".14" filter="url(#{i}b2)"/>
<ellipse cx="{cx - tam * .2}" cy="{cy - tam * .3}" rx="{tam * .3}" ry="{tam * .11}" transform="rotate(-28 {cx - tam * .2} {cy - tam * .3})" fill="#fff" fill-opacity=".42" filter="url(#{i}b3)"/>
</g>
<rect x="{x}" y="{y}" width="{tam}" height="{tam}" rx="{r}" fill="url(#{i}f)"/>
<rect x="{x + 4}" y="{y + 4}" width="{tam - 8}" height="{tam - 8}" rx="{r - 4}" fill="none" stroke="url(#{i}u)" stroke-width="5" filter="url(#{i}b4)"/>
<rect x="{x + 3}" y="{y + 3}" width="{tam - 6}" height="{tam - 6}" rx="{r - 3}" fill="none" stroke="url(#{i}t)" stroke-width="2"/>
<rect x="{x + 1}" y="{y + 1}" width="{tam - 2}" height="{tam - 2}" rx="{r - 1}" fill="none" stroke="url(#{i}s)" stroke-width="2"/>
{icone(f'stroke="{cor}" stroke-width="{sw + 3.2}" stroke-opacity=".75" filter="url(#{i}b3)"')}
<g transform="translate(0,3)">{icone('stroke="#000" stroke-opacity=".35" stroke-width="%s"' % sw)}</g>
{icone(f'stroke="url(#{i}i)" stroke-width="{sw}"')}'''




# ---------- saída: PNG (Chrome headless) e vídeo (HyperFrames) ----------
def _fontes_css(arq_albert, arq_fraun):
    return ('<style>@font-face{font-family:"Albert Sans";src:url("' + arq_albert + '") format("truetype");font-weight:100 900}'
            '@font-face{font-family:"Fraunces";src:url("' + arq_fraun + '") format("truetype");font-weight:100 900;font-style:italic}</style>')


def render(S, pasta):
    """S = {'01': svg, ...} → design/gerador/svg/NN.svg, slides/<SLUG>-NN.png e previa.png."""
    out, sl = os.path.join(pasta, 'design', 'svg'), os.path.join(pasta, 'slides')
    os.makedirs(out, exist_ok=True)
    os.makedirs(sl, exist_ok=True)
    css = _fontes_css('file:///' + ALBERT.replace(os.sep, '/'), 'file:///' + FRAUN.replace(os.sep, '/'))
    for nome, corpo_ in S.items():
        svg = os.path.join(out, nome + '.svg')
        open(svg, 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">{css}<rect width="1080" height="1350" fill="{FUNDO}"/>{corpo_}</svg>')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--screenshot={os.path.join(sl, f"{SLUG}-{nome}.png")}',
                        '--window-size=1080,1350', '--force-device-scale-factor=1', 'file:///' + svg.replace(os.sep, '/')], check=True, capture_output=True)
    ims = [Image.open(os.path.join(sl, f'{SLUG}-{n}.png')).convert('RGB') for n in S]
    assert all(im.size == (1080, 1350) for im in ims)
    w, h, cols = 360, 450, min(5, len(ims))
    linhas = -(-len(ims) // cols)
    grade = Image.new('RGB', (cols * (w + 10) + 10, linhas * (h + 10) + 10), '#e5e5e5')
    for k, im in enumerate(ims):
        grade.paste(im.resize((w, h)), (10 + (k % cols) * (w + 10), 10 + (k // cols) * (h + 10)))
    grade.save(os.path.join(pasta, 'previa.png'))
    print(len(S), 'slides ok')


# Animação do estilo 1: capa e slide 2 parados; do 3 em diante, 6 s com as caixas subindo uma por vez e o que tem dentro
# entrando em seguida; os quadradinhos das caixas piscam o vídeo todo; título, texto, cabeçalho e ícones 3D não se mexem.
# ANIM = {'03': {'<id do grupo G>': ('pulsa'|'sobe'|'esq'|'pop'|'aparece'|'abre'|'escreve'|'chega'|'zoom'|'carrega', início, duração)}}
# 'carrega': barra de carregamento que enche e some (no PNG ela fica com opacity="0").
DUR = 6
_JS = """
const DUR = %DUR%;
const tl = gsap.timeline({ paused: true });
const C = '50% 50%';
const Q = [...document.querySelectorAll('rect.q')].map(el => ({ el, v: +el.dataset.v, w: +el.dataset.w }));
const rel = { t: 0 };
tl.to(rel, { t: DUR, duration: DUR, ease: 'none', onUpdate: () => { for (const q of Q) { const s = Math.sin(Math.PI * q.v * rel.t / DUR); q.el.setAttribute('fill-opacity', (1 - q.w * s * s).toFixed(3)); } } }, 0);
for (const [id, [a, t, d]] of Object.entries(%ANIM%)) {
  const el = document.getElementById(id);
  if (a === 'sobe') tl.from(el, { opacity: 0, y: 50, duration: d, ease: 'power3.out' }, t);
  else if (a === 'esq') tl.from(el, { opacity: 0, x: -60, duration: d, ease: 'power3.out' }, t);
  else if (a === 'pop') tl.from(el, { opacity: 0, scale: 0.3, transformOrigin: C, duration: d, ease: 'back.out(2)' }, t);
  else if (a === 'aparece') tl.from(el, { opacity: 0, duration: d, ease: 'power1.out' }, t);
  else if (a === 'abre') tl.from(el, { scaleX: 0, transformOrigin: '0% 50%', duration: d, ease: 'power2.inOut' }, t);
  else if (a === 'escreve') tl.from(el, { clipPath: 'inset(0 100% 0 0)', duration: d, ease: 'none' }, t);
  else if (a === 'chega') tl.from(el, { opacity: 0, x: 140, y: 110, duration: d, ease: 'power3.out' }, t);
  else if (a === 'flutua') tl.to(el, { y: -22, duration: d, yoyo: true, repeat: 2 * Math.floor((DUR - t) / (2 * d)) - 1, ease: 'sine.inOut' }, t);  // sobe e desce, termina no estado do PNG
  else if (a === 'pulsa') { const n = 2 * Math.floor((DUR - t) / (2 * d));  // ida e volta, termina no estado do PNG
                            tl.to(el, { opacity: 0.25, scale: 1.5, transformOrigin: C, duration: d, yoyo: true, repeat: n - 1, ease: 'sine.inOut' }, t); }
  else if (a === 'zoom') tl.from(el, { opacity: 0, scale: 1.08, transformOrigin: C, duration: d, ease: 'power2.out' }, t);
  else if (a === 'carrega') { tl.set(el, { opacity: 1, scaleX: 0, transformOrigin: '0% 50%' }, 0);
                              tl.to(el, { scaleX: 1, duration: d, ease: 'power2.inOut' }, t); tl.to(el, { opacity: 0, duration: 0.3 }, t + d); }
}
const k = %CLIQUE%;
if (k) { tl.to(document.getElementById(k[0]), { scale: 0.93, transformOrigin: C, duration: 0.12, yoyo: true, repeat: 1, ease: 'power1.inOut' }, k[1]);
         tl.to(document.getElementById('cursor'), { scale: 0.85, transformOrigin: '0% 0%', duration: 0.12, yoyo: true, repeat: 1 }, k[1]); }
window.__timelines = window.__timelines || {};
window.__timelines['main'] = tl;
"""


def mp4(S, ANIM, pasta, CLIQUE=None, so=None):
    """Gera animacao/sNN.html e slides/<SLUG>-NN.mp4 (1080x1350, 30 fps, último quadro = PNG)."""
    import json, shutil
    an = os.path.join(pasta, 'animacao')
    for sub in ('vendor', 'assets'):
        os.makedirs(os.path.join(an, sub), exist_ok=True)
    shutil.copy(os.path.join(MODELO, 'vendor', 'gsap.min.js'), os.path.join(an, 'vendor', 'gsap.min.js'))
    shutil.copy(ALBERT, os.path.join(an, 'assets', 'AlbertSans.ttf'))
    shutil.copy(FRAUN, os.path.join(an, 'assets', 'Fraunces-Italic.ttf'))
    open(os.path.join(an, 'hyperframes.json'), 'w').write('{ "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json" }\n')
    open(os.path.join(an, 'package.json'), 'w').write('{ "name": "carrossel-' + SLUG + '", "private": true, "type": "module" }\n')
    css = _fontes_css('assets/AlbertSans.ttf', 'assets/Fraunces-Italic.ttf')
    for nome in so or list(ANIM):
        js = _JS.replace('%DUR%', str(DUR)).replace('%ANIM%', json.dumps(ANIM[nome])).replace('%CLIQUE%', json.dumps((CLIQUE or {}).get(nome)))
        doc = ('<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1350"/>'
               '<script src="vendor/gsap.min.js"></script>' + css + '<style>*{margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden;background:'
               + FUNDO + '}#root{position:relative;width:1080px;height:1350px}svg{display:block}</style></head><body>'
               f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1350">'
               f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="{FUNDO}"/>{S[nome]}</svg></div>'
               f'<script>{js}</script></body></html>')
        open(os.path.join(an, f's{nome}.html'), 'w', encoding='utf-8').write(doc)
        dst = os.path.join(pasta, 'slides', f'{SLUG}-{nome}.mp4')
        r = subprocess.run(f'npx -y hyperframes render . -c s{nome}.html -q delivery -f 30 -o "{dst}"', cwd=an, shell=True, capture_output=True, text=True,
                           env={**os.environ, 'HYPERFRAMES_SKIP_SKILLS': '1'})
        print(nome, 'ok' if r.returncode == 0 else 'ERRO\n' + r.stdout[-1500:] + r.stderr[-1500:])
