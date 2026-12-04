# Prompt do Gemini — traduções pt-BR que faltam (D109, D110)

Este arquivo tem duas partes: a **análise** (o que falta e como o resultado volta para o
jogo) e o **PROMPT** que vai para o Gemini. No Drive vai só o prompt, junto com os lotes de
entrada, em `15_Traducoes/`.

## Análise

### O que falta (medido em `po/*/pt_BR.po` em 2026-12-04)

Contados os textos sem tradução ou marcados como "fuzzy" (o jogo ignora os fuzzy e mostra
o inglês). Plurais e textos com contexto ficam de fora desta rodada (não há nenhum na ajuda).

| Prioridade | Domínio | Textos | Caracteres | O que é |
|---|---|---|---|---|
| **1 — esta rodada** | `wesnoth-help` | **72** (47 fuzzy + 25 novos) | 43.848 | Ajuda do editor de mapas (34), geografia e lore das raças (30), unidades (8), gerador de tópicos (4) |
| 2 | `wesnoth-editor`, `wesnoth-multiplayer`, `wesnoth-tutorial`, `wesnoth-httt`, `wesnoth-tools` | 18 + 30 + 6 + 10 + 1 | ~8.000 | Menus curtos do editor, textos do multijogador, tutorial, uma campanha |
| 3 | `wesnoth-units` | 169 | 56.547 | Descrições de unidades (aparecem na ajuda de cada unidade) |
| 4 | campanhas (`wesnoth-ei`, `-thot`, `-sof`, `-utbs`, `-nr`, ...) | ~700 em campanhas parcialmente traduzidas, mais campanhas inteiras sem tradução (`tsg`, `tdg`, `h2tt`, `pap`, `dod`: ~5.000 textos, ~570 mil caracteres) | — | Diálogos de campanha |
| fora | `wesnoth-manpages` | 32 | 3.422 | Páginas de manual de linha de comando: não aparecem no celular |

A prioridade 1 é o que o dono chamou de "os 72". Prioridades 2 e 3 cabem no mesmo fluxo e
podem seguir logo depois. A prioridade 4 depende de o dono dizer quais campanhas ficam no
jogo do A06 (pendência no `decisoes.md`, D110).

### Como o resultado volta para o jogo

1. O agente exporta os textos com `utils/westnorth/gemini_translations.py export <domínio> <pasta>`.
   Cada texto ganha um id (`H001`...) e os lotes têm no máximo ~12 mil caracteres (a ajuda
   dá 4 lotes). A saída vai para o Drive junto com este prompt.
2. O dono cola o prompt no Gemini, anexa um lote e salva a resposta em arquivo de texto
   (`wesnoth-help-lote-01-resposta.txt`, etc.) na mesma pasta do Drive.
3. O agente roda `utils/westnorth/gemini_translations.py import <domínio> <manifest> <respostas>`.
   O script **recusa** a tradução que perdeu ou mudou uma marcação (`<ref dst='...'>`,
   `<header>`, `<i>`, `<img>`, `{macros}`, `$variáveis`), que mudou o número de quebras de
   linha ou de marcadores `•`, ou que voltou igual ao inglês. Os recusados saem num arquivo
   `.erros.txt` no mesmo formato, para o Gemini refazer só esses.
4. As aprovadas vão para `utils/westnorth/translations/<domínio>-gemini.py`, e
   `apply_translations.py` grava no `.po`. Só texto: não exige APK novo (vai no pacote `patch`).

Por que ids e não o inglês como chave: os textos longos têm até 3.700 caracteres, e uma
chave copiada à mão pelo modelo sairia errada em algum ponto. Com o id, a chave vem do
`.po` e o modelo só devolve o texto.

---

## PROMPT

Você vai traduzir textos de ajuda do jogo **Westnorth** (um fork do *Battle for Wesnoth*,
estratégia por turnos em hexágonos) do inglês para o **português do Brasil**. O jogo roda
num celular Android, em tela de toque, mas o texto de ajuda é o mesmo do jogo de
computador. Você traduz o texto e adapta só as instruções de controle (seção 4).

### 1. O que você recebe e o que devolve

Você recebe um arquivo de texto com blocos neste formato:

```
### H001
Texto em inglês, com quebras de linha reais.
Pode ter várias linhas.

### H002
Outro texto.
```

Devolva **o mesmo arquivo, com o mesmo id em cada bloco e o texto traduzido**:

```
### H001
Texto em português, com quebras de linha reais.
Pode ter várias linhas.

### H002
Outro texto.
```

