#!/usr/bin/env python3
"""Transcreve um vídeo ou áudio no computador, sem API, com o tempo de cada palavra.

    python3 transcrever_local.py <video> [--out arquivo.json] [--language pt] [--model small]

Grava <video>.transcript.json no mesmo formato do kit/transcribe.py das skills de edição
(claude-editing-skills), que usa a API da Groq. Como o kit reaproveita esse arquivo quando
ele já existe, rodar este script antes dispensa a GROQ_API_KEY.

Formato: {"text", "segments": [{"start", "end", "text"}], "words": [{"word", "start",
"end"}], "duration", "model"}, com os tempos em segundos desde o início do vídeo.

Precisa de `pip install faster-whisper`. O modelo baixa do Hugging Face na primeira vez
(small: ~470 MB; medium: ~1,5 GB). Roda na CPU.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

# O download pelo protocolo Xet do Hugging Face usa servidores bloqueados neste ambiente; o
# download HTTP normal (huggingface.co e us.aws.cdn.hf.co) está liberado.
os.environ.setdefault('HF_HUB_DISABLE_XET', '1')

# Um começo de frase cheio de hesitações faz o Whisper transcrever ao pé da letra, sem
# limpar repetições, e assim o tempo das palavras não fica errado.
PRIMING = {
    'pt': 'Hum, então, é, tipo, assim, né, olha, é que, tá.',
    'en': 'Um, so, uh, the the thing is, wait, okay. So, like, verbatim.',
}


def duration(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                   '-of', 'default=nw=1:nk=1', str(path)])
    return float(out)


def load_audio(path, rate=16000):
    """Decodifica com o ffmpeg do sistema (mono, 16 kHz). Evita o PyAV, que muda de API entre versões."""
    import numpy as np
    pcm = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(path), '-f', 's16le', '-ac', '1',
                          '-ar', str(rate), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0


def transcribe(path, out=None, language=None, model_size='small'):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit('faster-whisper não está instalado: pip install faster-whisper')
    path = Path(path).resolve()
    out = Path(out) if out else path.with_name(path.stem + '.transcript.json')
    model = WhisperModel(model_size, device='cpu', compute_type='int8')
    segs, info = model.transcribe(load_audio(path), language=language, word_timestamps=True,
                                  initial_prompt=PRIMING.get(language or '', None),
                                  condition_on_previous_text=False, temperature=0.0)
    words, segments, text = [], [], []
    for s in segs:
        segments.append(dict(start=round(s.start, 3), end=round(s.end, 3), text=s.text))
        text.append(s.text.strip())
        for w in s.words or []:
            words.append(dict(word=w.word.strip(), start=round(w.start, 3), end=round(w.end, 3)))
    data = dict(text=' '.join(text), segments=segments, words=words, duration=duration(path),
                model=f'faster-whisper-{model_size}', language=info.language)
    out.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('video')
    ap.add_argument('--out')
    ap.add_argument('--language', help='código do idioma (pt, en...). Sem ele, o Whisper detecta.')
    ap.add_argument('--model', default='small', help='tiny, base, small, medium, large-v3')
    a = ap.parse_args()
    p = transcribe(a.video, a.out, a.language, a.model)
    d = json.loads(p.read_text())
    print(f'gravado {p}  ({len(d["words"])} palavras, idioma {d.get("language")})')
    for s in d['segments']:
        print(f'{s["start"]:7.2f}-{s["end"]:7.2f}  {s["text"].strip()}')
