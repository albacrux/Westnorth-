# Pacote Gemini — lote 4 (gerações e correções), 2026-12-05 (D123)

**Atualização (D125): use o `prompt-gemini-unico.md`, que reúne as três frentes e as traduções de todas as campanhas; o que segue é o detalhe dos três pedidos.**

Tudo o que o Gemini precisa para a próxima rodada está no Drive, pasta
`M6_Divida_Upstream_HD/17_Pacote_Gemini_Lote4/`. São **três conversas independentes** no Gemini
(abra uma nova para cada); cada uma tem o prompt autônomo, e as três podem andar em paralelo.
Ordem sugerida por impacto no jogo: **1 → 2 → 3**.

| # | O quê | Prompt (cole a partir de `## PROMPT`) | Anexar / apontar | O Gemini devolve | Onde cai no Drive |
|---|---|---|---|---|---|
| 1 | **Sprites lote 4**: 79 imagens que o jogo ainda mostra com a arte original (27 femininas, 46 corpos de Soulless/Walking Corpse, 6 avulsos) | `prompt-gemini-sprites-lote4.md` | `westnorth-m6-referencias-lote4.zip` (referências, 79 imagens + `indice.md`) | 27 zips `westnorth-m6-hd-lote4-<grupo>-bloco<N>-….zip` + `preview_*.png` | `18_Lote4_Sprites/` (o Gemini cria) |
| 2 | **Terreno T1-2 a T1-5**: 17 texturas (grama seca/semisseca/folhas, terra escura, estrada limpa, lajes, areia, gelo, lama, 3 de caverna, 4 colinas) | `prompt-gemini-terreno-lotes-t1-2-a-5.md` | `westnorth-terreno-referencia-upstream.zip` (já está em `14_Terrenos_Texturas`) | 4 zips `westnorth-m6-hd-terreno-lote-T1-<N>.zip` | `14_Terrenos_Texturas/` |
| 3 | **Tradução pt-BR, lote 2**: 169 descrições de unidades + 122 textos curtos (editor, multijogador, tutorial, restos de campanhas) | `prompt-gemini-traducao-lote2.md` | `traducao/wesnoth-units-lote-01..05.txt`, `traducao/extras-lote-01..02.txt`, `glossario-unidades-pt_BR.tsv` (um arquivo de entrada por vez) | um `…-resposta.txt` por arquivo | `traducao/` |

## Depois que o Gemini entregar (o que o agente faz)

1. **Sprites**: descompactar na árvore, rodar `utils/westnorth/validate_sprites.py` e ligar cada
   caminho por nome de arquivo no integrador (`EXTRA_BY_NAME`/alias, igual à Nova Bateria, D119).
   `sprites/lote-4.md` é a lista de verdade; marcar cada linha como ligada.
2. **Terreno**: `validate_terrain.py --textures` por lote → `gen_terrain.py` (D117).
3. **Tradução**: `utils/westnorth/gemini_translations.py import wesnoth-units
   docs/westnorth/traducoes/wesnoth-units-manifest.json <respostas…>` e, para os textos curtos,
   **um import por domínio** com os mesmos arquivos de resposta
   (`wesnoth-editor`, `wesnoth-multiplayer`, `wesnoth-tutorial`, `wesnoth-httt`, `wesnoth-tools`,
   `wesnoth-trow`, `wesnoth-did`, `wesnoth-dw`, `wesnoth-low`, `wesnoth-l`, cada um com o seu
   `…-manifest.json` desta pasta); depois `apply_translations.py`. Quem recusar volta ao
   Gemini no arquivo `.erros.txt`. Os ids dos manifestos não colidem entre domínios (prefixos
   `U`, `ED`, `MP`, `TU`, `HT`, `TL`, `TR`, `DD`, `DW`, `LW`, `LL`). O import de um domínio lista
   como "ausentes" os ids dos outros: ignorar essas linhas.

## O que **não** entrou neste pacote

- **Campanhas**: entraram no prompt único (D125): todas ficam no jogo, os lotes estão em `traducoes/lotes/`.
- **Props de floresta e vegetação** (fase 2 do terreno) e água/relevo (fase 3): só depois dos
  lotes T1-2..5 estarem no jogo.
- **P4 de sprites** (unidades exclusivas de campanhas): já integrada (D111/D112).