- Mantenha todos os ids, na mesma ordem, um bloco por id. Não pule nenhum, mesmo que o
  texto pareça simples.
- Responda **só com os blocos**: sem introdução, sem comentário, sem notas de tradução, sem
  cercas de código (```), sem Markdown. Se tiver dúvida sobre um texto, traduza do melhor
  jeito e liste as dúvidas **no fim**, depois do último bloco, numa linha começando com
  `DÚVIDAS:`.
- Se a resposta ficar grande demais, pare num limite de bloco, escreva `CONTINUA` e espere
  eu pedir "continue a partir de H0xx".
- Um bloco = um id. Não junte nem divida textos.

### 2. O que NÃO pode mudar (um programa confere e recusa a tradução que mudar)

A marcação do jogo tem que sair **idêntica** à de entrada: mesma quantidade, mesmo
conteúdo dentro dos sinais `< >`.

- **Etiquetas**: `<header>...</header>`, `<i>...</i>`, `<b>...</b>`,
  `<span face='monospace'>...</span>`, `<img src='...'/>`, `<ref dst='...'>...</ref>`.
  Traduza só o texto **entre** as etiquetas. Nunca traduza nem altere o que está dentro
  de `< >`, em especial o `dst='...'` e o `src='...'`.
  - Certo: `<ref dst='great_ocean'>Great Ocean</ref>` → `<ref dst='great_ocean'>Grande Oceano</ref>`
  - Errado: `<ref dst='grande_oceano'>...`, `<ref dst='great_ocean'>` sem o `</ref>`, aspas trocadas.
- **Variáveis e macros**: `{nome}`, `$nome`, `%s`, `%d`, `[nome]` ficam como estão.
- **Quebras de linha**: o mesmo número de linhas, nos mesmos lugares. Linha em branco
  continua linha em branco. Não una parágrafos nem quebre linhas longas.
- **Marcadores**: cada linha que começa com `•` continua começando com `•` (mesmo número
  de marcadores, mesmo recuo).
- **Nomes de teclas e atalhos** (`Shift`, `Ctrl`, `Alt`, `F5`, `Esc`) ficam em inglês
  (como no teclado).
- Não acrescente texto que não existe no original, nem emoji, nem formatação nova.
- Não deixe nada em inglês, a não ser os nomes da seção 5.

### 3. Estilo

- Português do Brasil, natural, claro, direto. Tratamento por **você**, verbo no
  imperativo ou na terceira pessoa ("Toque no mapa", "Escolha uma ferramenta"), sem "tu".
- Mesmo tom de enciclopédia do jogo original: frases curtas, sem gíria. Os textos de
  geografia e das raças são de **fantasia**: tom de narrativa, sem ficar rebuscado.
- Pontuação em português: aspas curvas “ ” quando o original usar aspas curvas; os
  apóstrofos curvos ’ do original ficam como estão. Travessão — como no original.
- Gênero e número concordam com o termo do glossário (ex.: "a Ilha Verde", "o Grande
  Rio"). Em listas de marcadores, mantenha o mesmo padrão em todos os itens.
- Não traduza literalmente expressões que ficariam estranhas. Exemplo: "Magic Wand mode" →
  "modo Varinha Mágica".

### 4. Controles: adapte para toque, mantendo o atalho do computador

O jogo é jogado com o dedo. Onde o original manda usar o **mouse** ou o **teclado**,
escreva a ação por toque e mantenha entre parênteses o que vale no computador. Use sempre
estas correspondências:

| Original (computador) | Escreva |
|---|---|
| click, left click | toque |
| right click | toque e segure (no computador, botão direito) |
| double click | toque duplo |
| drag | arraste |
| mouse wheel, scroll | role (no computador, roda do mouse) |
| mouse cursor, mousing over | ponteiro; "passar o ponteiro sobre" |
| hotkey, keyboard shortcut | atalho de teclado |
| Shift+mouse click, Control+mouse click | Shift + clique (no computador) |

Regras:
- Textos do editor de mapas: o editor é uma ferramenta de computador. **Não** reescreva o
  texto inteiro para toque: traduza fielmente e use a tabela só onde ela se aplica sem
  distorcer. Linhas de "Keyboard Modifiers" (Shift/Control + clique) ficam fiéis, com
  "(no computador)" no início do bloco de modificadores, não em cada linha.
- Textos de geografia, raças e unidades não falam de controles: traduza sem adaptar nada.
- Se um trecho de controle **não** tem equivalente de toque óbvio, traduza literalmente e
  acrescente "(no computador)". Não invente funções que o jogo não tem.

Exemplos já usados no jogo:
- "mousing over its hex" → "toque no hexágono (ou passe o ponteiro)"
- "right clicking and selecting from the context menu" → "toque e segure o hexágono e escolha a opção no menu (no computador, clique com o botão direito ou use o atalho)"

### 5. Glossário (use estes termos; o jogo já os usa em outras telas)

**Termos do jogo**

| Inglês | Português |
|---|---|
| hex, hexes | hexágono, hexágonos |
| Flat | Planície |
| Hills | Colinas |
| Mountains | Montanhas |
| Swamp | Pântano |
| Shallow Water / Deep Water | Águas rasas / Águas profundas |
| Forest | Floresta |
| Cave | Caverna |
| Village, Villages | aldeia, aldeias (a que se captura no mapa). Para povoado de lore sem regra de jogo, "vila" também serve |
| Castle / Keep | Castelo / Torre de Menagem |
| Movement | Movimento |
| Defense | Defesa |
| Terrain | Terreno |
| Abilities / Traits | Habilidades / Características |
| Scenario | Cenário |
| Campaign | Campanha |
| turn | turno |
| unit, units | unidade, unidades |
| Side | Lado |
| Undo / Redo | Desfazer / Refazer |
| Cut / Copy / Paste | Cortar / Copiar / Colar |
| Select | Selecionar |

**Ferramentas do editor de mapas (o título do tópico já está traduzido: o texto do
`<ref>` tem que bater com ele)**

| Inglês | Português |
|---|---|
| Paint Tool | Pincel |
| Fill Tool | Balde |
| Select Tool | Ferramenta de Seleção |
| Clipboard and Paste Tool | Área de transferência e Ferramenta de Colagem |
| Starting Locations Tool | Ferramenta de Posição Inicial |
| Label Tool | Ferramenta de Rótulos |
| Item Tool (Scenery Tool) | Ferramenta de Itens (Ferramenta de Decoração) |
| Village Ownership Tool | Ferramenta de Comando da Aldeia |
| Unit Tool | Ferramenta de Unidades |
| Named Areas | Áreas Nomeadas |
| Playlist Manager | Gerenciador de Playlist |
| Editor Palette | Paleta do Editor |
| Terrain Mode / Scenario Mode | Modo Terreno / Modo Cenário |
| Brush Sizes | Tamanhos de Pincel |

**Lugares (já traduzidos no jogo)**

| Inglês | Português |
|---|---|
| Great Ocean | Grande Oceano |
| Great River | Grande Rio |
| Great Continent | Grande Continente |
| Heart Mountains | Montanhas Coração |
| Green Isle | Ilha Verde |
| Kingdom of Wesnoth | Reino de Wesnoth |

**Nomes próprios que ficam em inglês**: Irdya, Wesnoth, Elensefar, Morogor, Weldyn,
Annuvin, Arkan-Thoria e qualquer nome próprio de pessoa, cidade ou reino que não esteja
na tabela acima. Para o **tipo** de lugar que acompanha o nome, traduza: "Isle of Gaall" →
"Ilha de Gaall", "Mount Morogor" → "Monte Morogor", "Bay of Pearls" → "Baía das Pérolas".
Nomes de raças (já usados no jogo): Humans = humanos, Elves = elfos, Dwarves = anões,
Orcs = orcs, Drakes = draconatos, Merfolk = tritões, Saurians = lagartos, Undead =
mortos-vivos, Trolls = trolls, Goblins = goblins. Facções: Loyalists = Lealistas, Rebels =
Rebeldes, Northerners = Nortistas, Knalgan Alliance = Aliança de Knalga.

Se um termo importante não estiver aqui e você tiver mais de uma opção, **escolha uma e
use sempre a mesma no lote inteiro**. Liste as escolhas novas em `DÚVIDAS:`.

### 6. Lembretes finais

- Traduza **todo** o texto de cada bloco, até o fim, inclusive o último parágrafo e os
  itens de lista. Os blocos mais longos (mais de 3.000 caracteres) são os que mais perdem o
  final: confira.
- Não resuma. Não corte. Não explique.
- Cada bloco tem o mesmo número de linhas, de `•` e de etiquetas `< >` que o original.
- Se o programa recusar blocos, você receberá um arquivo de erros no mesmo formato, com a
  linha `<!-- problema: ... -->` antes de cada bloco que falhou. Refaça **só esses blocos**,
  devolvendo no formato da seção 1.
