#!/usr/bin/env python3
"""Locução em português do Brasil com o Kokoro, no computador e de graça.

    python3 locucao.py "texto da fala" saida.wav [--voz pm_alex] [--velocidade 1.0]
    python3 locucao.py --arquivo roteiro.txt saida.wav --voz pf_dora

Vozes: pf_dora (feminina), pm_alex e pm_santa (masculinas). Ouça antes de entregar: nome
próprio, sigla e termo em inglês podem sair com pronúncia errada; escreva como se fala
("Uêi protein" em vez de "Whey protein").

Na primeira vez, baixa o modelo (cerca de 120 MB) do GitHub para ~/.cache/kokoro.
Precisa de `pip install kokoro-onnx soundfile` (o ambiente.sh já instala).
Modelo: Kokoro-82M (Apache 2.0), via https://github.com/thewh1teagle/kokoro-onnx (MIT).
"""
import argparse
import sys
import urllib.request
from pathlib import Path

BASE = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
ARQUIVOS = ('kokoro-v1.0.int8.onnx', 'voices-v1.0.bin')
CACHE = Path.home() / '.cache' / 'kokoro'
VOZES = ('pf_dora', 'pm_alex', 'pm_santa')


def modelo():
    CACHE.mkdir(parents=True, exist_ok=True)
    for nome in ARQUIVOS:
        destino = CACHE / nome
        if not destino.exists() or destino.stat().st_size == 0:
            print(f'baixando {nome}...', file=sys.stderr)
            urllib.request.urlretrieve(BASE + nome, destino)
    return [str(CACHE / n) for n in ARQUIVOS]


def falar(texto, saida, voz='pm_alex', velocidade=1.0):
    try:
        import soundfile as sf
        from kokoro_onnx import Kokoro
    except ImportError:
        sys.exit('faltam pacotes: pip install kokoro-onnx soundfile')
    if voz not in VOZES:
        sys.exit(f'voz desconhecida: {voz}. Use uma destas: {", ".join(VOZES)}')
    kokoro = Kokoro(*modelo())
    amostras, taxa = kokoro.create(texto, voice=voz, speed=velocidade, lang='pt-br')
    sf.write(saida, amostras, taxa)
    return len(amostras) / taxa


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('texto', nargs='?', help='o texto da fala (ou use --arquivo)')
    ap.add_argument('saida', help='arquivo .wav de saída')
    ap.add_argument('--arquivo', help='arquivo .txt com o roteiro')
    ap.add_argument('--voz', default='pm_alex', choices=VOZES)
    ap.add_argument('--velocidade', type=float, default=1.0, help='1.0 é normal; 1.1 é 10%% mais rápido')
    a = ap.parse_args()
    texto = Path(a.arquivo).read_text(encoding='utf-8') if a.arquivo else a.texto
    if not texto:
        ap.error('passe o texto ou --arquivo')
    segundos = falar(texto.strip(), a.saida, a.voz, a.velocidade)
    print(f'gravado {a.saida} ({segundos:.1f} s, voz {a.voz})')
