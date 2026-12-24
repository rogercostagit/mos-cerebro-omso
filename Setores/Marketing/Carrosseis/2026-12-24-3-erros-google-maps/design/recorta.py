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
g = Image.open('imagens/gemini-objetos.jpeg'); W, H = g.size
for i, n in enumerate(['mapa', None, 'etiquetas', 'lupa']):
    if not n: continue
    x, y = i % 2 * W // 2, i // 2 * H // 2; corta(g.crop((x + 4, y + 4, x + W // 2 - 4, y + H // 2 - 4)), n)
corta(Image.open('imagens/gemini-selo-check.jpeg'), 'selo')
