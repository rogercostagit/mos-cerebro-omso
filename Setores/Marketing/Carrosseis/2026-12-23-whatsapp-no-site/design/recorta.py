"""Recorta os objetos do Gemini em PNG transparente (silhueta por preenchimento a partir da borda)."""
from PIL import Image, ImageDraw, ImageFilter
def corta(im, nome, furos=(), larg=900):
    c = im.convert('RGB'); m = c.convert('L').point(lambda v: 255 if v > 246 else 0)
    ImageDraw.floodfill(m, (2, 2), 128)
    for x, y in furos: ImageDraw.floodfill(m, (int(x * c.width), int(y * c.height)), 128)
    a = m.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3))
    bb = a.getbbox(); c, a = c.crop(bb), a.crop(bb); k = larg / max(c.size)
    t = (round(c.width * k), round(c.height * k))
    c = c.resize(t, Image.LANCZOS); a = a.resize(t, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1)); c.putalpha(a)
    c.save(f'animacao/assets/{nome}.png'); print(nome, t, bb)
corta(Image.open('imagens/gemini-balao.jpeg'), 'balao', larg=1100)
g = Image.open('imagens/gemini-objetos.jpeg'); W, H = g.size; print(W, H)
for i, n in enumerate(['telefone', 'agenda', 'lapis', 'elos']):
    x, y = i % 2 * W // 2, i // 2 * H // 2; corta(g.crop((x + 4, y + 4, x + W // 2 - 4, y + H // 2 - 4)), n, furos=((.64,.32),(.31,.65),(.468,.472)) if n == 'elos' else (), larg=800)
s = Image.new('RGB', (2100, 440), '#8FE0B0')
for i, n in enumerate(['balao', 'telefone', 'agenda', 'lapis', 'elos']):
    p = Image.open(f'animacao/assets/{n}.png'); p.thumbnail((400, 420)); s.paste(p, (10 + i * 418, 10), p)
s.save('prova.png')
