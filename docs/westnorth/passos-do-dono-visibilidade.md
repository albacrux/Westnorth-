# Passos que só o dono pode fazer (visibilidade, D134)

O ambiente do agente **não pode** criar releases, nem alterar descrição, tópicos, nome ou Discussions do repositório
(o proxy responde "not permitted for this session type"). Já foram feitos pelo agente: README de vitrine, capturas,
modelos de issue, rótulos (`ui`, `art`, `android`, `balance`, além dos que já existiam) e cinco issues iniciais (#115 a #119).
Os links do README e dos modelos já apontam para `albacrux/westnorth`: **eles só funcionam depois do passo 1.**

## 1. Renomear o repositório (3 min)
Settings › General › Repository name: `Westnorth-` → `westnorth`. O GitHub redireciona o nome antigo (web, git, downloads
de release), então remotes locais e APKs instalados continuam funcionando. Depois, em qualquer clone antigo:
`git remote set-url origin https://github.com/albacrux/westnorth.git`.

## 2. Descrição e tópicos (Settings › About, a engrenagem ao lado de "About")
- Description: `The Battle for Wesnoth for phones: touch-first UI, HD art, Brazilian Portuguese, class system. Free, open source (GPL), Android APK.`
- Topics: `wesnoth` `battle-for-wesnoth` `android` `android-game` `strategy-game` `turn-based-strategy` `tactical-rpg`
  `open-source-game` `hex-grid` `mobile-game` `touch-ui` `sdl` `cpp` `lua` `wml` `game-fork` `brazilian-portuguese`
- Marque "Releases" e desmarque "Packages"/"Deployments" na barra lateral, se quiser a página mais limpa.

## 3. Discussions
Settings › General › Features › marque **Discussions**. Categorias sugeridas: Ideias, Mostre seu fork, Perguntas.

## 4. Imagem de pré-visualização social (1280×640)
Settings › General › Social preview › Upload. Sugestão: `docs/westnorth/vitrine/01-titulo.jpg` cortada em 2:1, com o nome
"Westnorth" por cima. É a imagem que aparece quando o link é colado no Discord, WhatsApp, Reddit e X.

## 5. Release estável `v0.1.0-alpha`
Releases › Draft a new release:
- Tag: `v0.1.0-alpha` (target: `main`); marque **Set as the latest release** (não marque pre-release).
- Título: `Westnorth v0.1.0-alpha`; texto: copie `docs/westnorth/release-notes/v0.1.0-alpha.md`.
- Anexo: baixe `westnorth-arm64-v8a.apk` do release `nightly` (o build mais recente da `main`) e anexe.
- Depois disso, troque no README os links "Baixar" de `releases/tag/nightly` para `releases/latest`.

## 6. Divulgação
Textos prontos em `docs/westnorth/divulgacao/` (posts em inglês e português, IzzyOnDroid, itch.io). Leia antes as regras de
cada comunidade; sempre diga que é um fork do Wesnoth e linke o original. Registre o resultado em `metricas-visibilidade.md`.

## 7. Chave de release do APK
O APK atual usa a chave de debug (D4), boa para atualizar por cima, mas IzzyOnDroid e F-Droid exigem chave de release.
Crie uma (`keytool -genkeypair ...`), guarde **fora do repositório** e me avise para configurar o workflow com segredos.
