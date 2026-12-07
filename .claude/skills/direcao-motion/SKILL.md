---
name: direcao-motion
description: "Índice de direção de arte e ofício de motion design para vídeo: linguagem de movimento, composição de quadro, paleta e transição de cor, escala tipográfica e regras 16:9/9:16, tipografia cinética, animação de logo, fundos animados (gradiente, mesh, aurora, shader), corte no beat (J-cut, L-cut, match cut), 12 princípios da animação, 16 efeitos premium, temas prontos, arte generativa e o briefing do cliente (kit de marca, vídeos de referência virando roteiro). Use para decidir o visual antes de animar e para deixar o vídeo com cara de profissional."
---

# Direção de motion: índice

## Onde ficam

As skills deste índice ficam em `biblioteca/` na raiz do repositório skills-claude, fora de
`.claude/skills/` de propósito: assim a lista de skills não lota. A partir do "Base
directory" desta skill, a raiz é `../../..` (nesta máquina costuma ser
`/home/user/skills-claude`). Para usar uma, leia o `SKILL.md` dela inteiro e siga como se ela
tivesse sido chamada. Caminhos relativos dentro dela partem da pasta dela.

## Ordem para um vídeo de cliente

1. **Marca:** `motion-graphics-charlie/skills/brand-intake` faz uma entrevista curta e lê de 3
   a 5 imagens de referência. Sai um `brand.md` com cores, fontes, tom e o que nunca fazer.
   Faça uma vez por cliente e guarde na pasta do cliente no Projetos-de-Video.
2. **Referência:** `motion-graphics-charlie/skills/reference-to-motion` transforma vídeos que
   você admira em roteiro cena a cena com a marca do cliente. Os vídeos de
   `referencias/motion *.mp4` servem aqui. Para reconstruir um vídeo inteiro e estudar, use a
   skill `reverse-any-video`.
3. **Brief:** `motion-graphics-charlie/skills/motion-brief-writer` transforma a ideia solta num
   brief preciso; `motion-prompt-writer` escreve o prompt de 8 partes de uma peça curta.
4. **Direção:** as skills da tabela abaixo.
5. **Movimento:** `motion-doctrine` (ler primeiro no HyperFrames), `cut-the-curve`,
   `seam-craft` e `choreograph`, todas já na lista.

## Direção visual

| Skill | Quando ler |
|---|---|
| `motion-design-skills/skills/motion-art-direction` | Definir tom, linguagem de movimento e regras do vídeo. |
| `motion-design-skills/skills/shot-composition` | Grid, ponto focal, por onde os elementos entram e saem. |
| `motion-design-skills/skills/color-motion` | Paleta, gradientes, transições de cor. |
| `video-toolkit-digitalsamba/skills/video-design` | Escala tipográfica, cor por ato, regras de layout 16:9 e 9:16, crítica do render por contact sheet. |
| `anthropic-skills/skills/frontend-design` | Direção estética para composições em HTML, para fugir do visual genérico. |
| `anthropic-skills/skills/theme-factory` | 10 temas prontos de cor e fonte. |
| `anthropic-skills/skills/canvas-design` | Peças estáticas: capa, thumbnail, pôster. |
| `anthropic-skills/skills/algorithmic-art` | Arte generativa em p5.js para fundos e texturas. |

## Técnica de movimento

| Skill | Quando ler |
|---|---|
| `motion-design-skills/skills/animation-principles` | Movimento duro, flutuante ou barato: os 12 princípios aplicados. |
| `kinetic-typography-skills/skills/kinetic-typography` | Título animado, texto revelado por letra ou palavra, frases no ritmo. |
| `motion-design-skills/skills/logo-animation` | Vinheta ou abertura com o logo do cliente. |
| `motion-design-skills/skills/motion-background` | Fundo animado: gradiente, mesh, aurora, shader, partículas. |
| `motion-design-skills/skills/beat-sync-editing` | Cortar no beat da música, ritmo, J-cut, L-cut, match cut. |
| `motion-graphics-charlie/skills/motion-effects` | 16 efeitos premium em loop de 8 s, com a marca do cliente. |

As skills de Emil Kowalski (`animate`, `emil-design-eng`, `apple-design`) também ajudam no
timing e no easing, mas foram feitas para interface. Em vídeo, a `motion-doctrine` manda.

Licenças: MIT (iart.ai, Charlie Hills, Digital Samba) e Apache 2.0 (Anthropic). Detalhes em
`biblioteca/README.md`.
