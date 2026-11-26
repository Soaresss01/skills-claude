# Skills do Remotion

As 14 skills oficiais do Remotion ficam em `.claude/skills/<nome>/`, no mesmo nível das
outras, iguais às do repositório deles (nenhum arquivo foi mudado):

- `remotion-best-practices`: a porta de entrada. Lê o pedido e manda para o guia certo.
  Ela traz uma cópia de todas as outras dentro dela, então sozinha já basta.
- As outras 13, para chamar direto (`/remotion-render`, por exemplo): remotion-captions,
  remotion-create, remotion-docs, remotion-elements, remotion-interactivity,
  remotion-license, remotion-maps, remotion-markup, remotion-multimedia,
  remotion-render, remotion-saas, remotion-studio e remotion-upgrade.

Origem: https://github.com/remotion-dev/skills, commit `a3f4098`, versão 4.0.547 (o
campo `version` de cada `SKILL.md`). O repositório das skills não tem arquivo de
licença próprio: ele é gerado do repositório principal do Remotion, que usa a licença
do Remotion.

## Licença do Remotion (o programa, não as skills)

Grátis para pessoa física, mesmo em uso comercial, e para empresa ou equipe de até 3
pessoas. A conta é das pessoas da empresa inteira, não só de quem faz os vídeos.
Acima disso, é preciso a licença de empresa. Detalhes e preços:
https://www.remotion.dev/docs/license e https://www.remotion.dev/docs/license/faq

## Atualizar

Clone de novo https://github.com/remotion-dev/skills e troque as 14 pastas
`.claude/skills/remotion-*` pelas de `skills/` de lá. Depois, atualize o commit e a
versão acima.
