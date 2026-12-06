# Prompt do Gemini — tradução dos textos de campanha (lote 5)

Cópia do `00_PROMPT.txt` que está no Drive (`M6_Divida_Upstream_HD/19_Traducao_Campanhas`, https://drive.google.com/folderview?id=1ebhGnopWONW_0ncP8iHZzDTQFo0IRs7K). Os lotes, glossários e contextos ficam só no Drive; os manifestos (id → msgid) ficam em `docs/westnorth/traducao-campanhas/manifestos/`.

```text
PROMPT — Westnorth: tradução pt-BR dos diálogos das campanhas (lote 5)

VOCÊ NÃO PRECISA ACESSAR O GITHUB. Tudo está nesta pasta do Google Drive (sem rede externa):
  M6_Divida_Upstream_HD / 19_Traducao_Campanhas
  https://drive.google.com/drive/folders/1ebhGnopWONW_0ncP8iHZzDTQFo0IRs7K

Contexto: Westnorth é um fork do jogo de estratégia em fantasia "The Battle for Wesnoth", rodando em celular. Você traduz do inglês para o português do Brasil os diálogos, objetivos e textos das campanhas (6.278 textos).

ARQUIVOS (todos na pasta acima)
- ENTRADA, um por vez: wesnoth-<campanha>-lote-NN.txt
    tsg = A Guarda do Sul (4 lotes)      h2tt = Herdeiro do Trono (9 lotes)    tdg = O Gambito do Enganador (4 lotes)
    dod = Crepúsculo da Aurora (1)       pap = Pérolas e Piratas (1)           thot = O Martelo de Thursagan (1)
    ei = Invasão Oriental (1)            utbs = Sob os Sóis Incandescentes (1) sof = O Cetro de Fogo (1)
    wof = Ventos do Destino (1)          nr = Renascimento do Norte (1)        sotbe = Filho do Olho-Negro (1)
    tb = Uma História de Dois Irmãos (1) manpages = páginas de manual (1)
- CONSULTA (leia antes do primeiro lote e consulte sempre):
    glossario-campanhas-pt_BR.tsv — títulos de campanhas e de cenários JÁ decididos (en → pt). Use exatamente.
    glossario-unidades-pt_BR.tsv — nomes de unidades (na pasta 17_Pacote_Gemini_Lote4/traducao). Use exatamente.
    contexto-tsg.tsv, contexto-h2tt.tsv, contexto-tdg.tsv, contexto-demais.tsv — para cada id: cenário, QUEM FALA e
    nota do autor. Use para o gênero, o tom e o sentido da fala. Não copie o contexto para a resposta.
- SAÍDA: um arquivo de texto por entrada, com o nome <entrada>-resposta.txt (ex.: wesnoth-tsg-lote-01-resposta.txt).
  O dono salva na pasta "respostas" do Drive.

ORDEM SUGERIDA: tsg 01–04, h2tt 01–09, tdg 01–04, depois os pequenos.

FORMATO (o programa que importa confere isto e recusa o que mudar)
Entrada e saída têm blocos assim:
### TG399
Texto em inglês, com quebras de linha reais.

Devolva o MESMO arquivo, mesmos ids, mesma ordem, com o texto traduzido. Responda SÓ com os blocos: sem introdução,
sem comentário, sem cercas ``` e sem Markdown. Um bloco = um id: não junte, não divida e NÃO PULE nenhum (nomes curtos
e títulos também se traduzem). Se a resposta ficar longa demais, pare num limite de bloco, escreva CONTINUA e espere eu
pedir "continue a partir de <id>". Dúvidas vão no fim, numa linha começando com "DÚVIDAS:".

O QUE NÃO PODE MUDAR (idêntico à entrada)
- Tudo dentro de < > (<i>, <b>, <span ...>, <img .../>, <ref dst='...'>). Traduza só o texto entre as etiquetas.
- Variáveis e macros: $name, $unit.name, {nome}, %s, %d, [nome]. Pode mudar a posição na frase.
- \n literais ficam como estão. Mesmo número de linhas e de linhas em branco. Aspas e apóstrofos curvos como no original.
- Nomes próprios de pessoas, cidades e reinos ficam em inglês (Konrad, Delfador, Li'sar, Elensefar, Weldyn, Wesnoth,
  Irdya...). Traduza só o TIPO do lugar ("Isle of Alduin" → "Ilha de Alduin") e os títulos ("King" → "Rei",
  "Queen" → "Rainha", "Lord" → "Lorde", "Chief" → "Chefe", "General" → "General"). Raças: humanos, elfos, anões, orcs,
  draconatos, tritões, lagartos (saurians), mortos-vivos, trolls, goblins. Facções: Lealistas, Rebeldes, Nortistas.
- Não acrescente nada, não resuma, não explique, não deixe nada em inglês além dos nomes próprios.

ESTILO
- Diálogo: mantenha a voz de quem fala (consulte o contexto). Português do Brasil natural, tratamento "você" quando fizer
  sentido; fantasia séria, sem gíria moderna. Prefira o sentido e o tom ao pé da letra; adapte expressões idiomáticas.
- Gênero gramatical: siga quem fala/de quem se fala segundo o contexto; sem pista, use o masculino.
- Anões escoceses (dinna, ye, ta): português coloquial levemente rústico ("num sei", "ocê"), sem exagero nem regionalismo
  marcado. Orcs: diretos e ríspidos. Elfos e magos: mais formais. Gritos/onomatopeias adaptam-se (SHRIEK! → GUINCHO!).
- Objetivos de cenário ("Defeat all enemy leaders") → imperativo curto: "Derrote todos os líderes inimigos".
- Termos fixos: hex = hexágono; village = aldeia; keep = torre de menagem; castle = castelo; turn = turno; gold = ouro;
  scenario = cenário; campaign = campanha; undead = mortos-vivos; leader = líder; recruit = recrutar.
- Termo não listado com mais de uma opção: escolha uma e use sempre a mesma em todos os lotes; registre em DÚVIDAS.

SE O PROGRAMA RECUSAR BLOCOS
Você receberá <entrada>-erros.txt no mesmo formato, com "<!-- problema: ... -->" antes de cada bloco que falhou. Refaça SÓ
esses blocos, no mesmo formato.

CONFIRA ANTES DE ENVIAR: mesmo número de blocos; cada bloco com o mesmo número de linhas e de etiquetas < >; o último
parágrafo dos blocos longos também foi traduzido.
```

## Como a resposta volta (agente)

```sh
python3 utils/westnorth/gemini_translations.py import <domínio> \
  docs/westnorth/traducao-campanhas/manifestos/wesnoth-<domínio>-manifest.json <respostas...>
python3 utils/westnorth/apply_translations.py
```

Blocos recusados vão para `<resposta>.erros.txt` (mesmo formato) e voltam ao Gemini. Depois: compilar os `.mo`, rodar `run_boost_tests` e `run_wml_tests`, abrir o PR.
