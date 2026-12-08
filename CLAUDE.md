# skills-claude

Skills, referências e ferramentas para fazer vídeo: motion design, edição de vídeo gravado e
3D. Os vídeos dos clientes ficam no repositório irmão `Projetos-de-Video`, que tem o guia de
trabalho (`CLAUDE.md`) e a organização das pastas.

## Como está organizado

- `.claude/skills/`: as skills que entram na lista do Claude Code.
  - **Motores:** HyperFrames (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`,
    `media-use`, `reverse-any-video`, `style-sampling`, `remotion-to-hyperframes`) e Remotion
    (`remotion-*`).
  - **Doutrina de movimento:** `motion-doctrine`, `cut-the-curve`, `seam-craft`,
    `captions-overlay`, `oversized-cursor`, `changelog-video`.
  - **Animação de interface:** as skills de Emil Kowalski.
  - **Referência de 3D:** `threejs`, com o código, a documentação e os exemplos do three.js.
  - **Som:** `sound-effects`, com a biblioteca de sons CC0.
  - **Índices da `biblioteca/`:** `edicao-reels`, `animacoes-explicativas`, `video-3d`,
    `direcao-motion` e `gsap`.
- `biblioteca/`: skills de terceiros que não ficam na lista, para ela não lotar. Elas são
  lidas pelos índices. O `README.md` de lá diz a origem, o commit e a licença de cada uma.
- `ferramentas/`:
  - `ambiente.sh`: prepara a sessão; rodar no começo de cada conversa. Traz a função
    `preparar_blender`, que instala o Blender 5.3 como módulo Python para render 3D em Cycles.
  - `locucao.py`: voz em português com o Kokoro.
- `biblioteca/_adaptadores/transcrever_local.py`: legenda local com faster-whisper.
- `referencias/`: vídeos de referência de motion, a análise deles (`ANALISE.md`: leia antes
  de criar) e a origem de cada coleção de skills.

## Regras para mexer aqui

- A lista de skills tem limite de espaço. Skill nova de terceiro vai para `biblioteca/` e
  ganha uma linha no índice certo; só vai para `.claude/skills/` se for usada em quase todo
  vídeo.
- Antes de adicionar uma skill, leia a licença (o trabalho é para cliente, então nada de
  "non-commercial") e os scripts dela.
- Arquivos de terceiros não são editados: ajuste de ambiente vai em `_adaptadores/` ou
  `ferramentas/`.
