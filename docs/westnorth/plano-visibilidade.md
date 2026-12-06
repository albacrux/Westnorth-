# Plano de visibilidade do Westnorth

Pedido do dono (2026-12-06): dar mais visibilidade ao fork. Pontos dados:

- a única versão do jogo na Google Play é **paga**; o Westnorth pode ser publicado **gratuitamente** em outros lugares;
- ganhar **contribuidores** e **espalhar para mais forks** já é um ótimo resultado;
- o **nome do repositório** (`Westnorth-`, com hífen no fim) não ajuda e precisa ser corrigido;
- a página do repositório precisa **mostrar, como comunicação de marketing**, tudo o que já foi feito (otimizações visuais e de
  qualidade de vida).

## 1. Ponto de partida (medido em 2026-12-06)

| Item | Situação |
|---|---|
| Estrelas / forks | 0 / 0 |
| Downloads do APK (`nightly`) | 0 |
| Descrição, tópicos, site do repositório | vazios |
| `README.md` | o do upstream (Wesnoth), com uma nota de 5 linhas sobre o fork |
| Releases | só `nightly` (pré-lançamento que muda a cada push) e `core-data-2` |
| Tamanho do primeiro uso | APK 60 MB + dados 452 MB + patch 36 MB (música vem do SourceForge) |
| Issues, Discussions, modelos de issue | issues ligadas, sem modelos, Discussions desligadas |

Diagnóstico: quem chega ao repositório não sabe o que o projeto é, não vê nenhuma imagem e não encontra um botão "baixar".
Ninguém baixou o APK. O primeiro uso exige ~0,5 GB, o que pede aviso claro.

## 2. Frentes e o que cada uma entrega

### A. Identidade (feito neste ciclo)

1. **Renomear o repositório** `albacrux/Westnorth-` → `albacrux/westnorth`. O GitHub redireciona o nome antigo (web, git e
   downloads de release), então links e APKs já instalados continuam funcionando. As URLs fixas do app
   (`InitActivity.java`) e do empacotador (`make-data-packages.sh`) passam para o nome novo.
2. **Descrição e tópicos**: *"The Battle for Wesnoth for phones: touch-first UI, HD art, pt-BR, class system. Free, open source (GPL),
   Android APK."* Tópicos: `wesnoth`, `battle-for-wesnoth`, `android`, `android-game`, `strategy-game`, `turn-based-strategy`,
   `tactical-rpg`, `open-source-game`, `hex-grid`, `mobile-game`, `touch-ui`, `sdl`, `cpp`, `lua`, `wml`, `game-fork`,
   `brazilian-portuguese`.
3. **README de vitrine** em inglês (`README.md`) e português (`README.pt-BR.md`): imagem de capa, selos, por que existe, o que
   mudou (com capturas), controles de toque, arte HD, qualidade de vida, tradução, instalar, contribuir, "faça o seu fork",
   créditos e licença. O texto do upstream fica recolhido no fim.
4. **Capturas de vitrine** em `docs/westnorth/vitrine/` (1600×720, geradas pelo `screenshot.sh`, tema Celes, pt-BR).

### B. Porta de entrada para quem quer ajudar

1. **Modelos de issue** (`.github/ISSUE_TEMPLATE/`): relato de aparelho (modelo, versão do Android, captura de tela), tradução,
   ideia de interface.
2. **Rótulos** `good first issue`, `help wanted`, `translation`, `ui`, `art`, `android`, `balance`.
3. **Issues iniciais** para quem chega (cada uma curta, com critério de pronto): traduzir uma campanha para pt-BR, testar em
   aparelhos diferentes, revisar uma tela do editor para o celular, esconder a aba Atalhos no celular.
4. **Discussions** ligadas (Ideias, Mostre seu fork, Perguntas).
5. **`CONTRIBUTING` do fork** curto no `README` e apontando para `docs/westnorth/achados-ui.md`.

### C. Distribuição gratuita (fora da Google Play)

| Canal | Como | Quem faz | Estado |
|---|---|---|---|
| **GitHub Releases** | Versão estável `v0.1.0-alpha` (não pré-lançamento) com o APK e as notas; o `nightly` continua para testes | agente | feito neste ciclo |
| **Obtainium** | Funciona direto com a URL do repositório (marcar "incluir pré-lançamentos" enquanto só houver `nightly`) | usuário | documentado no README |
| **IzzyOnDroid** (repositório F-Droid de terceiros que lê releases do GitHub) | Pedido de inclusão no GitLab do IzzyOnDroid; pede APK de release assinado, licença livre e metadados. Texto pronto em `docs/westnorth/divulgacao/izzyondroid.md` | dono (conta GitLab) | pronto para enviar |
| **F-Droid oficial** | Metadados de loja prontos em `fastlane/metadata/android/` (en-US e pt-BR, com as capturas). Falta a receita de build no `fdroiddata`: o F-Droid compila do código-fonte (SDL3, Boost) e assina com a chave deles, o que exige um `Build` reprodutível e **trocar a chave de debug** | agente (receita) + dono (envio) | metadados prontos; receita depois do 1º release assinado |
| **itch.io** | Página gratuita com o APK (`butler push`); as doações do upstream já entram por lá | dono (conta itch) | texto pronto em `divulgacao/itchio.md` |
| **Site (GitHub Pages)** | Página de apresentação com download e capturas | agente | ligar depois do primeiro release estável |

