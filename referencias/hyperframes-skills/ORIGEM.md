# Skills oficiais do HyperFrames

O HyperFrames, da HeyGen, transforma HTML em vídeo: cada cena é uma página com
animação GSAP, e o programa grava quadro a quadro em MP4. As skills de motion desta
coleção (motion-doctrine, seam-craft, cut-the-curve, oversized-cursor,
captions-overlay e changelog-video) foram escritas para ele e dependem destas.

As 7 skills ficam em `.claude/skills/<nome>/`, no mesmo nível das outras:

- `hyperframes`: a porta de entrada. Ler primeiro para qualquer vídeo no HyperFrames:
  regras de render, fluxo de trabalho, legendas, som, formatos (vertical, explainer,
  3D, música...).
- `hyperframes-cli`: os comandos (`init`, `check`, `preview`, `render`, `transcribe`...).
- `hyperframes-registry`: catálogo com uns 450 blocos e componentes prontos
  (transições, títulos, texto cinético, legendas, gráficos, mapas, 3D, movimentos de
  câmera), instalados com `npx hyperframes add <nome>`.
- `media-use`: música, efeitos sonoros, imagens, ícones, logos, locução, transcrição,
  recorte de fundo, correção de cor (LUTs) e mixagem.
- `reverse-any-video`: reconstrói um vídeo pronto como projeto editável, conferindo
  quadro a quadro. Serve para estudar os vídeos de referência.
- `style-sampling`: faz um vídeo novo num estilo já testado (explainer de colagem,
  finanças, ciência animada, marca em 3D, true crime em 3D).
- `remotion-to-hyperframes`: traz trabalho feito em Remotion, Lottie, Three.js, p5.js,
  After Effects ou Blender para o HyperFrames.

Ficaram de fora `slideshow` (apresentações ao vivo) e `figma` (precisa do Figma
conectado).

Origem: https://github.com/heygen-com/hyperframes, pasta `skills/`, commit `61bc352`
(7 dez. 2026), a mesma versão do programa no npm: `hyperframes@0.10.21`. Licença
Apache 2.0, em `LICENSE` nesta pasta; `CREDITS.md` lista as licenças de terceiros
(modelos e peças 3D do catálogo). Os arquivos são iguais aos de lá; só os testes
(`*.test.mjs`) não vieram.

## Telemetria

O programa manda contagens de uso anônimas. Para desligar, rode os comandos com
`HYPERFRAMES_NO_TELEMETRY=1` (ou `DO_NOT_TRACK=1`) ou use
`npx hyperframes telemetry disable`.

## Atualizar

Clone de novo https://github.com/heygen-com/hyperframes e troque as 7 pastas acima
pelas de `skills/` de lá, sem os `*.test.mjs`. Depois, atualize o commit e a versão
acima. A versão das skills deve bater com a do programa usado nos projetos.
