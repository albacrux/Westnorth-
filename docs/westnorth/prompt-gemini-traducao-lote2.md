# Prompt do Gemini — traduções pt-BR, lote 2 (descrições de unidades e textos curtos), D123

> Como usar: cole tudo a partir de "## PROMPT" numa conversa **nova** do Gemini e anexe, **um
> por vez**, os arquivos de entrada da pasta do Drive `17_Pacote_Gemini_Lote4/traducao/`:
> `wesnoth-units-lote-01.txt` … `-05.txt` (descrições de unidades, 169 textos) e
> `extras-lote-01.txt`, `extras-lote-02.txt` (122 textos curtos: editor, multijogador, tutorial,
> e restos de campanhas já quase traduzidas). Anexe também `glossario-unidades-pt_BR.tsv` na
> primeira vez. Salve cada resposta como `<arquivo-de-entrada>-resposta.txt` na mesma pasta.
> O agente importa com `utils/westnorth/gemini_translations.py import` (ver
> `docs/westnorth/prompt-gemini-traducao.md`, "Como o resultado volta para o jogo"). Os textos
> da ajuda (72, prioridade 1) já voltaram e estão no jogo (D118).

---

## PROMPT

Você vai traduzir textos do jogo **Westnorth** (um fork do *Battle for Wesnoth*, estratégia
por turnos em hexágonos, em fantasia) do inglês para o **português do Brasil**. O jogo roda num
celular Android, em tela de toque. Você já traduziu a ajuda do jogo; agora são dois tipos de texto:

- **Descrições de unidades** (`wesnoth-units-lote-NN.txt`, ids `U001`…): o parágrafo (ou dois)
  que aparece na ajuda de cada unidade, às vezes só um nome de unidade ou de arma (ex.:
  `Pirate Flagship`, `ballistae`). Tom de enciclopédia de fantasia: narrativo, claro, sem
  rebuscar.
- **Textos curtos** (`extras-lote-NN.txt`, ids com prefixo de duas letras): falas de personagens
  e objetivos de campanhas, menus do editor de mapas, textos do multijogador e do tutorial.
  Prefixos: `DD` (campanha *Descent into Darkness*), `DW` (*Dead Water*), `ED` (editor de
  mapas), `HT` (*Heir to the Throne*), `LL` (*Liberty*), `LW` (*Legend of Wesmere*), `MP`
  (multijogador), `TL` (ferramentas), `TR` (*The Rise of Wesnoth*), `TU` (tutorial).

### 1. O que você recebe e o que devolve

Você recebe um arquivo de texto com blocos neste formato:

```
### U001
Texto em inglês, com quebras de linha reais.
Pode ter várias linhas.

### U002
Outro texto.
```

Devolva **o mesmo arquivo, com o mesmo id em cada bloco e o texto traduzido**, na mesma ordem.
Responda **só com os blocos**: sem introdução, sem comentário, sem notas, sem cercas de código
(```), sem Markdown. Dúvidas vão **no fim**, depois do último bloco, numa linha começando com
`DÚVIDAS:`. Se a resposta ficar grande demais, pare num limite de bloco, escreva `CONTINUA` e
espere eu pedir "continue a partir de U0xx". Um bloco = um id: não junte nem divida textos, e
**não pule nenhum**, mesmo que pareça simples (nomes de unidade e de arma também se traduzem).

### 2. Estilo por tipo de texto

- **Descrições de unidades** (`U…`): português do Brasil natural e direto, tratamento por
  "você" quando houver, terceira pessoa na descrição. Frases curtas, sem gíria. Conserve os
  nomes próprios (pessoas, cidades, reinos) e traduza o **tipo** ("Isle of Gaall" → "Ilha de
  Gaall"). Os nomes de **outras unidades** citados no texto têm de bater com o glossário de
  unidades (arquivo `glossario-unidades-pt_BR.tsv`: o jogo já usa esses nomes em outras
  telas). Um bloco que é só um **nome** (ex.: `Pirate Flagship`) é o nome da unidade: traduza
  curto e com inicial maiúscula como no original; um nome em minúscula (`ballistae`,
  `grapple`) é nome de arma ou habilidade: traduza em minúscula. Use sempre o mesmo termo
  para o mesmo nome em todos os lotes.
- **Falas de campanha** (`DD`, `DW`, `HT`, `LL`, `LW`, `TR`): é **diálogo**; mantenha a voz de
  quem fala. Anões (`DD`) falam num dialeto escocês no original (`dinna`, `ye`, `ta`, `tha`):
  traduza para um português coloquial **levemente rústico** (ex.: "num sei", "ocê"), sem
  exagerar e **sem** cair em gíria regional marcada. Sirenas e tritões, elfos e orcs: tom
  neutro de fantasia. Gritos e onomatopeias (`SHRIEK!`) adaptam-se (`GUINCHO!`). Nomes de
  personagens ficam como estão (Kai Krellis, Caladon, Keshan…).
- **Menus do editor, multijogador, tutorial, ferramentas** (`ED`, `MP`, `TU`, `TL`): curtos e
  diretos, verbo no imperativo; ver a seção de controles e o glossário.
- Pontuação em português: aspas curvas “ ” quando o original as usar; apóstrofos curvos ’ do
  original ficam como estão; travessão — como no original.

### 3. O que NÃO pode mudar (um programa confere e recusa a tradução que mudar)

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

### 4. Variáveis e quebras especiais

- Nos textos curtos aparecem `$unit.name`, `$name`, `{...}` e `%s`: ficam **exatamente** como estão,
  mas você pode mudar a posição deles na frase se a gramática pedir.
- `\n` literais (barra + n) ficam como estão.

### 5. Controles (só nos textos do editor, do tutorial e do multijogador)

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

### 6. Glossário (use estes termos; o jogo já os usa em outras telas)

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

### 7. Lembretes finais

- Traduza **todo** o texto de cada bloco, até o fim, inclusive o último parágrafo e os
  itens de lista. Os blocos mais longos (mais de 3.000 caracteres) são os que mais perdem o
  final: confira.
- Não resuma. Não corte. Não explique.
- Cada bloco tem o mesmo número de linhas, de `•` e de etiquetas `< >` que o original.
- Se o programa recusar blocos, você receberá um arquivo de erros no mesmo formato, com a
  linha `<!-- problema: ... -->` antes de cada bloco que falhou. Refaça **só esses blocos**,
  devolvendo no formato da seção 1.
