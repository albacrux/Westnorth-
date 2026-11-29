# Auditoria dos sprites da Rodada 1 (2026-11-29)

Pedido do dono após a revisão da `main` até o #66. Validador automático novo:
`utils/westnorth/validate_sprites.py` (roda no job `checks` do CI).

## Estado de partida
- Desde o #67 os 144 PNGs em `data/westnorth/images/units/westnorth/` (12 classes × 6
  quadros × 1× e @2x) são os **originais do Drive**: o contorno não está mais gravado nas
  imagens; o motor o desenha (`~OUTLINE`, `westnorth_outline=yes`). A suavização é código,
  não um script a versionar; o que se versiona é o validador.

## O que o validador checa
| Regra | Resultado |
|---|---|
| Tamanho 72×72 / 144×144 | 144/144 ok |
| Alfa binário (sem pixel semitransparente) | 144/144 ok |
| Altura da figura 50–85% do quadro | ok |
| Pés na linha y=58/72 (±2) em todos os quadros | ok |
| Linha dos pés igual entre parado, defesa e ataque | ok (nenhum "pulo" vertical) |
| @2x com a mesma linha dos pés do 1× | ok |
| Pixels da paleta magenta (cor de time) no quadro parado | 12/12 ok |
| Pixels **quase magenta fora da paleta** (ficam rosa em qualquer time) | **17 imagens corrigidas** (Atirador de Elite: 52 px; Cavaleiro Rúnico: 6 px), levados à cor mais próxima da paleta com `--fix` |

Deslocamentos laterais dos pés no `attack-2` (Guardião −12 px, Sombra −10, Mago Negro e
Mago Branco −8) são **pose de investida**, não erro: aparecem como `info`.

## Cor de time em 2 times
Cenário novo `wesnoth -t westnorth_teams`: as 12 classes, time vermelho × azul.
`capturas/m6-auditoria-times.jpg`. Antes da correção, o cinto do Atirador de Elite ficava
rosa no time azul; agora segue a cor do time.

## Alinhamento e projéteis
- `capturas/m6-auditoria-alinhamento.jpg`: Guardião e Cavaleiro Rúnico, 6 quadros, 1× e
  @2x, com a linha dos pés e o eixo central.
- `capturas/m6-auditoria-projeteis.jpg`: flecha, raio sombrio e feixe de luz nas 6
  direções como o motor as monta (`-n`/`-ne` espelhados: S, SE, SO, NO). Todos apontam
  para o alvo.

## @2x e @4x
O motor ainda desenha só a versão 1× das unidades (suporte @2x é a etapa 2 de
`plano-sprites.md`). Acima do zoom 144 o que se vê é o 1× ampliado. O @4x só faz sentido
depois da etapa 2; até lá fica no Drive.

## Itens do pedido já resolvidos ou fora de escopo
- `ach-tactician`: já integrado no #59 (conquista "Segunda Carreira").
- `lance-runic`: ícone de lança, mas o ataque do Cavaleiro Rúnico é **espada** (base
  Dragoon, sprite com espada). Fica de fora até a classe ganhar um ataque de lança.
- `heal-halo`: entra junto com a habilidade de cura visível (próximo PR de sprites).
