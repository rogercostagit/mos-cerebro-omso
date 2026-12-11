"""Corta os silêncios da gravação (fica 0,22 s de respiro) e trata a voz. Gera fonte/voz.wav e fonte/palavras-final.json."""
import json, re, subprocess
SRC = 'fonte/bruto.m4a'
RESPIRO = 0.22
CORTES = []  # (início, fim) em segundos da gravação: muletas e repetições achadas pelo muletas.py
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', SRC, '-af', 'highpass=f=70,silencedetect=noise=-38dB:d=0.30', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='ignore')
ini = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', r.stderr)]
fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
dur = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr).group(3)) + 60 * int(re.search(r'Duration: (\d+):(\d+)', r.stderr).group(2))
sil = list(zip(ini, fim + [dur] * (len(ini) - len(fim))))
# trechos mantidos: tudo menos o miolo de cada silêncio
manter, cur = [], 0.0
for a, b in sil:
    if a <= 0.05:                         # silêncio do começo: começa 0,05 s antes da fala
        cur = max(0, b - 0.05); continue
    corte_a, corte_b = a + RESPIRO / 2, b - RESPIRO / 2
    if corte_b > corte_a:
        manter.append((cur, corte_a)); cur = corte_b
manter.append((cur, min(dur, (sil[-1][0] + 0.25) if sil and sil[-1][1] >= dur - 0.01 else dur)))
for c, d in CORTES:
    manter = [p for a, b in manter for p in ([(a, b)] if d <= a or c >= b else [(a, c), (d, b)])]
manter = [(a, b) for a, b in manter if b - a > 0.02]
filt = ''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={b - a - 0.006:.3f}:d=0.006[s{i}];' for i, (a, b) in enumerate(manter))
filt += ''.join(f'[s{i}]' for i in range(len(manter))) + f'concat=n={len(manter)}:v=0:a=1,highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[o]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', SRC, '-filter_complex', filt, '-map', '[o]', '-ar', '48000', '-ac', '1', 'fonte/voz.wav'], check=True)


def mapa(t):
    out = 0.0
    for a, b in manter:
        if t <= a:
            return out
        if t <= b:
            return out + t - a
        out += b - a
    return out


ws = json.load(open('fonte/palavras.json', encoding='utf-8'))
dentro = lambda w: any(c <= (w['t'] + w['f']) / 2 <= d for c, d in CORTES)
fin = [{'w': w['w'], 't': round(mapa(w['t']), 3), 'f': round(mapa(w['f']), 3)} for w in ws if not dentro(w)]
print('palavras cortadas:', ' '.join(w['w'] for w in ws if dentro(w)))
json.dump(fin, open('fonte/palavras-final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
total = sum(b - a for a, b in manter)
print(len(sil), 'silencios;', round(dur,2), '->', round(total,2)); print(manter)
open('fonte/dur-voz.txt', 'w').write(str(round(total, 2)))
