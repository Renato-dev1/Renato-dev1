<div align="center">

<img src="assets/banner.svg" alt="Renato (Renato-dev1): Android velho vira servidor de verdade" width="100%">

<br>

[![C4 Labs](https://img.shields.io/badge/C4%20Labs-organiza%C3%A7%C3%A3o-22d3ee?style=for-the-badge&logo=github&logoColor=white&labelColor=0b1220)](https://github.com/C4-Labs)
[![headless-lab](https://img.shields.io/github/v/release/C4-Labs/headless-lab?style=for-the-badge&label=headless-lab&color=3dff9a&labelColor=0b1220&logo=android&logoColor=3dff9a)](https://github.com/C4-Labs/headless-lab/releases/latest)
[![Documentação](https://img.shields.io/badge/docs-c4labs.fefeh.fun-f472b6?style=for-the-badge&logo=materialformkdocs&logoColor=white&labelColor=0b1220)](https://c4labs.fefeh.fun)
[![Licença MIT](https://img.shields.io/github/license/C4-Labs/headless-lab?style=for-the-badge&color=8b98a5&labelColor=0b1220)](https://github.com/C4-Labs/headless-lab/blob/master/LICENSE)

[**Em foco**](#-em-foco-agora) · [**headless-lab**](#-headless-lab) · [**Como funciona**](#-como-as-peças-se-encaixam) · [**Roadmap**](#%EF%B8%8F-roadmap) · [**Participe**](#-participe) · [**English**](#-in-english)

</div>

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 👋 Oi, eu sou o Renato

Faço ferramentas de linha de comando para dar uma **segunda vida a celulares Android velhos**: o aparelho da gaveta vira um servidor de verdade, ligado 24 horas, sem interface gastando RAM e sem susto na hora de mexer no sistema.

- 🧪 Mantenho o **[C4 Labs](https://github.com/C4-Labs)**: ferramentas abertas para Android com root (Termux + Magisk).
- 🖥️ Meu servidor de casa é um **Galaxy A03 Core** (2 GB de RAM, sem chip), ligado o tempo todo.
- 🤝 Porto e testo em outros aparelhos com a ajuda de amigos. O mais recente é um **Galaxy J7 Prime** (Android 8.1).
- 📚 Documentação em português e inglês, com o site feito em parceria com o Fefeh.
- 🛟 Três regras em tudo que eu escrevo: **mostrar antes de mexer**, **sempre dar um jeito de voltar atrás** e **nunca travar o boot**.

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 🚀 Em foco agora

| Projeto | Situação |
|---|---|
| **[headless-lab](https://github.com/C4-Labs/headless-lab)** | v1.1.0 publicada · 11 ferramentas · licença MIT |
| **C4 Panel Center** | primeiras versões beta **4.0.0** em breve |
| **`pkg install headless-lab`** | PR [#3227](https://github.com/termux-user-repository/tur/pull/3227) aberto no TUR, em revisão |

<div align="center">

<img src="assets/c4-panel-center.svg" alt="C4 Panel Center: primeiras versões beta 4.0.0 em breve" width="560">

</div>

<!--RELEASE:START-->
**Última release do headless-lab:** [v1.1.0](https://github.com/C4-Labs/headless-lab/releases/tag/v1.1.0) · 10/12/2026
<!--RELEASE:END-->

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 🧪 headless-lab

> Transforme um Android antigo, com root, em um servidor headless de verdade.

<div align="center">

<img src="assets/terminal.svg" alt="Terminal do Termux no Galaxy A03 Core rodando screen-state, battery e appctl" width="640">

<sub>Saídas do A03 Core, resumidas para caber.</sub>

</div>

- `appctl`: central de apps, com lista por categoria, risco em cada item, pacotes críticos bloqueados, backup e `--restore`
- `createswap`: memória, com swap e ZRAM, plano na tela, trava de RAM e rollback
- `battery`: bateria completa, com a temperatura lida de várias fontes e `--debug`
- `touch-ctl`: liga e desliga o touch, bloqueia áreas e mostra o estado (acaba com o *ghost touch* de tela trincada)
- `screen-state` e `screen-toggle`: dizem se a tela está ligada (em código de saída, para scripts) e ligam, desligam ou alternam
- `labpulse`: telemetria, com mensagem ao vivo no Discord, alertas e painel web local
- `hl-diag`: relatório do aparelho, com filtro de privacidade, para portar o projeto
- `hl-env`: detecta o aparelho (Android, Termux, arquitetura, root) e o estado da libfk, com saída `--json`
- `user-list`: usuários e UIDs do Android com pacotes, processos e RAM
- `fk-ctl`: identidade personalizada do Termux (usuário, grupo e hostname)

```bash
git clone https://github.com/C4-Labs/headless-lab.git
cd headless-lab && ./install.sh
```

Prefere baixar pronto? Pegue o pacote na [última release](https://github.com/C4-Labs/headless-lab/releases/latest), com `SHA256SUMS` para conferir.

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 🧩 Como as peças se encaixam

<div align="center">

<img src="assets/arquitetura.svg" alt="Fluxo: Android antigo com root, Termux, 11 ferramentas, labpulse, Discord e painel web" width="440">

</div>

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 🛠️ Stack

![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![Termux](https://img.shields.io/badge/Termux-000000?style=flat-square&logo=termux&logoColor=white)
![Magisk](https://img.shields.io/badge/Magisk-00AF9C?style=flat-square)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![MkDocs Material](https://img.shields.io/badge/MkDocs%20Material-526CFE?style=flat-square&logo=materialformkdocs&logoColor=white)
![Tailscale](https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white)

## 🖥️ Laboratório

- **Servidor 24/7:** Galaxy A03 Core (SM-A032M), Android 13 Go, 2 GB de RAM, Magisk
- **Porte e testes:** Galaxy J7 Prime (SM-G610M), Android 8.1
- **Acesso:** SSH por Tailscale, sempre headless

## 🗺️ Roadmap

- [x] **headless-lab v1.1.0**: 11 ferramentas, `fk-ctl` reescrito (compila, testa e tem botão de emergência), docs em português e inglês, release com checksums
- [x] Primeiros testes no **Galaxy J7 Prime** (Android 8.1)
- [ ] Pacote **`pkg install headless-lab`** pelo TUR (PR [#3227](https://github.com/termux-user-repository/tur/pull/3227) em revisão; pedido original [#3191](https://github.com/termux-user-repository/tur/issues/3191))
- [ ] **C4 Panel Center**: primeiras versões beta **4.0.0**
- [ ] Mais aparelhos no catálogo do `appctl`, a partir dos relatos de quem usa

## 🤝 Participe

Tem um Android velho com root na gaveta? Rode `hl-diag`, leia o relatório (ele já sai filtrado) e abra um **[relato de aparelho](https://github.com/C4-Labs/headless-lab/issues/new/choose)**. É assim que o catálogo de apps e a leitura de bateria passam a funcionar no seu modelo. Se o projeto te ajudou, uma ⭐ no [repositório](https://github.com/C4-Labs/headless-lab) ajuda a ele chegar em mais gente.

<img src="assets/divider.svg" alt="" width="100%" height="6">

## 🇺🇸 In English

<details>
<summary><b>Read in English</b></summary>

<br>

I build **safe, reversible command-line tools** that give old Android phones a second life as 24/7 headless servers (Termux + Magisk).

- **[headless-lab](https://github.com/C4-Labs/headless-lab)** (v1.1.0, MIT): 11 tools for app debloating with risk levels (`appctl`), swap/ZRAM (`createswap`), battery and temperature (`battery`), touch and screen control, Discord telemetry with a local web panel (`labpulse`) and a privacy-filtered device report (`hl-diag`). Docs in English and Portuguese: [c4labs.fefeh.fun](https://c4labs.fefeh.fun).
- **C4 Panel Center**: first **4.0.0 beta** releases coming soon.
- **Packaging**: a `pkg install headless-lab` pull request is open on [TUR](https://github.com/termux-user-repository/tur/pull/3227).
- **My home server**: a Galaxy A03 Core (2 GB RAM, no SIM) running 24/7. Ported to a Galaxy J7 Prime (Android 8.1) with a friend's help.

Every tool follows three rules: **show the plan before touching anything**, **always leave a way back**, and **never block the boot**.

Have an old rooted phone? Run `hl-diag` and open a [device report](https://github.com/C4-Labs/headless-lab/issues/new/choose).

</details>

<div align="center">

<sub>Feito no Termux, com café e muito `pkg install`.</sub>

</div>
