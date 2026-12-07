---
name: edicao-reels
description: "Índice de edição de vídeo gravado para Reels, TikTok e Shorts, principalmente pessoa falando para a câmera: formatos prontos (texto atrás da pessoa, tela dividida, tier list, storytelling, cards girando em 3D, troca de fundo, 3 versões para teste), B-roll animado no tempo da fala, recorte da pessoa ou produto, legendas palavra a palavra, gancho e estrutura de vídeo curto, nome na tela, contagem regressiva, exportação 1080x1920 dentro das zonas seguras e ffmpeg. Use ao editar filmagem real. Talking head, b-roll, captions, reels export."
---

# Edição de Reels: índice

## Onde ficam

As skills deste índice ficam em `biblioteca/` na raiz do repositório skills-claude, fora de
`.claude/skills/` de propósito: assim a lista de skills não lota. A partir do "Base
directory" desta skill, a raiz é `../../..` (nesta máquina costuma ser
`/home/user/skills-claude`). Para usar uma, leia o `SKILL.md` dela inteiro e siga como se ela
tivesse sido chamada. Caminhos relativos dentro dela partem da pasta dela.

## Fluxo básico de um vídeo gravado

1. **Estrutura:** `tiktok-video-skills/skills/short-form-video` traz gancho nos primeiros
   segundos, estrutura e retenção.
2. **Transcrição com tempo de cada palavra:** pela skill `media-use` (HyperFrames, whisper
   local) ou pelo `_adaptadores/transcrever_local.py` (abaixo).
3. **Corte:** tirar pausas, repetições e tomadas ruins. Os comandos estão em
   `video-toolkit-digitalsamba/skills/ffmpeg`.
4. **Formato visual:** escolher um formato da tabela abaixo, ou montar no HyperFrames.
5. **Legendas:** a skill `captions-overlay` (já na lista) define o modelo. Para karaokê ou
   palavra a palavra, use `tiktok-video-skills/skills/caption-animation`.
6. **Som:** skill `sound-effects` (já na lista).
7. **Exportação:** `motion-graphics-charlie/skills/reel-export` entrega 1080x1920, conteúdo
   dentro das zonas seguras do Instagram e do TikTok, H.264 yuv420p.

## Formatos com a pessoa falando: `biblioteca/claude-editing-skills/skills/`

| Skill | Visual | Bom para |
|---|---|---|
| `behind-the-person` | A pessoa recortada na frente de um painel (gráfico, posts, print), com palavras grandes no peito. | Dado forte, prova social. |
| `split-screen` | Metade de cima com animação e título, metade de baixo com a pessoa. | Passo a passo, dica rápida. |
| `explainer` | A pessoa num painel arredondado, com a cabeça "saindo" da borda. | Aula curta. |
| `ranking-list` | Tier list de S a F no peito, com os itens caindo no lugar ao serem citados. | "Ranqueando suplementos", "melhores exercícios". |
| `storytelling` | Três cards de imagem em cima e título em caixa preta. | História de transformação de aluno. |
| `trial-reels` | Três versões visuais do mesmo clipe para testar no Instagram. | Descobrir o visual que engaja mais. |
| `orbit-reel` | Cards girando em 3D em volta da pessoa, passando atrás da cabeça. | Abertura de impacto. |
| `scene-switch` | Fundos fotográficos trocando atrás da pessoa recortada. | Viagem, ambientes, antes e depois. |
| `picture-stack` | Fotos flutuando acima da pessoa; uma ganha foco. | Mostrar exemplos. |
| `visual-notes` | Uma imagem vai da vista completa para um detalhe. | Explicar rótulo de alimento ou postura. |
| `shape-shift` | Match cut entre objetos redondos com a pessoa embaixo. | Transição criativa. |

Antes do primeiro uso, prepare o kit (`biblioteca/claude-editing-skills/kit`):

```bash
mkdir -p kit/vendor && curl -fsSL https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js -o kit/vendor/gsap.min.js
bash kit/setup.sh --cutout
```

A primeira linha existe porque o setup baixaria o GSAP do cdnjs, que está bloqueado aqui, e
ele pula esse passo se o arquivo já existe. O `--cutout` baixa o modelo de recorte
(RobustVideoMatting) do GitHub.

O kit transcreve pela API da Groq (`GROQ_API_KEY`). Sem a chave, rode antes:

```bash
python3 biblioteca/_adaptadores/transcrever_local.py <video> --language pt
```

Isso grava o mesmo `<video>.transcript.json` que o kit procura antes de chamar a Groq.

## B-roll e recorte

| Skill | O que faz |
|---|---|
| `motion-graphics-bart/skills/motion-broll` | B-roll animado no tempo das palavras, num estilo de "uma forma que se transforma". Transcreve local (faster-whisper). |
| `b-roll-skills/skills/talking-head-b-roll` | Decide frase a frase entre mostrar a pessoa, sobrepor um gráfico ou usar tela cheia. |
| `motion-graphics-bart/skills/object-separation` | Separa pessoa, produto ou mão do fundo com SAM 2 (o modelo baixa do Hugging Face). |

A skill `media-use` também faz recorte de fundo e correção de cor (LUTs).

## Outros elementos

- `tiktok-video-skills/skills/lower-thirds`: nome e cargo animados na tela.
- `tiktok-video-skills/skills/countdown-video`: contagem regressiva (desafio, aula ao vivo).
- `video-toolkit-digitalsamba/skills/ffmpeg`: converter, cortar, comprimir, extrair áudio,
  ajustar tamanho.

## Regras

- Nunca escreva na tela algo que a pessoa não disse. Números e nomes vêm da fala ou do material
  do cliente.
- Legenda é uma camada por cima do vídeo: não reserve uma faixa embaixo (veja a
  `captions-overlay`).
- Vídeos brutos de clientes ficam no repositório Projetos-de-Video, com Git LFS.

Licenças: MIT (Artem Novitckii, Bart, iart.ai, Charlie Hills, Digital Samba). Detalhes em
`biblioteca/README.md`.
