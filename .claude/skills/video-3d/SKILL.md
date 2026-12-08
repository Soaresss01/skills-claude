---
name: video-3d
description: "Índice de 3D para vídeo: guias práticos de three.js (cena, câmera, materiais PBR e vidro, luz e HDRI, sombras, texto 3D, shaders GLSL/TSL, pós-processamento com bloom e profundidade de campo, glTF, React Three Fiber para Remotion), partículas, fundos em shader e formatos 3D prontos para Reels (vista explodida de produto, explicativo 3D cartoon, low-poly, mapa 3D com rota, voxel, abertura de título 3D). Use para qualquer elemento ou cena 3D num vídeo. 3D, WebGL, three.js, particles, shaders."
---

# 3D para vídeo: índice

## Onde ficam

As skills deste índice ficam em `biblioteca/` na raiz do repositório skills-claude, fora de
`.claude/skills/` de propósito: assim a lista de skills não lota. A partir do "Base
directory" desta skill, a raiz é `../../..` (nesta máquina costuma ser
`/home/user/skills-claude`). Para usar uma, leia o `SKILL.md` dela inteiro e siga como se ela
tivesse sido chamada. Caminhos relativos dentro dela partem da pasta dela.

## Qual caminho usar

- **Render de produto com cara de estúdio (o padrão para cliente):** Blender 5.3 em Cycles,
  como módulo Python. Luz de área, reflexo anisotrópico, profundidade de campo e borrão de
  movimento de verdade. Rode `preparar_blender` (de `ferramentas/ambiente.sh`) e use
  `$BLENDER_PY`. Os quadros saem em PNG e o ffmpeg junta num MP4 que entra no HyperFrames
  como `<video>`, com tipografia e interface por cima.
  - Exemplo completo: `Projetos-de-Video/repertorio/forja-academia/marca/3d/kit.py` (peças
    feitas por torno, materiais, coroa de luz, câmera com chaves por quadro) e
    `2026-12-07-manifesto/projeto/blender/` (`planos.py`, `rastreio.py` para prender
    elementos 2D ao 3D, `codificar.sh` com bloom em RGB).
  - Tempo medido aqui, 4 núcleos: cerca de 11 s por quadro em 1080x1920, com 12 amostras,
    limiar adaptativo de 0,05 e o redutor OIDN. Um filme de 20 s leva umas 2 h: faça a
    prévia em 270x480 (1 s por quadro, 1 a cada 3 quadros), aprove, e deixe o final rodando
    em segundo plano enquanto monta a composição.
  - Erros já vistos: `import bpy` antes de `import bmesh`; o nó Mix repete os nomes A e B
    (pegue o soquete pelo `identifier`, como `A_Color`); bloom com `blend` do ffmpeg precisa
    de `format=gbrp` antes, senão a soma acontece em YUV e a imagem fica roxa.
- **3D leve dentro da página (three.js no HyperFrames):** texto 3D, partículas, logo girando,
  formas simples. Por software, a qualidade de material e luz é limitada: não use para o
  produto principal do vídeo.

## Referência completa

- Skill `threejs` (já na lista): código-fonte, documentação e 620 exemplos oficiais do three.js
  r187. Use para conferir API, assinatura e caminho de import.
- Skill `hyperframes-registry` (já na lista): blocos 3D prontos do HyperFrames, como
  `glass-shard-title`, `cuboid-carousel`, `orbit-card`, `wireframe-portal-title` e
  `frost-sequence-camera-orbit`. Veja primeiro se um deles resolve.

## Guias de three.js: `biblioteca/threejs-skills/skills/`

| Skill | Quando ler |
|---|---|
| `threejs-fundamentals` | Montar a cena: câmera, renderer, tone mapping, loop, hierarquia. |
| `threejs-geometry` | Formas, texto 3D extrudado, instancing, nuvem de pontos, linhas. |
| `threejs-materials` | PBR, metal, vidro (transmission), clearcoat, toon, iridescência. |
| `threejs-lighting` | Luzes, sombras, iluminação HDRI/environment, light probes. |
| `threejs-textures` | Imagens, espaço de cor, UV, HDR, KTX2, render targets. |
| `threejs-shaders` | GLSL próprio, estender material pronto, o mesmo em TSL. |
| `threejs-postprocessing` | Bloom, profundidade de campo, oclusão de ambiente, grão, efeitos de tela. |
| `threejs-animation` | Keyframes, animação de glTF, morph targets, movimento procedural. |
| `threejs-loaders` | Carregar glTF (Draco/meshopt/KTX2), HDR e EXR. |
| `threejs-asset-pipeline` | Encolher modelos glTF pesados (gltf-transform). |
| `threejs-performance` | Cena lenta: draw calls, instancing, LOD, sombras. |
| `threejs-react-three-fiber` | 3D em React, para usar dentro do Remotion (`@remotion/three`). |

