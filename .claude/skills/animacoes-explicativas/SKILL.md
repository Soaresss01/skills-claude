---
name: animacoes-explicativas
description: "Índice de vídeos animados sem filmagem: gráficos e números animados (linha que se desenha, barras, contador, antes/depois, marco de seguidores), explicativos ilustrados (estilo Kurzgesagt, bonecos palito com narração, line art minimalista, documentário estilo Vox) e promos de produto (alta energia no beat, plano contínuo, demo, lançamento). Use para explicar um tema, mostrar um dado ou divulgar um produto ou serviço só com animação. Explainer, data animation, animated chart, promo."
---

# Animações explicativas: índice

## Onde ficam

As skills deste índice ficam em `biblioteca/` na raiz do repositório skills-claude, fora de
`.claude/skills/` de propósito: assim a lista de skills não lota. A partir do "Base
directory" desta skill, a raiz é `../../..` (nesta máquina costuma ser
`/home/user/skills-claude`). Para usar uma, leia o `SKILL.md` dela inteiro e siga como se ela
tivesse sido chamada. Caminhos relativos dentro dela partem da pasta dela.

## Dados e números

| Skill | O que faz | Ideia para os clientes |
|---|---|---|
| `claude-animation-skills/skills/graph` | Linha que se desenha enquanto um número grande conta junto. | Evolução de carga, peso, percentual de gordura. |
| `motion-graphics-charlie/skills/animated-chart` | Barras que viram linha, contador, antes e depois, com os valores exatos. | Resultado de aluno, comparação de dietas. |
| `motion-graphics-charlie/skills/milestone-reveal` | Milhares de pontos que se juntam e formam um número real (12 s em loop). | 10 mil alunos, 1 milhão de visualizações. |

## Explicativos ilustrados

| Skill | Estilo | Ideia para os clientes |
|---|---|---|
| `claude-animation-skills/skills/kurzgesagt` | Vetor flat no espaço, cores fortes, luz lateral. | Ciência do metabolismo, do sono, da hipertrofia. |
| `claude-animation-skills/skills/stick-figure` | Bonecos palito num mundo cartunesco, 30 a 45 s, com narração (Kokoro, local). | "Por que você não emagrece mesmo treinando." |
| `claude-animation-skills/skills/minimalistic-graphics` | Line art preto e branco (degraus, órbitas). | Progresso, metas, hábito. |
| `claude-animation-skills/skills/dan-koe` | Line art minimalista: um ponto que cresce e se ramifica. | Conteúdo de mentalidade e disciplina. |
| `motion-graphics-charlie/skills/vox-explainer` | Documentário estilo Vox: papel rasgado, halftone, tipografia condensada. | Mitos de nutrição explicados. |

Também serve a skill `style-sampling` (já na lista): estilos testados do HyperFrames
(colagem, finanças, ciência animada, marca em 3D).

## Promo de produto ou serviço

| Skill | Formato |
|---|---|
| `motion-graphics-bart/skills/explainer-high-energy` | 12 a 20 s, cortes rápidos no beat, tipografia cinética. Para anúncio. |
| `motion-graphics-bart/skills/explainer-engaging` | 10 a 30 s em plano contínuo: um elemento herói atravessa tudo. |
| `motion-graphics-bart/skills/explainer-default` | Demo limpa de 45 a 90 s. |
| `motion-graphics-charlie/skills/launch-video` | Lançamento de 30 a 45 s, com uma frase dividida em cenas. |
| `motion-graphics-charlie/skills/loop-cover` | Capa que vira GIF em loop (só um elemento se mexe). |

## Antes de começar

- O cliente precisa de marca? Rode antes `motion-graphics-charlie/skills/brand-intake` (veja o
  índice `direcao-motion`).
- Movimento entre cenas: siga a `motion-doctrine`. Som: skill `sound-effects`.
- Narração: Kokoro roda local e grátis, e o modelo baixa do GitHub, que está liberado.
  ElevenLabs e HeyGen precisam de chave e de liberação de rede.

Licenças: MIT (Artem Novitckii, Bart, Charlie Hills). Detalhes em `biblioteca/README.md`.
