"""Mixa voz + efeitos (sfx.json) + trilha e junta com o vídeo mudo. Mesmo mixer do render_rapido.py da skill.
Uso: python mixar.py renders/v2-mudo.mp4 renders/v1.mp4"""
import json, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).parent
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(AQUI / 'renders/v2-mudo.mp4')], capture_output=True, text=True).stdout)
TRILHA_LUFS = -30  # cama da trilha ~16 dB abaixo da voz (-14)


def canais(f):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=channels', '-of', 'csv=p=0', str(f)],
                              capture_output=True, text=True).stdout.split()[0])


def lufs(f):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(f), '-af', 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
    return float(json.loads(e[e.rindex('{'):e.rindex('}') + 1])['input_i'])


def mixa(saida):
    trilha = AQUI / 'sons/trilha.wav'
    faixas = [(AQUI / 'fonte/voz.wav', 0.0, 1.0, '')]
    faixas += [(AQUI / f'sons/{n}.wav', t, v, '') for n, t, v in json.load(open(AQUI / 'sfx.json'))]
    ganho = 10 ** ((TRILHA_LUFS - lufs(trilha)) / 20)
    faixas.append((trilha, 0.0, ganho, f',afade=t=in:d=0.4,afade=t=out:st={DUR - 1.4:.2f}:d=1.4'))
    ins, fil = [], []
    for k, (f, t, v, extra) in enumerate(faixas):
        ins += ['-i', str(f)]
        est = 'pan=stereo|c0=c0|c1=c0' if canais(f) == 1 else 'aformat=channel_layouts=stereo'
        ms = round(max(t, 0) * 1000)
        fil.append(f'[{k}:a]aresample=48000,{est},volume={v:.4f},adelay={ms}|{ms},apad,asetpts=N/SR/TB,atrim=0:{DUR}{extra}[a{k}]')
    n = len(faixas)
    fil.append(''.join(f'[a{k}]' for k in range(n)) + f'amix=inputs={n}:duration=longest:dropout_transition=0,volume={n}[mix]')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ';'.join(fil), '-map', '[mix]', '-c:a', 'pcm_s24le', str(saida)], check=True)
    print(f'{n} faixas (voz, {n - 2} efeitos, trilha com ganho {ganho:.3f})')


def master(video, audio, saida):
    J = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(audio), '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
    d = json.loads(J[J.rindex('{'):J.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}"
          f":measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(video), '-i', str(audio), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', af, '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', str(saida)], check=True)


if __name__ == '__main__':
    video, saida = Path(sys.argv[1]), Path(sys.argv[2])
    mix = saida.with_name('mix.wav')
    mixa(mix)
    master(video, mix, saida)
    print('ok', saida)
