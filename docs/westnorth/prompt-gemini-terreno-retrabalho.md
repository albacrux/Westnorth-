# Prompt para o Gemini — RETRABALHO das texturas de terreno (Westnorth, D114)

> Como usar: cole tudo a partir de "## PROMPT" numa conversa nova do Gemini (com acesso ao
> Drive) e anexe/aponte o pacote de referência `westnorth-terreno-referencia-upstream.zip`
> (pasta `14_Terrenos_Texturas`). Este prompt **substitui** a seção 4 (itens 3 e 5) e a seção 5
> (contraste) de `prompt-gemini-terreno.md`; o resto daquele documento (sem emenda, sem sombra,
> lista de texturas, ordem dos lotes, fase 2 e 3) continua valendo.
> Escrito em 2026-12-04, depois do lote T1-1 (D113) e da decisão do dono: **o terreno é uma
> reconstrução que mantém o mesmo padrão visual do Wesnoth**, não uma releitura pálida.

---

## Análise (para o dono e para o agente)

### O que deu errado no lote T1-1

O lote T1-1 foi aprovado pelo validador e **não tem emenda** (D113), mas o olhar ficou outro.
Medido nas imagens de base do upstream e nas texturas entregues:

| Terreno | Cor média do upstream | Cor média do T1-1 | Saturação up → T1-1 |
|---|---|---|---|
| `grass_green` | `#446a16` (L* 41) | `#75a07a` (L* 62) | 79% → 27% |
| `dirt` | `#7d663f` (L* 44) | `#674d36` (L* 35, bem mais escura) | 50% → 47% |
| `road_stone` | `#796c56` | `#736757` (cor próxima, mas relevo bem menor) | 30% → 24% |
| `snow` | `#f4f8fe` (L* 98) | `#dee8f4` (L* 92, acinzentada) | 4% → 9% |

A causa é o prompt, não a IA: ele pedia "mais calmo que as unidades", desvio-padrão de L* ≤ 8
e faixa de 18 pontos, e para a grama "relva viva do norte" sem cor-alvo. O resultado foi
pastel e chapado. O upstream tem **mais saturação, mais escuro e mais detalhe fino**: a grama
é um verde-musgo `#446a16` com lâminas de 2–3 px em 3 tons, e é isso que o jogador reconhece
como "Wesnoth". As unidades recuam sobre ela porque têm contorno, não porque o chão é pálido.

### O que muda neste pedido

1. **O alvo deixa de ser um adjetivo e passa a ser o upstream medido**: cor média, brilho,
   saturação e finura de detalhe de cada terreno (tabela da seção 3) e um pacote de imagens do
   próprio upstream, no formato em que o jogo mostra (rede de hexágonos, 2×).
2. **O validador compara com o upstream** (`validate_terrain.py`, nova checagem de perfil):
   a textura reprova se a cor média ficar a mais de 10 unidades CIELAB, se a saturação diferir
   mais de 15 pontos, se o desvio de brilho sair de 0,6–1,6× ou o detalhe de 0,5–2× do upstream.
   Foi testado: texturas montadas só com recortes do próprio upstream passam em todos os 21
   terrenos (ΔE ≤ 1,5), e as do T1-1 reprovam (ΔE da grama = 33).
3. **HD de verdade**: a textura de 1024 pode (e deve) ter *mais* detalhe que o upstream, desde
   que reduzida 2× (o que o jogo mostra) ela se pareça com a referência.
4. As 144 imagens do T1-1 **saíram do jogo** (voltou a arte do upstream) até a textura nova
   passar. O gerador (`gen_terrain.py`) e o validador continuam valendo.

---

## PROMPT

Você é o artista de ambiente do projeto **Westnorth**, um fork de *Battle for Wesnoth* (1.21)
para celular (tela 1600×720). Você entregou o lote T1-1 de texturas de terreno (grama, terra,
estrada, neve). A técnica funcionou (sem emenda, um script recorta a textura em hexágonos), mas
**o visual saiu pálido e chapado e não parece com o Wesnoth**. O dono decidiu: **o terreno deve
manter o mesmo padrão visual do jogo original**, só que em alta resolução e com mais
cuidado. Refaça as texturas **imitando a paleta, o contraste e a densidade de detalhe do
terreno original**, que está medido e ilustrado abaixo.

