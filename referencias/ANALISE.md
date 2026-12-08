# O que as referências ensinam

Análise dos vídeos desta pasta, feita em 8 dez. 2026 para refazer o repertório da FORJA.
Antes de compor um vídeo novo, leia isto junto com a `motion-doctrine`.

## Cada referência em uma linha

| Arquivo | Duração / cortes | O que tem de melhor |
|---|---|---|
| `motion 1.mp4` | 27 s / 3 | Lançamento estilo Apple: balões de conversa em profundidade, celular 3D com fita, interface inclinada, cascata de notificações. |
| `motion 2.mp4` | 25 s / 4 | Vertical, preto, eclipse laranja como símbolo; texto pesado cromado + serifa itálica; ícones, painéis de interface, X riscando, clique de cursor no botão final. |
| `motion 3.mp4` | 17 s / 1 | Anúncio de fim de ano da Apple: objetos 3D flutuando com profundidade de campo, render de produto em estúdio claro. |
| `motion 4.mp4` (= `motin 9.mp4`) | 22 s / 3 | Campos azuis, cards de mensagem empilhados, notificações em celular, nuvem de ícones, logo montado no fim. |
| `motion 5.mp4` | 41 s / 21 | Ritmo alto: cartazes com fotos de pessoas, aparelhos num pódio, interface inclinada com desfoque, botão com borrão de movimento. |
| `motion 6.mp4` | 60 s / 0 | Câmera contínua: esferas iridescentes, gradiente de malha desfocado, digitação, chaves (toggles), grade de selos, logo no fim. |
| `motion 10.mp4` | 18 s / 0 | Câmera contínua em roxo: estrela 3D cromada como símbolo, texto gigante digitado numa pílula com brilho, painéis com gráficos flutuando em profundidade, anel 3D. |

## A linguagem em comum

1. **Quase sem corte.** A câmera atravessa o filme; os cortes que existem casam velocidade e
   direção. Dois dos sete não têm nenhum corte.
2. **Um símbolo da marca que volta o tempo todo** (eclipse, estrela, esfera). Ele abre, faz
   as passagens e fecha com o logo.
3. **Camadas em profundidade.** Primeiro plano e fundo desfocados, o meio nítido; cards e
   telas inclinados em 3D, não colados na tela.
4. **Interface como cenário.** Notificação, conversa, barra de busca com digitação, painel
   com gráfico, botão com clique. Mostra o produto trabalhando em vez de descrever.
5. **Tipografia mista.** Uma sem serifa pesada (às vezes cromada), uma serifa itálica de
   acento e uma palavra colorida por quadro. O texto é o assunto, não legenda.
6. **Luz como material.** Gradiente de malha, coroa de luz, brilho de borda. O preto nunca
   é um vazio chapado: tem luz vindo de algum lugar.
7. **3D com cara de produto.** Render de estúdio: luz de recorte, reflexo controlado,
   profundidade de campo e borrão de movimento.
8. **Fecho com logo montado** (peça por peça) e uma chamada com clique.

## O que a pesquisa acrescentou

- Tipografia cinética é a tendência mais citada de 2026, porque a maior parte do vídeo curto
  é vista sem som: o texto precisa carregar a mensagem sozinho.
  ([tangence](https://www.tangence.com/blog/?p=1093),
  [linearity](https://www.linearity.io/blog/motion-design-trends/))
- Render 3D hiper-realista de produto (brilho, textura, profundidade) e logo em "3D macio"
  com bisel e luz, sem exagero.
  ([renderforest](https://www.renderforest.com/blog/logo-animation-trends))
- Estrutura dos filmes de produto da Apple: revelação com o produto ainda escondido na luz,
  detalhes em close (o mesmo visual, câmera perto), depois o produto em uso. Uma ideia por
  plano.
  ([Manfrotto](https://www.manfrotto.com/global-en/stories/how-to-shoot-cinematic-tech-videos-like-apple/))

## Como a FORJA aplicou

- **Símbolo:** a anilha de 20 kg na frente de uma coroa de brasa: o eclipse da motion 2,
  mas feito com o objeto da academia. O furo do meio brilha.
- **3D:** Blender 5.3 com Cycles (módulo `bpy` do PyPI), kit em
  `Projetos-de-Video/repertorio/forja-academia/marca/3d/kit.py`. Cerca de 11 s por quadro em
  1080x1920 com 12 amostras e redutor de ruído; os planos rodam em segundo plano enquanto a
  composição é montada.
- **Tipografia:** League Gothic cromada + Instrument Serif itálica + brasa numa palavra.
- **Interface:** notificações de "desculpa" riscadas, timer, plano de treino em linha do
  tempo com agulha, conversa com o coach, botão com clique de cursor, callouts técnicos
  presos à anilha (pontos exportados do Blender quadro a quadro).

## Erros do repertório v1 que isto corrige

- Bigorna e martelo em three.js por software: material e luz de amador.
- Campos de cor chapados com uma palavra por vez: faltavam camadas e elementos.
- Nenhum símbolo da marca atravessando o filme e nenhuma interface.
