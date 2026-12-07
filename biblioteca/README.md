# Biblioteca de skills de vídeo

Skills de terceiros, guardadas aqui e não em `.claude/skills/`, para a lista de skills do
Claude Code não lotar. A lista tem um limite de espaço: quando passa dele, as descrições
somem e o Claude deixa de saber quando usar cada skill. Por isso, cada grupo da biblioteca
entra na lista como um índice só, e cada índice diz quando usar cada skill daqui:

| Índice (em `.claude/skills/`) | O que cobre |
|---|---|
| `gsap` | As skills oficiais do GSAP. |
| `video-3d` | three.js, partículas, shaders e formatos 3D para Reels. |
| `animacoes-explicativas` | Dados animados, explicativos ilustrados e promos. |
| `edicao-reels` | Edição de vídeo gravado (pessoa falando), B-roll, legendas e exportação. |
| `direcao-motion` | Direção de arte, composição, cor, tipografia, logo, ritmo e briefing do cliente. |

A `sound-effects` ficou em `.claude/skills/` como skill normal, com a biblioteca de sons CC0
dela.

## Origem e licença

Todas permitem uso comercial (vídeo para cliente). Cada pasta traz o `LICENSE` original. Os
arquivos não foram mudados: só vieram as skills escolhidas, sem demos, imagens do README e
testes.

| Pasta | Origem | Commit | Licença | Skills |
|---|---|---|---|---|
| `gsap-skills` | https://github.com/greensock/gsap-skills (oficial) | `aed9cfd` | MIT | gsap-core, gsap-timeline, gsap-plugins, gsap-utils, gsap-performance |
| `threejs-skills` | https://github.com/CloudAI-X/threejs-skills | `0e18186` | MIT | 12 guias de three.js (todos menos interaction) |
| `webgl-animation-skills` | https://github.com/iart-ai/webgl-animation-skills | `0041933` | MIT | particle-system, shader-glsl |
| `motion-design-skills` | https://github.com/iart-ai/motion-design-skills | `b85e50c` | MIT | animation-principles, beat-sync-editing, color-motion, logo-animation, motion-art-direction, motion-background, shot-composition |
| `kinetic-typography-skills` | https://github.com/iart-ai/kinetic-typography-skills | `2b79c81` | MIT | kinetic-typography |
| `tiktok-video-skills` | https://github.com/iart-ai/tiktok-video-skills | `88e7152` | MIT | short-form-video, lower-thirds, caption-animation, countdown-video |
| `b-roll-skills` | https://github.com/iart-ai/b-roll-skills | `bcd5674` | MIT | talking-head-b-roll |
| `claude-editing-skills` | https://github.com/artemnovitckii/claude-editing-skills | `beff6b8` | MIT | 11 formatos de Reel com pessoa falando, e o `kit/` |
| `claude-animation-skills` | https://github.com/artemnovitckii/claude-animation-skills | `53f914f` | MIT | breakdown, graph, kurzgesagt, low-poly, map-route, minimalistic-graphics, stick-figure, zach-d-films, dan-koe, minecraft, e o `kit/` |
| `motion-graphics-bart` | https://github.com/Barty-Bart/motion-graphics | `3d83d98` | MIT | explainer-default, explainer-engaging, explainer-high-energy, motion-broll, object-separation (e a `sound-effects`, em `.claude/skills/`) |
| `motion-graphics-charlie` | https://github.com/charlie947/motion-graphics-skills | `229022e` | MIT | brand-intake, reference-to-motion, motion-brief-writer, motion-prompt-writer, motion-effects, animated-chart, milestone-reveal, title-sequence-3d, launch-video, vox-explainer, loop-cover, reel-export |
| `video-toolkit-digitalsamba` | https://github.com/digitalsamba/claude-code-video-toolkit | `8938de1` | MIT | ffmpeg, video-design |
| `anthropic-skills` | https://github.com/anthropics/skills | `c82f95b` | Apache 2.0 (um `LICENSE.txt` em cada skill) | frontend-design, canvas-design, theme-factory, algorithmic-art |

Os sons da `sound-effects` são CC0, e a lista com a origem de cada um está nela
(`LICENSES.md` e `sfx/manifest.json`).

## Avaliadas e deixadas de fora

- **Vibha-Ramprakash/claude-video-effects** (56 efeitos para vídeo falado): licença PolyForm
  Noncommercial, que proíbe trabalho pago.
- **lemomo-ai/lemo-opuscar** (99 estilos de filme): os textos e as skills são CC BY-NC 4.0,
  só para uso não comercial.
- **vibe-motion/skills**: não tem licença, e algumas skills chamam sites de terceiros.
- **kurbaitaev/ghost-editor**: muito preso ao fluxo do autor (vários agentes por vídeo, busca
  de imagens em sites bloqueados aqui, foco em russo).
- **heygen-com/skills** (avatar, tradução e vídeo da HeyGen): só funcionam com conta e chave
  da HeyGen.
- Partes das coleções que não servem para vídeo: GSAP ScrollTrigger/React/Vue, After Effects,
  slideshow e figma do HyperFrames.

## `_adaptadores/`

Scripts próprios para fazer as skills funcionarem neste ambiente sem mudar os arquivos delas:

- `transcrever_local.py`: transcreve na CPU, com faster-whisper, no mesmo formato que o
  `claude-editing-skills/kit` espera da API da Groq. Dispensa a `GROQ_API_KEY`.

## Atualizar

Clone de novo o repositório de origem, troque as pastas das skills listadas acima pelas de
lá e atualize o commit nesta tabela. Leia o que mudou antes, principalmente os scripts.