### 1. O que entregar agora

Refazer **só o lote T1-1** (`grass_green`, `dirt`, `road_stone`, `snow`) e **parar** para eu
validar; os lotes seguintes (T1-2 a T1-5, ordem do prompt anterior) só depois. Mesmo formato do
prompt anterior: `terreno_<id>.png` 1024×1024 PNG sRGB **opaco**, **sem emenda**, com
`_teste2x2.png`, `preview_T1_1.png` e `manifesto_T1_1.json`; zip
`westnorth-m6-hd-terreno-lote-T1-1-r2.zip` na pasta `14_Terrenos_Texturas`.

### 2. O pacote de referência

`westnorth-terreno-referencia-upstream.zip` traz, para cada terreno, duas imagens **da arte
original** (72×72 por hexágono, ampliada 2×, que é o recorte de 144×144 px que um hexágono
mostra da sua textura de 1024):

- `ref_<id>.jpg`: 6×4 hexágonos lado a lado, como aparecem no mapa (variantes sorteadas);
- `ref_<id>_variantes.jpg`: todas as variantes de base, uma ao lado da outra.

**Como usar**: a sua textura, recortada em 144×144 px e reduzida à metade, tem de parecer um
daqueles hexágonos: **mesma cor, mesmo brilho, mesmo tamanho de lâmina/seixo/grão**. Pode ter
mais finura e variação de tom do que a referência (é HD), mas **não** pode ser mais clara, mais
pálida, mais cinza, mais lisa ou mais "limpa". Antes de entregar, **coloque a sua textura ao
lado de `ref_<id>.jpg` e compare**: se a sua parece "uma versão desbotada" da referência, refaça.

### 3. Alvos medidos no upstream (o validador usa estes números)

Valores de cada terreno do upstream (pixels opacos de todas as variantes de base). "Detalhe" é a
variação média de L* entre pixels vizinhos na imagem de 72 px (você não precisa medir; o
validador mede a sua textura reduzida 2×).

| id | RGB médio | cor | L* médio | desvio L* | saturação | detalhe |
|---|---|---|---|---|---|---|
| `grass_green` | 68, 106, 22 | `#446a16` | 41 | 5.8 | 79% | 11.2 |
| `grass_semidry` | 104, 118, 39 | `#687627` | 47 | 5.2 | 67% | 9.6 |
| `grass_dry` | 137, 117, 51 | `#897533` | 50 | 6.3 | 63% | 12.0 |
| `grass_leaf_litter` | 108, 93, 35 | `#6c5d23` | 40 | 4.3 | 68% | 8.1 |
| `dirt` | 125, 102, 63 | `#7d663f` | 44 | 4.3 | 50% | 7.8 |
| `dirt_dark` | 103, 87, 62 | `#67573e` | 38 | 4.1 | 40% | 7.4 |
| `road_stone` | 121, 108, 86 | `#796c56` | 46 | 8.6 | 30% | 15.3 |
| `road_clean` | 129, 127, 118 | `#817f76` | 53 | 10.1 | 11% | 17.6 |
| `stone_path` | 113, 108, 71 | `#716c47` | 45 | 7.6 | 39% | 13.1 |
| `sand_desert` | 197, 174, 116 | `#c5ae74` | 72 | 5.4 | 41% | 7.1 |
| `sand_beach` | 187, 173, 119 | `#bbad77` | 71 | 3.2 | 36% | 7.0 |
| `snow` | 244, 248, 254 | `#f4f8fe` | 98 | 2.5 | 4% | 3.2 |
| `ice` | 146, 179, 207 | `#92b3cf` | 71 | 1.7 | 29% | 2.4 |
| `mud` | 81, 71, 47 | `#51472f` | 31 | 4.0 | 42% | 6.4 |
| `cave_floor` | 93, 77, 59 | `#5d4d3b` | 34 | 8.4 | 37% | 12.1 |
| `cave_earthy` | 107, 79, 43 | `#6b4f2b` | 36 | 8.8 | 60% | 12.6 |
| `cave_flagstones` | 77, 65, 59 | `#4d413b` | 28 | 6.9 | 25% | 10.2 |
| `hills_regular` | 98, 112, 63 | `#62703f` | 45 | 9.6 | 44% | 11.8 |
| `hills_dry` | 122, 108, 66 | `#7a6c42` | 46 | 8.1 | 45% | 10.1 |
| `hills_snow` | 183, 196, 215 | `#b7c4d7` | 79 | 9.7 | 15% | 12.8 |
| `hills_desert` | 187, 164, 108 | `#bba46c` | 68 | 7.6 | 43% | 7.3 |

