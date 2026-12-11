"""Transcreve cada frase (trecho entre silêncios) sozinha, com prompt literal, e mostra palavras esticadas."""
import json, re, subprocess, whisper
SRC = 'fonte/bruto16k.wav'
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', SRC, '-af', 'silencedetect=noise=-38dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='ignore')
ini = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', r.stderr)]
fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
A = whisper.load_audio(SRC); m = whisper.load_model('medium')
cur, frases = 0.0, []
for a, b in zip(ini, fim):
    if a - cur > 0.15: frases.append((cur, a))
    cur = b
frases.append((cur, len(A) / 16000))
for a, b in frases:
    t = m.transcribe(A[int(max(0, a - 0.05) * 16000):int((b + 0.05) * 16000)], language='pt', temperature=0,
                     initial_prompt='Hum, tá? Então, né, tipo... Ah, tá bom. É, né? Tá.', condition_on_previous_text=False)['text'].strip()
    print(f'{a:6.2f}-{b:6.2f} | {t}')
ws = json.load(open('fonte/palavras.json', encoding='utf-8'))
print('esticadas:', [(w['w'], w['t'], w['f'], round(w['f'] - w['t'], 2)) for w in ws if w['f'] - w['t'] > 0.5])
