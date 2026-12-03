# Teste de estresse: quantas unidades simultâneas na tela (2026-12-02)

Pedido do dono, antes do teste prático no A06: levantar quantas unidades o jogo suporta
ao mesmo tempo na tela, com indicadores de desempenho. Este documento traz o método, os
números, o que dá para concluir **e o que não dá** (os números vêm de um PC virtual, não
do celular).

## 1. Resumo

| Pergunta | Resposta (com a ressalva da seção 2) |
|---|---|
| Quantas unidades cabem na tela do A06? | No zoom inicial do celular (108, 1,5×) a tela mostra até **~157 hexes** (contando os cortados nas bordas, que foi o máximo de unidades visíveis medido). Esse é o teto físico; no zoom 72 seriam ~300. |
| Até onde o jogo roda folgado? | **Até ~100 unidades no mapa**: o motor gasta ≤ 2,7 ms por quadro neste PC (≈ 8–16 ms estimados no A06, dentro dos 16,7 ms de 60 quadros/s). |
| Onde fica no limite? | **~150 unidades visíveis**: 4–5 ms por quadro aqui (≈ 14–29 ms no A06): roda a 30 quadros/s, não a 60. |
| Onde quebra? | **200+ unidades no mapa** (mesmo com parte fora da tela) e a tela cheia no zoom 72 (300): 5,5–15 ms aqui (≈ 17–90 ms no A06). |
| Os sprites HD pioraram o desempenho? | **Não.** Arte antiga e nova dão o mesmo resultado (seção 5.4). |
| Há algo preocupante? | **Sim, duas coisas**: o jogo **não descansa** com muitas unidades (seção 6.1) e unidades **fora da tela** ainda custam (6.2). Ambas são do motor do upstream e ficaram registradas como candidatas a otimização. |

Campanhas e multijogador costumam ter dezenas de unidades (estimativa minha, não medi
cenários do jogo): ficam na faixa "folgada". O limite só importa para mapas muito grandes.

## 2. O que este teste é, e o que ele não é

- Rodou num contêiner Linux (Xeon 2,1 GHz, 4 núcleos) com uma tela virtual **Xvfb 1600×720**,
  o tamanho do A06 em paisagem, com o tema de HUD Westnorth, a interface Celes e as fontes
  do Android (`WESTNORTH_ANDROID=1`, que também dá o zoom inicial de 108 do celular).
- **O desenho é por software.** O ambiente não tem GPU nem GLX (testei `opengl` e
  `opengles2`: "Couldn't find matching GLX visual"), então o SDL desenha pela CPU. Numa
  amostragem de pilha com `gdb` (150 unidades paradas), 29 de 40 amostras estavam em
  `SDL_Blit_ARGB8888_ARGB8888_Blend_Scale`: a CPU do contêiner fazendo o trabalho que no
  celular é da GPU. Por isso **os quadros/s e a % de CPU daqui não valem para o A06**.
  Um efeito visível: no zoom 108 (escala 1,5×, que o software escala sprite a sprite) o
  jogo cai a ~21 quadros/s com 150 unidades, e no zoom 72 (sem escala) fica em ~59.
  Na GPU do celular essa escala sai de graça.
- O indicador que **não depende do renderizador** é o **tempo de render do motor**
  (`render_ms`): quanto a CPU gasta montando o quadro (percorrer unidades, animações,
  hexes invalidados, comandos de desenho). É isso que o A06, com núcleos bem mais lentos,
  vai sentir. Os números principais deste relatório são esse.
- A conversão para o A06 na seção 4 é uma **estimativa** (fator de 3× a 6× entre um núcleo
  deste Xeon e um Cortex-A75/A55 do Helio G85), não uma medição. **A medida definitiva tem
  de vir do aparelho** (seção 8).

## 3. Método

### Instrumentos novos (todos desligados por padrão)
- **Log de desempenho do motor** (`src/display.cpp`, marcado `// Westnorth:`): com
  `WESTNORTH_PERFLOG=1`, escreve em `stderr` uma linha por segundo
  `WNPERF t= frames= render_ms=média/p95/máx gap_ms=média/máx units= visible= zoom=
  rss_mb= cpu_pct=`. `frames` conta só redesenhos reais, `visible` são as unidades que
  tocam a área do mapa, `rss_mb` é a memória residente e `cpu_pct` o uso de CPU do
  processo. Funciona também no Android (`adb logcat`), quando houver como ligá-lo.
- `WESTNORTH_NO_REDIRECTS=1` (`src/filesystem.cpp`): ignora a tabela de redirecionamento e
  mostra a arte antiga do upstream, para comparar antes/depois dos sprites HD.
