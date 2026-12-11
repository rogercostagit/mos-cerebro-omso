"""Reels "Meu time de marketing" (@rogercostadev), 1080x1920, no formato "sistema" da referência do @danielolli.web:
cabeçalho mono com capítulo e status, frase que se monta no tempo da fala (Albert Sans 300, destaque em Fraunces itálico),
painel que sobe a cada troca, card da ferramenta subindo por cima da tarefa que o Roger fazia sozinho.

python build.py  ->  index.html (HyperFrames) e sfx.json (efeitos para a mixagem)
"""
import json, os, re, unicodedata, random

AQUI = os.path.dirname(os.path.abspath(__file__))
LUC = r'C:\Users\Roger Costa\mos-recursos\icones\lucide'
ROXO = '#6C4DFF'
PAL0 = json.load(open(os.path.join(AQUI, 'fonte', 'palavras-final.json'), encoding='utf-8'))
DUR_VOZ = 44.74
DUR = 47.1  # v3: a voz termina em 41,3 s; o gancho final fica 5,6 s só em texto
# correções da transcrição (o que ele falou de fato, e os nomes certos)
CORR = [(('iap',), ['IAs.']), (('api', 'fi'), ['Apify.']), (('agentos',), ['Agentic', 'OS,']),
        (('faz', 'parte'), ['faz', 'a', 'parte']), (('comente', 'time'), ['Comente', 'TIME'])]


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))


PAL = [dict(p) for p in PAL0]
for k, v in CORR:
    for i in range(len(PAL)):
        if [norm(p['w']) for p in PAL[i:i + len(k)]] == list(k):
            a, b = PAL[i]['t'], PAL[i + len(k) - 1]['f']
            passo = (b - a) / len(v)
            PAL[i:i + len(k)] = [{'w': w, 't': round(a + j * passo, 3), 'f': round(a + (j + 1) * passo, 3)} for j, w in enumerate(v)]
            break
    else:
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
    s = re.sub(r'<svg', '<svg width="100%" height="100%"' + (f' fill="{cor}"' if cor else ''), s, count=1)
    return s


def lucide(nome, cor='#151515', sw=2.0):
    s = open(os.path.join(LUC, nome + '.svg'), encoding='utf-8').read()
    body = re.sub(r'<!--.*?-->', '', s[s.index('>', s.index('<svg')) + 1:s.rindex('</svg>')], flags=re.S)
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>')


LOGO = {
    'apify': lambda: f'<div class="tile claro">{svg_arquivo(os.path.join(AQUI, "midia/logos/apify.svg"))}</div>',
    'claude': lambda: f'<div class="tile claro">{svg_arquivo(os.path.join(AQUI, "midia/logos/claude.svg"), "#D97757")}</div>',
    'mos': lambda: f'<div class="tile preto">{svg_arquivo(os.path.join(AQUI, "midia/logos/logo-mos.svg"))}</div>',
    'github': lambda: f'<div class="tile preto">{svg_arquivo(os.path.join(AQUI, "midia/logos/github.svg"), "#FFFFFF")}</div>',
    'figcraft': lambda: f'<div class="tile roxo">{lucide("layout-template", "#FFFFFF", 2)}</div>',
    'hyperframes': lambda: f'<div class="tile roxo">{lucide("clapperboard", "#FFFFFF", 2)}</div>',
    'meta': lambda: f'<div class="tile claro">{svg_arquivo(os.path.join(AQUI, "midia/logos/meta.svg"), "#0866FF")}</div>',
}
NOMES = [('apify', 'Apify'), ('claude', 'Claude Code'), ('mos', 'Agentic Marketing OS'), ('github', 'GitHub'),
         ('figcraft', 'FigCraft'), ('hyperframes', 'HyperFrames'), ('meta', 'Meta Business Suite')]