## Partículas e shaders: `biblioteca/webgl-animation-skills/skills/`

- `particle-system`: confete, faíscas, fumaça, neve, poeira, rede de pontos e constelações.
- `shader-glsl`: fundos de gradiente, noise e plasma, e transições de imagem (dissolve,
  deslocamento, glitch).

## Formatos 3D prontos para Reels: `biblioteca/claude-animation-skills/skills/`

| Skill | O que faz | Ideia para os clientes |
|---|---|---|
| `breakdown` | Vista explodida 3D: o objeto se desmonta em camadas. | Pote de suplemento, relógio esportivo, tênis. |
| `zach-d-films` | Explicativo 3D cartoon do tipo "e se...", com pessoas procedurais. | "O que acontece com seu corpo se você parar de comer açúcar." |
| `low-poly` | Estética PS1/N64: pixels grossos, vértices tremendo, dithering. | Vídeo nostálgico e chamativo. |
| `map-route` | Cidade 3D limpa e uma rota se desenhando com a câmera seguindo. | Percurso de corrida, pedal, trilha. |
| `minecraft` | Voxel: algo se constrói bloco a bloco. | Conteúdo leve ou infantil. |

O kit dessas skills (`biblioteca/claude-animation-skills/kit`) instala `three`, `playwright`
e uma fonte com `bash kit/setup.sh`. O Playwright dele é de outra versão: se ele pedir para
baixar navegador, aponte `executablePath` para
`/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`.

## Abertura de título 3D

`biblioteca/motion-graphics-charlie/skills/title-sequence-3d`: abertura cinematográfica de
8 a 15 s, com a câmera atravessando uma cena iluminada onde aparecem nomes ou marcas.

## Neste ambiente

- Não há GPU: o Chrome headless roda o WebGL por software. Cenas pesadas renderizam devagar.
  Use poucas luzes com sombra, mapas de sombra moderados e pós-processamento enxuto, e teste
  com poucos quadros antes do render final.
- Para iluminação sem baixar HDRI, use o `RoomEnvironment` dos addons do three.js com
  `PMREMGenerator`. Ele é procedural e não depende de rede.
- Texto 3D: o pacote `three` do npm não traz mais as fontes de exemplo. Use a fonte do
  cliente (TTF/OTF) com o `TTFLoader` dos addons, que precisa do pacote `opentype.js`, ou
  baixe as fontes de exemplo do GitHub:
  `https://raw.githubusercontent.com/mrdoob/three.js/r187/examples/fonts/helvetiker_bold.typeface.json`.
- No HyperFrames (testado em 7 dez. 2026, 1080x1920): texto 3D simples com bloom leva cerca
  de 0,5 s por quadro; uma cena completa, com sombras, bloom e faíscas, cerca de 1,2 s por
  quadro (o filme de 20 s da FORJA levou 12 min). Conte com isso ao planejar:
  - Desenhe a cena no evento `hf-seek` (veja `runtimes.md` da skill `hyperframes`).
  - O carregamento pesado entra como promessa com nome:
    `window.__hf.buildReady["cena"] = promessa`.
  - Se a composição não tiver timeline GSAP, marque a raiz com `data-no-timeline`. Sem isso,
    o render espera 45 s à toa.
  - Crie o renderer com `preserveDrawingBuffer: true`.
  - Renderize com
    `PUPPETEER_EXECUTABLE_PATH=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`.
    Com o headless shell, a captura usa o modo `beginframe`, que é mais rápido.
- three.js e os demais pacotes vêm do npm, que está liberado. Os bancos de modelos e HDRIs
  (Poly Haven, Sketchfab) não estão: modelos e texturas vêm do cliente ou são feitos em código.

Licenças: MIT (CloudAI-X, iart.ai, Artem Novitckii, Charlie Hills). Detalhes em
`biblioteca/README.md`.
