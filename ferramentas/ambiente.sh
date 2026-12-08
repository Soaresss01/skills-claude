#!/usr/bin/env bash
# Prepara a sessão para fazer vídeo neste ambiente de nuvem. Rode no começo de cada conversa:
#
#   source /home/user/skills-claude/ferramentas/ambiente.sh
#
# O que faz:
# - liga os ganchos do Git LFS nos dois repositórios (sem eles, um push manda só o ponteiro
#   dos vídeos e o arquivo de verdade nunca chega ao GitHub);
# - desliga a telemetria do HyperFrames;
# - aponta o HyperFrames para o Chrome headless shell, que captura no modo mais rápido;
# - faz o Hugging Face baixar pelo endereço liberado (sem o protocolo Xet, que está bloqueado);
# - cria, uma vez, um Python com faster-whisper (legenda) e kokoro-onnx (locução);
# - aponta $BLENDER_PY para o Blender como módulo Python (render 3D de estúdio em Cycles).
#   Ele não vem instalado (são uns 430 MB): rode `preparar_blender` quando for usar 3D.

_FERRAMENTAS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
_RAIZ="$(dirname "$(dirname "$_FERRAMENTAS")")"

for _repo in "$_RAIZ/Projetos-de-Video" "$_RAIZ/skills-claude"; do
  [ -d "$_repo/.git" ] && git -C "$_repo" lfs install --local --skip-smudge >/dev/null
done

export HYPERFRAMES_NO_TELEMETRY=1
export HF_HUB_DISABLE_XET=1

_HS="$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1)"
if [ -n "$_HS" ]; then
  export PUPPETEER_EXECUTABLE_PATH="$_HS"  # HyperFrames
  export VIDEO_CHROME="$_HS"               # Remotion: --browser-executable="$VIDEO_CHROME"
fi

export VIDEO_VENV="${VIDEO_VENV:-$HOME/.cache/video-venv}"
if [ ! -x "$VIDEO_VENV/bin/python" ]; then
  echo "criando o Python de vídeo em $VIDEO_VENV (só na primeira vez)..."
  python3 -m venv "$VIDEO_VENV" && "$VIDEO_VENV/bin/pip" install -q faster-whisper kokoro-onnx soundfile
fi
export VIDEO_PY="$VIDEO_VENV/bin/python"

# Blender 5.3 como módulo (PyPI "bpy", para Python 3.13): Cycles na CPU, sem janela.
export BLENDER_VENV="${BLENDER_VENV:-$HOME/.cache/blender-venv}"
export BLENDER_PY="$BLENDER_VENV/bin/python"
preparar_blender() {
  if "$BLENDER_PY" -c "import bpy" 2>/dev/null; then echo "Blender pronto: $BLENDER_PY"; return 0; fi
  echo "instalando o Blender (bpy 5.3.0, ~430 MB) em $BLENDER_VENV..."
  uv venv --python "$VIDEO_VENV/bin/python3" "$BLENDER_VENV" >/dev/null &&
    VIRTUAL_ENV="$BLENDER_VENV" uv pip install -q bpy==5.3.0 fonttools brotli &&
    "$BLENDER_PY" -c "import bpy; print('Blender', bpy.app.version_string, 'pronto:', '$BLENDER_PY')"
}

echo "ambiente de vídeo pronto: LFS ligado, Chrome em ${_HS:-padrão}, Python em $VIDEO_PY"
unset _FERRAMENTAS _RAIZ _repo _HS