Tolerâncias (reprova a textura): **cor média a até 10 unidades CIELAB** da tabela (na prática,
cada canal RGB a ±15 da cor média); **saturação a ±15 pontos**; **desvio de L\* entre 0,6× e
1,6×** do valor da tabela; **detalhe entre 0,5× e 2×**. Teto do desvio de L\*: 14.
**O limite antigo de L\* ≤ 8 / faixa de 18 pontos deixa de existir** (a grama do upstream tem
faixa de 27 pontos de L\*).

Direção de arte do T1-1 (descreve o que a referência mostra):

| id | O que a referência tem | Cuidado |
|---|---|---|
| `grass_green` | Verde-musgo saturado `#446a16`; milhares de lâminas curtas e finas em 3–4 tons (do verde-escuro `#1d520c` ao verde-oliva claro `#6f8b23`, mediana `#456815`), com algumas manchas de tom maiores e suaves | Não use verde-claro/menta/pastel; sem flores nem pontos claros; nada de "tapete liso" |
| `dirt` | Terra marrom `#7d663f` (tons de `#5f4f31` a `#947a4d`) com grão fino, torrões miúdos e poucos seixos bem pequenos em tom mais claro e mais escuro | Não escureça demais; sem poças |
| `road_stone` | Cascalho e terra compactada `#796c56` (tons de `#4e4432` a `#a29b89`), com bastante contraste fino (pedrinhas claras e sombras escuras minúsculas), cinza-amarronzado quente | É o terreno de **maior contraste** (desvio 8,6): não suavize |
| `snow` | Quase branco azulado `#f4f8fe` (tons de `#d2e7fa` a `#ffffff`), contraste **mínimo** (desvio 2,5), ondulações muito suaves e sombras azul-claras bem sutis | Não cinza-escuro nem azul forte; pode passar de `#F2F2F2` |

### 4. O que continua valendo do prompt anterior

Quadrado cheio de textura, **sem emenda** nas quatro bordas, **sem** hexágono, contorno,
moldura, vinheta, sombra projetada, iluminação direcional global, elemento único grande,
caminhos ou manchas que atravessam a imagem, texto, preto puro. A textura é **estacionária**
(quatro quadrantes com cor média dentro de 6%). Detalhe mínimo de **3 px** na versão 1024 (a
lâmina de grama do upstream mede 2 px a 72 px, ou 4 px a 1024) e nenhum elemento isolado maior
que 1/16 da largura.

### 5. Teste de aceitação (o agente roda no repositório)

```sh
python3 utils/westnorth/validate_terrain.py --textures <pasta do lote>
```

Costura < 6/255 e < 2× o vizinho; estacionariedade; sem `#000000`; sem pixel acima de `#F2F2F2`
(fora a neve); dimensão 1024 ou 2048, PNG sem alfa; **mais as checagens de perfil da seção 3**.
Cada mensagem de erro diz o número medido e o limite: use-as para corrigir.

### 6. Se tiver dúvida

Compare com a referência; se ainda houver dúvida entre "mais fiel ao upstream" e "mais bonito",
escolha **mais fiel ao upstream**: é essa a decisão do dono (D114).