ROBO = svg_arquivo(os.path.join(AQUI, 'midia/logos/logo-mos.svg'))
# robôs da cena 1 e da capa: o mesmo boneco do Agentic Marketing OS, cada um numa cor (cor principal, sombra)
CORES_ROBO = [('#5eead4', '#409f90'), ('#9C8BFF', '#5B45E0'), ('#FBBF24', '#B7791F'), ('#F472B6', '#BE185D'),
              ('#60A5FA', '#1D4ED8'), ('#A3E635', '#4D7C0F'), ('#FB7185', '#BE123C')]


def robo(i):
    cor, sombra = CORES_ROBO[i % len(CORES_ROBO)]
    return ROBO.replace('#5eead4', cor).replace('#409f90', sombra)
CHECK = (f'<svg class="ck" viewBox="0 0 44 44"><circle cx="22" cy="22" r="20" fill="{ROXO}"/>'
         '<path class="traco" data-t="%T%" d="M12 22.5 L19 29.5 L32 15" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
SETA = ('<svg viewBox="0 0 24 24"><path d="M4 2 L4 20 L9 15.5 L12.5 23 L15.5 21.6 L12 14.3 L18.5 14 Z" fill="#fff" stroke="#151515" '
        'stroke-width="1.4" stroke-linejoin="round"/></svg>')

SFX = []          # (arquivo, tempo, volume)


def O(id_, html, x, y, w, t, fx='sobe', rot=0, z=2, som='clique2', vol=0.18, attrs=''):
    if som:
        SFX.append((som, t, vol))
    return (f'<div id="{id_}" class="o" style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}" data-fx="{fx}" data-t="{t:.3f}" '
            f'data-rot="{rot}" {attrs}>{html}</div>')


def carimbo(id_, html, x, y, t, rot=-6):
    SFX.append(('impacto_grave', t + 0.18, 0.22))
    return O(id_, f'<div class="carimbo">{html}</div>', x, y, 0, t, 'carimbo', rot=rot, z=9, som=None).replace('width:0px;', '')


def eu():
    return '<div class="eu"><img src="midia/roger.jpg"/>eu</div>'


def tarefa(icone, nome):
    return f'<div class="tarefa"><div class="tile claro">{lucide(icone)}</div><div class="nm">{nome}</div>{eu()}</div>'


def ferramenta(chave, nome, desc, num, tag, tag_ic, extra=''):
    return (f'<div class="card ferr"><div class="topo">{LOGO[chave]()}<div><div class="nm">{nome}</div><div class="ds">{desc}</div></div></div>'
            f'{extra}<div class="rodape"><span class="mono">{num}</span><span class="pil">{lucide(tag_ic, "#fff", 2.2)}{tag}</span></div></div>')


def apaga_tarefa(id_, icone, nome, t_in, t_apaga):
    return O(id_, f'<div class="card">{tarefa(icone, nome)}</div>', 90, 590, 900, t_in, 'sobe', z=1, som=None, attrs=f'data-apaga="{t_apaga:.3f}"')


# ---------------- cenas ----------------
CENAS = []   # (ini, fim, fundo, capítulo, [(t, status)], marca, [(frase de início, {palavras em destaque})], objetos)


def cena(ini, fim, fundo, cap, status, marca, blocos, objs):
    CENAS.append((ini, fim, fundo, cap, status, marca, blocos, objs))


T_ANTES, T_PESQ, T_ESCR, T_MEM = W('Antes'), W('Para pesquisa'), W('Para escrever'), W('A memória')
T_SLID, T_VID, T_PUB, T_SOMA = W('Para os slides'), W('o vídeo'), W('A publicação'), W('Somando')
T_REGRA, T_CTA = W('Nada vai'), W('Comente')

# 1 · o time: 8 vagas, 7 viram robô e 1 vira a foto
t_v = 0.3
vagas = ''
for i in range(8):
    x, y = 95 + (i % 4) * 230, 700 + (i // 4) * 230
    tv = W('7 deles') + i * 0.09
    dentro = (f'<div class="rob" data-vira="{tv:.3f}">{robo(i)}</div>' if i < 7 else
              f'<div class="foto" data-vira="{W("são"):.3f}"><img src="midia/roger.jpg"/><b>eu</b></div>')
    vagas += O(f'c1-v{i}', f'<div class="vaga"><span class="n mono">0{i + 1}</span>{dentro}</div>', x, y, 200,
               t_v + i * 0.11, 'pop', som='clique2' if i % 2 == 0 else None, vol=0.12)
cena(0.0, T_ANTES, 'escuro', 'o time', [(0.0, '8 integrantes'), (W('7 deles'), '7 ia + 1 eu')], '8',
     [('Meu time', {'8', 'integrantes'}), ('7 deles', {'ias'})],
     [vagas, carimbo('c1-car', '7 <span class="fr">ia</span> + 1 eu', 470, 1190, W('IAs') + 0.1)])

# 2 · antes: tudo sozinho
linhas = ''.join(f'<div data-entra="{W(pal):.3f}">{tarefa(ic, nm)}</div>' for pal, ic, nm in
                 [('Pesquisava', 'search', 'Pesquisar'), ('escrevia', 'pen-line', 'Escrever'), ('montava', 'layout-template', 'Montar o post'),
                  ('editava', 'clapperboard', 'Editar o vídeo'), ('publicava', 'send', 'Publicar')])
SFX += [('swish', W(p), 0.10) for p in ['Pesquisava', 'escrevia', 'montava', 'editava', 'publicava']]
cena(T_ANTES, T_PESQ, 'papel', 'antes', [(T_ANTES, '1 pessoa')], '',
     [('Antes', {'sozinho'}), ('Pesquisava', set())],
     [O('c2-lista', f'<div class="card lista"><div class="cab"><img src="midia/roger.jpg"/><div class="nm">Roger</div>'
                    f'<span class="mono">tarefas da semana</span></div>{linhas}</div>', 90, 600, 900, T_ANTES + 0.25)])

# 3 · troca 1: Apify + barra acima do normal
alt = [38, 52, 30, 46, 41, 35, 100, 44, 33]
barras = ''.join(f'<i class="{"alta" if h == 100 else ""}" style="height:{h}%" data-cresce="{(W("muito melhor") if h == 100 else W("Ele acha") + i * 0.06):.3f}" '
                 f'data-d="{0.6 if h == 100 else 0.3}"></i>' for i, h in enumerate(alt))
SFX.append(('swish', W('muito melhor'), 0.2))
graf = (f'<div class="card graf"><div class="rot mono">posts do nicho · alcance</div><div class="media" style="bottom:{56 + 230 * 0.41:.0f}px"><span class="mono">média</span></div>'
        f'<div class="barras">{barras}</div><div class="eixo mono">últimos 30 dias</div></div>')
cena(T_PESQ, T_ESCR, 'escuro', 'troca 1', [(T_PESQ, '#01 / 07')], '01',
     [('Para pesquisa', {'apify'}), ('Ele acha', {'muito', 'melhor'})],
     [apaga_tarefa('c3-t', 'search', 'Pesquisar', T_PESQ + 0.3, W('Apify')),
      O('c3-f', ferramenta('apify', 'Apify', 'acha o que performou no nicho', '#01 / 07', 'pesquisa', 'search'), 90, 760, 900, W('Apify') + 0.1, z=3, som='whoosh_curto', vol=0.2),
      O('c3-g', graf, 90, 1110, 900, W('Ele acha'), z=2),
      carimbo('c3-car', 'acima do <span class="fr">normal</span>', 300, 1060, W('normal') - 0.05, rot=-5)])

# 4 · troca 2: Claude Code + agentes
pils = ''.join(f'<span class="pil" data-pop="{W("agentes") + i * 0.16:.3f}">{lucide(ic, "#fff", 2.2)}{nm}</span>'
               for i, (ic, nm) in enumerate([('pen-line', 'roteiro'), ('layout-template', 'carrossel'), ('clapperboard', 'vídeo')]))
SFX += [('clique2', W('agentes') + i * 0.16, 0.14) for i in range(3)]
cena(T_ESCR, T_MEM, 'papel', 'troca 2', [(T_ESCR, '#02 / 07')], '02',
     [('Para escrever', {'claude', 'code'})],
     [apaga_tarefa('c4-t', 'pen-line', 'Escrever', T_ESCR + 0.25, W('Claude')),
      O('c4-f', ferramenta('claude', 'Claude Code', 'agentes que escrevem e montam', '#02 / 07', 'agentes', 'bot'), 90, 760, 900, W('Claude') + 0.05, z=3, som='whoosh_curto', vol=0.2),
      O('c4-p', f'<div class="pils">{pils}</div>', 40, 1130, 1000, W('agentes') - 0.02, 'aparece', som=None)])

# 5 · troca 3: memória (Agentic Marketing OS) e versões (GitHub)
arqs = ''.join(f'<div class="arq mono" data-entra="{W("empresa") + 0.2 + i * 0.25:.3f}">{lucide("file-text", "#6C4DFF", 2)}{a}</div>'
               for i, a in enumerate(['tom-de-voz.md', 'identidade-visual.md', 'aprendizados.md']))
SFX += [('clique2', W('empresa') + 0.2 + i * 0.25, 0.12) for i in range(3)]
t_vs = W('guarda')
vers = (f'<div class="versoes"><div class="fio"><i data-estica="{t_vs:.3f}" data-d="0.7"></i></div>'
        + ''.join(f'<div class="vs" data-pop="{t_vs + i * 0.2:.3f}"><b></b><span class="mono">v{i + 1}</span></div>' for i in range(3)) + '</div>')
SFX += [('clique2', t_vs + i * 0.2, 0.14) for i in range(3)]
os_card = (f'<div class="card ferr"><div class="topo">{LOGO["mos"]()}<div><div class="nm">Agentic Marketing OS</div>'
           f'<div class="ds">a memória da empresa</div></div></div><div class="arqs">{arqs}</div></div>')
gh_card = (f'<div class="card ferr"><div class="topo">{LOGO["github"]()}<div><div class="nm">GitHub</div>'
           f'<div class="ds">guarda cada versão</div></div></div>{vers}</div>')
cena(T_MEM, T_SLID, 'escuro', 'troca 3', [(T_MEM, '#03 / 07'), (W('GitHub'), '#04 / 07')], '03',
     [('A memória', {'memória'}), ('e o GitHub', {'github'})],
     [O('c5-os', os_card, 90, 590, 900, W('memória'), z=2, som='whoosh_curto', vol=0.2),
      O('c5-gh', gh_card, 90, 1150, 900, W('GitHub') - 0.05, z=3, som='whoosh_curto', vol=0.2)])

# 6 · troca 4: FigCraft (slides)
slides = ''.join(f'<div class="sl" data-entra="{W("FigCraft") + 0.1 + i * 0.1:.3f}"><div class="aa">A<span class="fr">a</span></div><div><i></i><i class="c"></i></div></div>'
                 for i in range(3))
cena(T_SLID, T_VID, 'papel', 'troca 4', [(T_SLID, '#05 / 07')], '05',
     [('Para os slides', {'figcraft'})],
     [apaga_tarefa('c6-t', 'layout-template', 'Montar o post', T_SLID + 0.2, W('FigCraft')),
      O('c6-f', ferramenta('figcraft', 'FigCraft', 'slides na minha identidade', '#05 / 07', 'design', 'palette'), 90, 760, 900, W('FigCraft'), z=3, som='whoosh_curto', vol=0.2),
      O('c6-s', f'<div class="slides">{slides}</div>', 40, 1110, 1000, W('FigCraft') + 0.3, 'aparece', som=None)])

# 7 · troca 5: HyperFrames (vídeo) + "inclusive esse aqui"
t_inc = W('inclusive')
cena(T_VID, T_PUB, 'escuro', 'troca 5', [(T_VID, '#06 / 07')], '06',
     [('o vídeo', {'hyperframes'})],
     [apaga_tarefa('c7-t', 'clapperboard', 'Editar o vídeo', T_VID + 0.15, W('HyperFrames')),
      O('c7-f', ferramenta('hyperframes', 'HyperFrames', 'transforma a edição em vídeo', '#06 / 07', 'vídeo', 'clapperboard'), 90, 760, 900, W('HyperFrames') - 0.05, z=3, som='whoosh_curto', vol=0.2),
      carimbo('c7-car', 'este <span class="fr">vídeo</span>', 380, 1130, t_inc + 0.1, rot=-6),
      f'<div class="moldura" data-t="{t_inc:.3f}" data-f="{T_PUB - 0.1:.3f}" style="z-index:20"></div>'])

# 8 · troca 6: Meta Business Suite (agenda)
dias = ''.join(f'<div class="d mono">{d}</div>' for d in ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom'])
t_cal = W('Business') + 0.1
celulas = ''.join(
    (f'<div class="c on" data-pop="{t_cal + 0.25:.3f}">{lucide("check", "#fff", 3)}<span class="mono">08:00</span></div>' if i == 4 else
     f'<div class="c"></div>') for i in range(7))
SFX.append(('check', t_cal + 0.25, 0.25))
cena(T_PUB, T_SOMA, 'papel', 'troca 6', [(T_PUB, '#07 / 07')], '07',
     [('A publicação', {'meta', 'business', 'suite'})],
     [apaga_tarefa('c8-t', 'send', 'Publicar', T_PUB + 0.1, W('Meta')),
      O('c8-f', ferramenta('meta', 'Meta Business Suite', 'agenda os posts', '#07 / 07', 'publicação', 'calendar'), 90, 760, 900, W('Meta'), z=3, som='whoosh_curto', vol=0.2),
      O('c8-c', f'<div class="card"><div class="cal">{dias}{celulas}</div></div>', 90, 1110, 900, t_cal)])

# 9 · a soma: 7 logos + contador; "Eu." traz a foto com +1
t_s = W('Somando')
grade = ''.join(f'<div data-pop="{t_s + 0.1 + i * 0.12:.3f}">{LOGO[ch]()}</div>' for i, (ch, _) in enumerate(NOMES))
SFX += [('clique2', t_s + 0.1 + i * 0.12, 0.1) for i in range(7)]
t_c, t_cf = W('são 7'), W('ferramentas', fim=True)
SFX.append(('contador_1_5s', t_c, 0.22))
cont = (f'<div class="contador" data-brilho="{t_cf:.3f}"><span class="mono" data-conta="0,7" data-t="{t_c:.3f}" data-d="{t_cf - t_c:.3f}">0</span>'
        f'<small>ferramentas</small></div>')
t_eu = PAL[idx('só Eu')[0] + 1]['t']
cena(T_SOMA, T_REGRA, 'escuro', 'a soma', [(T_SOMA, '7 ferramentas'), (t_eu, '7 ia + 1 eu')], '',
     [('Somando', {'7', 'ferramentas'}), ('e uma pessoa', {'eu'})],
     [O('c9-g', f'<div class="grade7">{grade}</div>', 40, 600, 1000, t_s, 'aparece', som=None),
      O('c9-c', f'<div style="text-align:center">{cont}</div>', 140, 1010, 800, t_c - 0.1, 'pop', som=None),
      O('c9-eu', '<div class="eufoto"><img src="midia/roger.jpg"/><b>+1</b></div>', 390, 1180, 300, t_eu, 'pop', z=4, som='impacto_grave', vol=0.25)])

# 10 · a regra: aprovar
t_ap = W('aprovar')
post = (f'<div class="card post"><div class="cab"><img src="midia/roger.jpg"/><div class="nm">Reels · meu time de marketing</div></div>'
        f'<div class="prev">Meu <span class="fr">&nbsp;time</span></div>'
        f'<div class="pe"><div class="stl mono"><span class="a" data-esconde="{t_ap + 0.1:.3f}">status: aguardando-aprovacao</span>'
        f'<span class="b" data-mostra="{t_ap + 0.15:.3f}">status: aprovado</span></div><div class="btn" id="c10-btn" data-verde="{t_ap + 0.1:.3f}"><span data-esconde="{t_ap + 0.1:.3f}">Aprovar</span><span class="b2" data-mostra="{t_ap + 0.15:.3f}">Aprovado</span></div></div></div>')
SFX.append(('clique', t_ap, 0.35))
lado = (f'<div class="lado"><div class="card" data-entra="{W("A IA faz"):.3f}"><div class="q mono">a ia faz</div>{LOGO["mos"]()}<div class="v">o repetitivo</div></div>'
        f'<div class="card" data-entra="{W("quem decide"):.3f}"><div class="q mono">quem decide</div><img src="midia/roger.jpg"/><div class="v">eu</div></div></div>')
SFX += [('whoosh_curto', W('A IA faz'), 0.16), ('whoosh_curto', W('quem decide'), 0.16)]
cena(T_REGRA, T_CTA, 'papel', 'a regra', [(T_REGRA, 'aguardando'), (t_ap + 0.1, 'aprovado')], '',
     [('Nada vai', {'aprovar'}), ('A IA faz', {'repetitiva'}), ('mas quem decide', {'eu'})],
     [O('c10-p', post, 90, 600, 900, T_REGRA + 0.2),
      O('c10-cur', f'<div class="cursor">{SETA}</div>', 830, 1030, 84, W('ler') - 0.45, 'cursor', z=8, som=None,
        attrs=f'data-dx="-20" data-dy="-6" data-clique="{t_ap - 0.02:.3f}"'),
      carimbo('c10-car', '<span class="fr">aprovado</span>', 470, 720, t_ap + 0.25, rot=-6),
      O('c10-l', lado, 90, 1140, 900, W('A IA faz') - 0.05, 'aparece', som=None)])

# 11 · o gancho final (v3): a fala do "Comente TIME" saiu (a isca ainda não funciona); a lista do time fica na tela
# com um pedido só em texto: curte, comenta e responde se já usa IA na empresa
T = T_CTA
b1 = [('Gostou?', T + 0.35), ('Curte', T + 0.85), ('e', T + 1.02), ('comenta.', T + 1.15)]
b2 = [(w, T + 2.3 + k * 0.17) for k, w in enumerate(['Você', 'já', 'usa', 'IA', 'na', 'sua', 'empresa?'])]
itens = ''.join(f'<div class="dmi" data-entra="{T + 0.2 + i * 0.08:.3f}"><span class="n mono">{i + 1}.</span><div class="lg">{LOGO[ch]()}</div>'
                f'<div class="nm">{nm}</div>{CHECK.replace("%T%", f"{T + 0.5 + i * 0.12:.3f}")}</div>' for i, (ch, nm) in enumerate(NOMES))
SFX += [('swish', T + 0.5 + i * 0.12, 0.08) for i in range(7)]
time_card = (f'<div class="card dm"><div class="cab"><img src="midia/roger.jpg"/><div class="nm">Meu time de marketing</div>'
             f'<span class="mono">7 ia + 1 eu</span></div>{itens}</div>')
coracao = lucide('heart', '#151515', 2)
cheio = lucide('heart', '#FF3B5C', 2).replace('fill="none"', 'fill="#FF3B5C"')
acoes = (f'<div class="card acoes"><div class="ic">{coracao}<div class="cheio" data-pop="{T + 0.85:.3f}">{cheio}</div></div>'
         f'<div class="ic" data-pop="{T + 1.15:.3f}">{lucide("message-circle", "#151515", 2)}</div>'
         f'<div class="cbox" data-entra="{T + 2.2:.3f}"><div class="txt" style="color:#9A9A9A;font-size:36px">Adicione um comentário'
         f'<i class="car" data-t="{T + 2.4:.3f}"></i></div></div></div>')
SFX += [('clique', T + 0.85, 0.3), ('clique2', T + 1.15, 0.2), ('whoosh_curto', T + 2.2, 0.15)]
cena(T_CTA, DUR, 'escuro', 'e você?', [(T_CTA, 'curte e comenta')], '',
     [(b1, set()), (b2, {'ia'})],
     [O('c11-t', time_card, 90, 590, 900, T + 0.05, som='whoosh_curto', vol=0.2),
      O('c11-a', acoes, 90, 1250, 900, T + 0.7, som=None)])

# ---------------- html ----------------
rnd = random.Random(11)


def pixels(fundo):
    """Campo de pixels da marca: blocos de 120 px, cada um num tom, bem suave."""
    rects = ''
    for y in range(0, 1920, 120):
        for x in range(0, 1080, 120):
            if fundo == 'escuro':
                c = rnd.choice(['#0B0B0B', '#0E0E0E', '#111111', '#131313', '#161616'])
                rects += f'<rect x="{x}" y="{y}" width="120" height="120" fill="{c}"/>'
            else:
                rects += f'<rect x="{x}" y="{y}" width="120" height="120" fill="#000" fill-opacity="{rnd.uniform(0, 0.035):.3f}"/>'
    linha = 'rgba(255,255,255,.035)' if fundo == 'escuro' else 'rgba(0,0,0,.05)'
    grade = ''.join(f'<path d="M{x} 0 V1920" stroke="{linha}"/>' for x in range(120, 1080, 120))
    grade += ''.join(f'<path d="M0 {y} H1080" stroke="{linha}"/>' for y in range(120, 1920, 120))
    return f'<svg class="pix" viewBox="0 0 1080 1920" width="1080" height="1920">{rects}{grade}</svg>'


html_cenas = ''
for i, (a, b, fundo, cap, status, marca, blocos, objs) in enumerate(CENAS):
    # frase: do começo de cada bloco até o próximo (ou até o fim da cena)
    inis = [(f[0][1] - 0.05 if isinstance(f, list) else W(f)) if not (i == 0 and j == 0) else 0.0 for j, (f, _) in enumerate(blocos)]
    tbs = ''
    for j, (f, hl) in enumerate(blocos):
        ini = inis[j]
        fim = inis[j + 1] if j + 1 < len(blocos) else (b if b < DUR else DUR)
        if isinstance(f, list):                     # bloco só em texto (sem fala): palavras e tempos dados na mão
            ws = [{'w': w, 't': tt} for w, tt in f]
        else:
            i0 = idx(f)[0] if not (i == 0 and j == 0) else 0
            ws = [p for p in PAL[i0:] if p['t'] < fim - 0.02]
        hl = {norm(x) for x in hl}
        spans = ''.join(f'<span class="w{" k" if norm(p["w"]) in hl else ""}" data-t="{p["t"]:.3f}">{p["w"]}</span>' for p in ws)
        tbs += f'<div class="tb" data-ini="{ini:.3f}" data-fim="{fim:.3f}">{spans}</div>'
    sts = ''
    for j, (t, s) in enumerate(status):
        f = status[j + 1][0] if j + 1 < len(status) else (b + 0.5 if b < DUR else DUR)
        sts += f'<span class="mono" data-t="{max(t, a) + 0.1:.3f}" data-f="{f:.3f}">{s}</span>'
    hd = (f'<div class="hd"><div class="cap mono">// <b>{cap}</b></div><div class="st"><small class="mono">status</small>{sts}</div>'
          f'<div class="lin"><i></i></div></div>')
    mc = f'<div class="marca">{marca}</div>' if marca else ''
    html_cenas += (f'<div class="cena {fundo}" data-ini="{a:.3f}" data-fim="{b:.3f}">{pixels(fundo)}<div class="vinheta"></div>{mc}'
                   f'{hd}<div class="tit">{tbs}</div><div class="miolo">{"".join(objs)}</div></div>')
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
print(len(CENAS), 'cenas,', len(SFX), 'efeitos')
for a, b, fundo, cap, *_ in CENAS:
    print(f'{a:6.2f}-{b:6.2f} {fundo:6} {cap}')
