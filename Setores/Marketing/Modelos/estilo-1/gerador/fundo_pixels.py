"""Fundo pixelado dos modelos "fato do dia": blocos grandes em tons de preto (#000000 a #161616) com linha fina.

Referência do Roger (2026-11-30): fundo de blocos quadrados grandes, cada um num tom de preto um pouco diferente,
com uma grade fina quase invisível. No vídeo, parte dos blocos troca de tom devagar.

Uma fonte só para as duas versões:
  - estático:  python fundo_pixels.py png -o fundo.png [--semente m2]
  - vídeo:     python fundo_pixels.py mp4 -o slide.mp4 [--conteudo slide-sem-fundo.png] [--semente m2] [--segundos 8]
O vídeo é um loop perfeito. O primeiro quadro é igual ao PNG.
--conteudo é o slide exportado sem o fundo (PNG com transparência), colado por cima de cada quadro.
"""
import argparse, math, random, subprocess
from PIL import Image, ImageDraw

W, H = 1080, 1440
BLOCO = 120                  # 9 x 12 blocos no slide 1080x1440
TOM_MIN, TOM_MAX = 0x00, 0x16
LINHA = (255, 255, 255, 9)   # grade fina nas bordas dos blocos (~3,5%)
ANIMAM = 0.35                # parte dos blocos que troca de tom no vídeo


def campo(semente='fato-do-dia'):
    """Um bloco por casa: (x, y, tom base, anima, fase, voltas, variação do tom)."""
    r = random.Random(semente)
    cel = []
    for y in range(0, H, BLOCO):
        for x in range(0, W, BLOCO):
            base = r.choices([0x04, 0x07, 0x0A, 0x0D, 0x10, 0x13], weights=[1, 3, 4, 3, 2, 1])[0]
            anima = r.random() < ANIMAM
            alvo = r.choice([-9, -8, 9, 10, 11])
            cel.append((x, y, base, anima, r.random(), r.choice((1, 1, 2)), alvo))
    return cel


def fundo_liso():
    return Image.new('RGB', (W, H), (0, 0, 0))


def tom(c, t, segundos):
    x, y, base, anima, fase, voltas, alvo = c
    if not anima:
        return base
    k = math.sin(math.pi * (voltas * t / segundos + fase)) ** 2     # vai ao tom alvo e volta, suave, cada bloco no seu tempo
    return max(TOM_MIN, min(TOM_MAX, round(base + alvo * k)))


def quadro(t, cel, liso, segundos):
    img = liso.copy()
    d = ImageDraw.Draw(img)
    for c in cel:
        v = tom(c, t, segundos)
        d.rectangle((c[0], c[1], c[0] + BLOCO - 1, c[1] + BLOCO - 1), fill=(v, v, v))
    linhas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(linhas)
    for x in range(BLOCO, W, BLOCO):
        dl.line((x, 0, x, H), fill=LINHA, width=1)
    for y in range(BLOCO, H, BLOCO):
        dl.line((0, y, W, y), fill=LINHA, width=1)
    return Image.alpha_composite(img.convert('RGBA'), linhas)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('modo', choices=['png', 'mp4'])
    p.add_argument('-o', '--saida', required=True)
    p.add_argument('--semente', default='fato-do-dia')
    p.add_argument('--conteudo')
    p.add_argument('--segundos', type=float, default=8)
    p.add_argument('--fps', type=int, default=30)
    a = p.parse_args()

    cel, liso = campo(a.semente), fundo_liso()
    topo = Image.open(a.conteudo).convert('RGBA').resize((W, H)) if a.conteudo else None

    def pronto(t):
        q = quadro(t, cel, liso, a.segundos)
        return (Image.alpha_composite(q, topo) if topo else q).convert('RGB')

    if a.modo == 'png':
        pronto(0).save(a.saida)
        return
    n = round(a.segundos * a.fps)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(a.fps), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '12',
                           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', a.saida], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(pronto(i / a.fps).tobytes())
    ff.stdin.close()
    ff.wait()


if __name__ == '__main__':
    main()