- **Cenários** `westnorth_stress_same` / `_mixed` / `_idle_*`
  (`data/test/scenarios/manual_tests/westnorth_stress.cfg`) e o **driver**
  `utils/westnorth/stress_test.py`, que sobe o Xvfb, roda o jogo, lê o log e imprime a tabela.

### Cenários
- **Varredura**: mapa 56×36, unidades em retângulo crescente a partir do centro, na
  proporção da tela (3 colunas por linha de hexes), com 10, 25, 50, 100, 150, 200 e 300
  unidades, metade de cada lado. Em cada passo, quatro fases: espera (script), **repaint**
  (tudo invalidado a cada quadro, como ao dar zoom), **scroll** (a câmera se move) e
  **anim** (todas as unidades animam defesa ao mesmo tempo).
  - `same`: só Lanceiros (melhor caso para o cache de imagens).
  - `mixed`: um tipo diferente por unidade, entre os 336 tipos do jogo (pior caso, e quase
    todos já com sprites HD).
- **Repouso real**: N unidades e o jogo esperando o jogador, sem laço de script, 20 s de
  amostragem de CPU. Antes de medir, o driver fecha o popup modal de objetivos (Return):
  um diálogo aberto faz o motor redesenhar o mapa a cada quadro e distorceu as primeiras
  medidas.
- Zoom 108 (celular) e zoom 72 (padrão do desktop, ~2× mais hexes).

## 4. Resultados principais

### 4.1 Custo de render do motor por quadro (indicador portátil), zoom do celular, tipos misturados

| Unidades no mapa / visíveis | Render médio (ms) | Render p95 (ms) | Estimativa no A06 (×3 a ×6) | Veredito |
|---|---|---|---|---|
| 11 / 11 | 0,6 | 1,1 | 2–4 ms | folgado |
| 26 / 26 | 0,8 | 1,3 | 2–5 ms | folgado |
| 51 / 51 | 1,2 | 2,0 | 4–7 ms | folgado |
| 101 / 101 | 2,7 | 5,0 | 8–16 ms | 60 quadros/s no limite |
| 151 / 151 | 4,8 | 24,5 (picos) | 14–29 ms | só 30 quadros/s |
| 201 / 157 | 5,5 | 10,1 | 17–33 ms | 30 quadros/s no limite |
| 301 / 157 | 8,4 | 13,5 | 25–50 ms | abaixo de 30 quadros/s |
| 301 / 301 (zoom 72, tela cheia) | 15,3 | 20,3 | 46–92 ms | inviável |

(Fase `repaint`, o pior caso por quadro. O orçamento por quadro é 16,7 ms a 60 quadros/s e
33 ms a 30 quadros/s, e o render do motor é só uma parte do quadro: o que sobra tem de
caber em eventos, IA, minimapa e envio dos comandos à GPU.)

### 4.2 Repouso real (jogo esperando o jogador), zoom do celular, tipos misturados

| Unidades (total/visíveis) | Quadros/s | Render médio (ms) | Render p95 (ms) | CPU % (neste PC) | RAM (MB) |
|---|---|---|---|---|---|
| 1 (só o líder) | 62 | 0,05 | 0,1 | 14 | — |
| 11 / 11 | 61 | 0,27 | 0,4 | 45 | 282 |
| 51 / 51 | 49 | 0,81 | 1,6 | 92 | 305 |
| 101 / 101 | 29 | 1,88 | 3,4 | 95 | 341 |
| 151 / 151 | 21 | 4,18 | 7,1 | 97 | 379 |
| 301 / 157 | 20 | 10,64 | 24,1 | 96 | 460 |

(Quadros/s e CPU % são do renderizador por software, não do celular: ver seção 2.)

### 4.3 Memória
Cresce **~0,6 MB por unidade** (282 MB com 11 unidades, 460 MB com 301; 0,56 MB com um
só tipo): é por instância, não por tipo de sprite, e as unidades fora da tela contam.
Pico de 457 MB com 300 unidades. O tempo para colocar unidades é desprezível (100 ms para
as últimas 100). Num aparelho de 3 a 4 GB, 300 unidades somam ~180 MB ao consumo base do
jogo: não é o limite.

## 5. Outras comparações

### 5.1 Tipos iguais × tipos diferentes
Com 150 unidades: Lanceiros iguais, 2,1 ms; todos os tipos, 4,8 ms. O cache de imagens
ajuda, mas o pior caso (tudo diferente) é só ~2× o melhor. Não há "penhasco".

### 5.2 Zoom 108 × zoom 72
Mesmo número de unidades, mais hexes no zoom 72: com 300 unidades a tela cheia custa 15,3
ms (zoom 72, 301 visíveis) contra 8,4 ms (zoom 108, 157 visíveis). Por unidade visível, o
custo é parecido: **o limite é o número de unidades visíveis, não o zoom.**

