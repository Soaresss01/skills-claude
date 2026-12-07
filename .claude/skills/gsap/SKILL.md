---
name: gsap
description: "Índice das skills oficiais do GSAP (GreenSock), a biblioteca de animação das composições HTML do HyperFrames: núcleo (to/from/fromTo, easing, stagger), timelines e parâmetro de posição, plugins (SplitText, MorphSVG, DrawSVG, MotionPath, CustomEase, Flip, ScrambleText, física), gsap.utils (mapRange, interpolate, random, snap, wrap) e performance. Use ao escrever, revisar ou corrigir animação GSAP num vídeo. Official GSAP skills: core, timeline, plugins, utils, performance."
---

# GSAP: índice das skills oficiais

## Onde ficam

As skills deste índice ficam em `biblioteca/gsap-skills/skills/<nome>/SKILL.md`, na raiz do
repositório skills-claude, fora de `.claude/skills/` de propósito: assim a lista de skills não
lota. A partir do "Base directory" desta skill, a raiz é `../../..` (nesta máquina costuma ser
`/home/user/skills-claude`). Para usar uma, leia o `SKILL.md` dela inteiro e siga como se ela
tivesse sido chamada.

| Skill | Quando ler |
|---|---|
| `gsap-core` | Qualquer animação: `gsap.to/from/fromTo`, duração, easing, stagger, defaults. |
| `gsap-timeline` | Sequenciar cenas e elementos: `gsap.timeline()`, parâmetro de posição (`"<"`, `">"`, `"+=0.2"`, rótulos), timelines aninhadas. |
| `gsap-plugins` | Texto quebrado em letras/palavras/linhas (SplitText), morph de forma (MorphSVG), traço se desenhando (DrawSVG), objeto seguindo caminho (MotionPath), curvas próprias (CustomEase, CustomBounce, CustomWiggle), Flip, ScrambleText, Physics2D. |
| `gsap-utils` | Movimento procedural: `mapRange`, `interpolate`, `normalize`, `clamp`, `snap`, `wrap`, `distribute`, `random`. |
| `gsap-performance` | Animação travando ou pesada: transforms em vez de layout, `will-change`, menos repaints. |

Ficaram de fora ScrollTrigger, React e Vue/Svelte: vídeo não rola página e o Remotion anima
com `interpolate`/`spring`, não com GSAP.

## Regras para vídeo

- No HyperFrames, siga o contrato de render da skill `hyperframes`: a timeline nasce pausada e
  é registrada em `window.__timelines`, e quem controla o tempo é o render (seek quadro a
  quadro). Para o movimento entre cenas, leia antes a `motion-doctrine`.
- Render determinístico: nada de `Math.random()` ou `Date.now()` decidindo o quadro na hora do
  seek. Gere os valores aleatórios uma vez, antes de montar a timeline.
- Todos os plugins (SplitText, MorphSVG, DrawSVG etc.) são grátis e vêm no pacote `gsap` do
  npm. Prefira uma cópia local (`node_modules/gsap/dist/*.min.js` dentro de `assets/` do
  projeto); o jsDelivr também está liberado neste ambiente.

Licença: MIT (GreenSock). Origem e versão em `biblioteca/README.md`.
