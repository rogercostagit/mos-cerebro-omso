"""Transcreve palavra a palavra (Whisper medium) -> fonte/palavras.json [{w,t,f}] e fonte/roteiro.txt."""
import json, whisper
m = whisper.load_model('medium')
r = m.transcribe('fonte/bruto16k.wav', language='pt', word_timestamps=True, temperature=0,
                 initial_prompt='Meu time de marketing. Apify, Claude Code, Marketing OS, GitHub, FigCraft, HyperFrames, Meta Business Suite.')
ws = [{'w': w['word'].strip(), 't': round(w['start'], 3), 'f': round(w['end'], 3)} for s in r['segments'] for w in s['words']]
json.dump(ws, open('fonte/palavras.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
open('fonte/roteiro.txt', 'w', encoding='utf-8').write('\n'.join(f"{s['start']:6.2f}-{s['end']:6.2f} {s['text'].strip()}" for s in r['segments']))