### 5.3 Rolagem e animação
Rolar o mapa e animar todas as unidades ao mesmo tempo custa o mesmo que o redesenho total
(a 100–150 unidades, 2–5 ms). Não achei fase pior que `repaint`.

### 5.4 Arte HD × arte antiga
Varredura completa com e sem a tabela de redirecionamento (`WESTNORTH_NO_REDIRECTS=1`):
render médio idêntico (151 unidades: 4,8 ms HD, 4,5 ms antiga; 301: 8,4 ms HD, 8,8 ms
antiga) e memória idêntica (454 MB HD, 460 MB antiga). **A integração dos sprites HD não
custou desempenho** (os quadros continuam 72×72; só a quantidade de arquivos mudou).

## 6. Achados que merecem atenção

### 6.1 O jogo não descansa com muitas unidades
O motor chama o render 60 vezes por segundo mesmo com o jogador parado. Com só o líder isso
é quase de graça (0,05 ms, CPU em 14%); com 50 unidades ou mais, cada quadro volta a
desenhar as unidades (o `render_ms` sobe a 0,8, 1,9, 4,2 ms em repouso com 50, 100, 150
unidades) e a CPU chega a ~96% (aqui, no renderizador por software). No celular a
GPU absorve parte disso, mas o custo do motor (4–5 ms × 60 por segundo × fator 3–6) deixa
um núcleo ocupado o tempo todo: **bateria e aquecimento**, mesmo no repouso. A causa
provável (não confirmada com perfilador) é que as animações das unidades (`standing`,
ociosidade) invalidam o hex a cada quadro, sem comparar se a imagem mudou, e os sprites HD
de 1 quadro não ajudam porque o motor ainda trata a animação como "viva".

### 6.2 Unidades fora da tela ainda custam
Com 301 unidades e 157 visíveis, o render é 10,6 ms em repouso (8,4 ms na varredura), mas
151 unidades todas visíveis custam 4,2 ms: as ~144 unidades fora da tela somam ~4–6 ms.
Algo no motor percorre todas as unidades a cada quadro (animações e atualização), mesmo
as que não aparecem. Hipótese, ainda sem perfil.

### 6.3 Picos
O p95 de render salta (24–39 ms em alguns passos de 150 unidades) nos primeiros segundos
depois de colocar unidades novas: é o carregamento de texturas ao primeiro desenho. No
celular isso aparece como um engasgo ao entrar num cenário cheio ou ao recrutar vários
tipos novos de uma vez.

## 7. Recomendações

Para o celular (todas reversíveis, em ordem de custo):
1. **Limitar a 30 quadros/s no Android** — **feito (D99, 2026-12-03)**. Com 10 unidades em
   repouso a CPU caiu de 59% para 27% neste PC; com 50, de 93% para 71%. O limitador do
   motor só esperava quando nada era desenhado; agora espera também depois de desenhar.
2. **Deixar o repouso barato também com muitas unidades** (hoje só é barato com poucas,
   6.1): investigar quais animações invalidam o hex sem necessidade (candidato: comparar a
   imagem do quadro antes de invalidar).
3. **Pular a atualização das unidades fora da tela** (6.2).
4. Tratar **~100 unidades** como orçamento padrão por mapa, e **150** como teto, nos mapas
   e cenários próprios do Westnorth; evitar passar de 200 no total.

## 8. Próximos passos

- **Rodar o mesmo teste no A06.** É a única forma de trocar a estimativa por medida. Falta
  um jeito de ligar o log no aparelho (hoje é variável de ambiente, que o Android não tem
  como o dono definir): proposta de um item "Mostrar desempenho" no menu e de uma
  versão jogável do cenário de varredura, que mostre ao fim a tabela na própria tela.
- Ver, no aparelho, o que a seção 6.1 faz com a bateria (consumo no repouso com ~100
  unidades).
- Perfilar 6.1 e 6.2 no desktop com mais cuidado (`perf`/`gdb` em uma build com símbolos)
  antes de mexer no motor.

## 9. Como repetir

```sh
# varredura de 10 a 300 unidades, zoom do celular, tipos misturados
utils/westnorth/stress_test.py --scenario mixed --zoom phone --out stress-out
# repouso real com 150 unidades
utils/westnorth/stress_test.py --idle 150 --scenario mixed --zoom phone --out stress-idle
# mesma coisa com a arte antiga, ou no zoom 72 do desktop
utils/westnorth/stress_test.py --scenario mixed --old-art --out stress-old
utils/westnorth/stress_test.py --scenario mixed --zoom desktop --out stress-desktop
```
Precisa de `Xvfb`, `xdotool` e do binário `./wesnoth`. Cada varredura leva ~3 minutos.
Para ver as linhas cruas num jogo qualquer: `WESTNORTH_PERFLOG=1 ./wesnoth ... 2> perf.log`.
