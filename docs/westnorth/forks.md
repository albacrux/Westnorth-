# Como fazer o seu fork do Westnorth

O Westnorth é GPL e forks são bem-vindos (veja o plano em `plano-visibilidade.md`). Esta página diz o que dá para levar
**separadamente**, onde fica e como testar. Tudo foi feito para ser mexido por WML/Lua primeiro e C++ só quando não havia outro jeito.

| Peça | Onde fica | Para que serve | Depende de C++? |
|---|---|---|---|
| Tamanhos de toque da GUI2 | `data/gui/themes/celes` e `default` (blocos `#ifdef ANDROID`) | Botões de 44 px, caixas, deslizantes, menus suspensos, fontes de celular | Não |
| Tema de HUD do celular | `data/themes/westnorth.cfg` + `images/themes/westnorth` | Mapa em tela cheia, cartão da unidade, ouro, minimapa recolhível | Pouco: botões do HUD e minimapa (`display.cpp`) |
| Entrada por toque | `src/mouse_events.cpp`, `src/mouse_handler_base.cpp` e `src/touch_pinch.hpp` (marcados `// Westnorth:`) | Tocar para selecionar/mover/atacar, pinça, toque longo | Sim |
| Diálogos refeitos | `data/gui/themes/default/dialogs` (`unit_attack`, `westnorth_recruit`, `unit_advance`, `campaign_dialog`, `story_viewer`) | Ataque em duelo, recrutar em cartões, evolução, campanhas | Pouco (`units_dialog`, `attack_predictions`) |
| Arte HD por redirecionamento | `data/westnorth/image-redirects.txt` + `utils/westnorth/integrate_upstream_sprites.py` | Troca a arte de uma unidade sem editar o `.cfg` dela | Sim, um mapa de caminhos em `filesystem.cpp` |
| Gerador de texturas de terreno | `utils/westnorth/gen_terrain.py`, `validate_terrain.py` | Transforma uma textura 1024² nos hexes do jogo | Não (Python) |
| Validadores | `utils/westnorth/validate_*.py` | Rejeitam arte fora do padrão antes de entrar | Não |
| Dados do Android | `packaging/android/westnorth` | APK pequeno que baixa dados do release (`core`, `patch`, `music`) | Java |
| Teste de fumaça | `utils/westnorth/smoke_1600x720.sh` | Falha se uma tela não couber em 1600×720 | Não |
| Capturas | `utils/westnorth/screenshot.sh` | Abre o jogo no Xvfb, clica e tira prints | Não |
| Traduções | `utils/westnorth/translations` + `apply_translations.py` | Tabelas pt-BR aplicadas aos `.po` | Não |

## Receita rápida

1. Faça o fork e compile no desktop (`CLAUDE.md`, seção "Build e testes locais").
2. `WESTNORTH_ANDROID=1 utils/westnorth/screenshot.sh -b build/wesnoth OUT` mostra o jogo como o celular o vê.
3. Mude o tamanho de uma tela só em `#ifdef ANDROID` e rode `utils/westnorth/smoke_1600x720.sh`.
4. Para trazer correções do Wesnoth: `git cherry-pick` a partir de `https://github.com/wesnoth/wesnoth` (não faça merge do upstream inteiro).
5. Conte o que fez em uma issue ou nas Discussions e a gente linka no README.

## O que o upstream poderia aceitar

Correções independentes do fork, boas candidatas a PR no Wesnoth: normalização das coordenadas de dedo do SDL3, tamanhos
de widget por plataforma, tooltips maiores, o teste de fumaça de resolução. Se quiser levar, abra uma issue aqui avisando.