Observação sobre a Google Play: a versão paga existe para apoiar o projeto original. O README pede, de forma explícita, que quem
gostar apoie o Wesnoth oficial. Publicar o Westnorth na Play só faria sentido com conta de desenvolvedor (US$ 25) e política de
conteúdo; fica fora do plano por ora.

### D. Divulgação (textos prontos; quem publica é o dono)

Rascunhos em `docs/westnorth/divulgacao/` (inglês e português), cada um com título, texto e as capturas a anexar:

| Onde | Observação |
|---|---|
| **Fóruns do Wesnoth** (Development › Android, ou Add-ons/Showcase) | Público certo: entende a licença e pode apontar o que enviar ao upstream. Ler as regras do fórum antes. |
| **Discord do Wesnoth** (#android / #general) | Mensagem curta com a imagem de capa e o link. |
| **r/wesnoth**, **r/opensourcegames**, **r/AndroidGaming**, **r/brdev** / **r/jogos** | Um post por comunidade, sem repetir texto; respeitar a regra de autopromoção de cada uma. |
| **Show HN** (Hacker News) | Ângulo técnico: "tornando um jogo de estratégia de 2003 usável com um polegar". |
| **Mastodon / Bluesky** com `#wesnoth` `#opensource` `#androidgames` | Fio com 4 capturas. |
| **Comunidades de tradução** | Chamar para traduzir as campanhas (pt-BR é o primeiro idioma). |

Regras: dizer sempre que é um fork do Wesnoth, linkar o projeto original e o pedido de doação, e nunca insinuar apoio oficial.

### E. Espalhar para mais forks

- Seção "Faça o seu fork" no README, com o mapa do que é separável (toque, tema do HUD, tamanhos da GUI2, pipeline de arte, empacotamento).
- Comentários `// Westnorth:` já marcam o C++ do fork; manter.
- Documentar `docs/westnorth/forks.md`: como importar o tema do HUD como add-on, como usar o `screenshot.sh` e o teste de fumaça
  em outro fork, e como sincronizar com o upstream por cherry-pick.
- Oferecer ao upstream o que for independente do fork (correção da normalização de toque do SDL3, tooltips, por exemplo): é a
  melhor propaganda técnica e reduz o trabalho de manter o fork.

## 3. Como medir

Toda semana, no começo de um ciclo, registrar em `docs/westnorth/metricas-visibilidade.md`:

- estrelas, forks, observadores (`gh api repos/albacrux/westnorth`);
- downloads do APK (`download_count` dos assets do release);
- visitas e referências (aba Insights › Traffic, só o dono vê);
- issues abertas por pessoas de fora e PRs de fora.

Metas para os 60 dias seguintes: 50 estrelas, 200 downloads do APK, 3 contribuidores externos (qualquer tipo), 1 fork com
mudança própria, Westnorth listado no IzzyOnDroid ou no F-Droid.

## 4. Riscos e cuidados

- **Marca**: não usar o logotipo do Wesnoth como se fosse nosso; a imagem de capa mostra o jogo como ele é, com o nome "fork".
- **Arte feita por IA**: dizer no README (feito) e manter a lista de ferramentas; se o upstream ou uma loja exigir, trocar por arte humana.
- **Primeiro uso de 0,5 GB**: avisado no README; trabalho futuro: empacotar só o que o Westnorth usa.
- **APK com chave de debug**: serve para testar e atualizar por cima (D4), mas lojas exigem chave de release; o dono precisa criar e
  guardar uma (fora do repositório) antes do F-Droid/IzzyOnDroid.
- **Renomear o repositório**: links antigos redirecionam, mas qualquer integração presa ao nome (webhooks, remotes locais) precisa ser atualizada.

## 5. Ordem de execução

1. Renomear o repositório, descrição e tópicos. 2. README (en/pt-BR), capturas e este plano. 3. Modelos de issue, rótulos, issues
iniciais e Discussions. 4. Release estável `v0.1.0-alpha`. 5. Metadados de F-Droid e textos de divulgação. 6. Dono publica os
posts e envia o pedido ao IzzyOnDroid. 7. Medir e ajustar.
