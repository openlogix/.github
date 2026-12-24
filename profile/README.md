<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://www.openlogix.org/brand/readme/openlogix-dark.svg">
  <img alt="Open Logix" src="https://www.openlogix.org/brand/readme/openlogix-light.svg" height="96">
</picture>

<br>

[![License: MIT or Apache 2.0](https://img.shields.io/badge/License-MIT%20or%20Apache%202.0-blue)](#license)

<img src="https://www.openlogix.org/brand/readme/macos.svg" height="40" alt="macOS (Apple Silicon)" title="macOS (Apple Silicon)"> <img src="https://www.openlogix.org/brand/readme/windows.svg" height="40" alt="Windows (x64)" title="Windows (x64)"> <img src="https://www.openlogix.org/brand/readme/linux.svg" height="40" alt="Linux (x64)" title="Linux (x64)">

[![engine-test](https://img.shields.io/github/actions/workflow/status/openlogix/logix-engine/test.yaml?branch=main&label=engine-test)](https://github.com/openlogix/logix-engine/actions/workflows/test.yaml)
[![engine-compat](https://img.shields.io/github/actions/workflow/status/openlogix/logix-engine/test-compat.yaml?branch=main&label=engine-compat)](https://github.com/openlogix/logix-engine/actions/workflows/test-compat.yaml)
[![engine-build](https://img.shields.io/github/actions/workflow/status/openlogix/logix-engine/build-pre-release.yaml?branch=main&label=engine-build)](https://github.com/openlogix/logix-engine/actions/workflows/build-pre-release.yaml)
[![engine-docs](https://img.shields.io/github/actions/workflow/status/openlogix/logix-engine/publish-docs.yaml?branch=main&label=engine-docs)](https://github.com/openlogix/logix-engine/actions/workflows/publish-docs.yaml)
[![engine-restarts](https://img.shields.io/github/actions/workflow/status/openlogix/logix-engine/restart-lost-jobs.yaml?branch=main&label=engine-restarts)](https://github.com/openlogix/logix-engine/actions/workflows/restart-lost-jobs.yaml)
[![catalog-test](https://img.shields.io/github/actions/workflow/status/openlogix/logix-catalog/test.yaml?branch=main&label=catalog-test)](https://github.com/openlogix/logix-catalog/actions/workflows/test.yaml)
[![catalog-build](https://img.shields.io/github/actions/workflow/status/openlogix/logix-catalog/build-pre-release.yaml?branch=main&label=catalog-build)](https://github.com/openlogix/logix-catalog/actions/workflows/build-pre-release.yaml)
[![catalog-docs](https://img.shields.io/github/actions/workflow/status/openlogix/logix-catalog/publish-docs.yaml?branch=main&label=catalog-docs)](https://github.com/openlogix/logix-catalog/actions/workflows/publish-docs.yaml)
[![core-build](https://img.shields.io/github/actions/workflow/status/openlogix/logix-core/build-pre-release.yaml?branch=main&label=core-build)](https://github.com/openlogix/logix-core/actions/workflows/build-pre-release.yaml)
[![core-restarts](https://img.shields.io/github/actions/workflow/status/openlogix/logix-core/restart-lost-jobs.yaml?branch=main&label=core-restarts)](https://github.com/openlogix/logix-core/actions/workflows/restart-lost-jobs.yaml)
[![ide-test](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/test.yaml?branch=main&label=ide-test)](https://github.com/openlogix/logix-ide/actions/workflows/test.yaml)
[![ide-test-slow](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/test-slow.yaml?branch=main&label=ide-test-slow)](https://github.com/openlogix/logix-ide/actions/workflows/test-slow.yaml)
[![ide-compat](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/test-compat.yaml?branch=main&label=ide-compat)](https://github.com/openlogix/logix-ide/actions/workflows/test-compat.yaml)
[![ide-build](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/build-pre-release.yaml?branch=main&label=ide-build)](https://github.com/openlogix/logix-ide/actions/workflows/build-pre-release.yaml)
[![ide-docs](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/publish-docs.yaml?branch=main&label=ide-docs)](https://github.com/openlogix/logix-ide/actions/workflows/publish-docs.yaml)
[![ide-restarts](https://img.shields.io/github/actions/workflow/status/openlogix/logix-ide/restart-lost-jobs.yaml?branch=main&label=ide-restarts)](https://github.com/openlogix/logix-ide/actions/workflows/restart-lost-jobs.yaml)
[![site](https://img.shields.io/github/actions/workflow/status/openlogix/openlogix.github.io/pages%2Fpages-build-deployment?branch=main&label=site)](https://github.com/openlogix/openlogix.github.io/actions/workflows/pages/pages-build-deployment)
[![actions-test](https://img.shields.io/github/actions/workflow/status/openlogix/.github/actions-test.yaml?branch=main&label=actions-test)](https://github.com/openlogix/.github/actions/workflows/actions-test.yaml)
[![repos-janitor](https://img.shields.io/github/actions/workflow/status/openlogix/.github/repos-janitor.yaml?branch=main&label=repos-janitor)](https://github.com/openlogix/.github/actions/workflows/repos-janitor.yaml)

Easy-to-use open source tools for FPGA design. All built on one engine. [www.openlogix.org](https://www.openlogix.org)

## Repos

### Products

| Repo | What it is | Status |
| --- | --- | --- |
| [logix‑ide](https://github.com/openlogix/logix-ide) | Logix IDE. FPGA design, made easy. | Available now |
| [logix‑engine](https://github.com/openlogix/logix-engine) | Logix Engine. One open engine to build and test FPGA designs and program boards, for any IDE or AI agent. | Available now |

### Packages

| Repo | What it is | Status |
| --- | --- | --- |
| [logix‑catalog](https://github.com/openlogix/logix-catalog) | Logix Catalog. Every FPGA board, described once. Open board data for every Open Logix tool and any other project, intended to be read through Logix Engine. | Live |
| [logix‑core](https://github.com/openlogix/logix-core) | The FPGA tools Logix Engine downloads, packaged from their upstream releases. Not for use on its own: only through Logix Engine; its content may change at any time. | Live |

### Website and shared files

| Repo | What it is | Status |
| --- | --- | --- |
| [openlogix.github.io](https://github.com/openlogix/openlogix.github.io) | The Open Logix website, www.openlogix.org. | Live |
| [.github](https://github.com/openlogix/.github) | Shared GitHub Actions and org-wide files for Open Logix repos. | Live |

### Coming later

| Repo | What it is | Status |
| --- | --- | --- |
| [logix‑ai](https://github.com/openlogix/logix-ai) | Logix AI. AI agents that design and test FPGA logic and program the board. | Coming later |
| [logix‑cli](https://github.com/openlogix/logix-cli) | Logix CLI. FPGA builds from the command line: build and test designs, program boards. | Coming later |
| [logix‑vscode](https://github.com/openlogix/logix-vscode) | Logix VSCode. The full FPGA workflow inside VS Code. | Coming later |
| [logix‑studio](https://github.com/openlogix/logix-studio) | Logix Studio. Draw your FPGA design. | Coming later |
| [logix‑remote](https://github.com/openlogix/logix-remote) | Logix Remote. A network adapter for developing on FPGA boards anywhere. | Coming later |

## License

All Open Logix code is free and open source, under [MIT](https://github.com/openlogix/.github/blob/main/LICENSE-MIT) or [Apache 2.0](https://github.com/openlogix/.github/blob/main/LICENSE-APACHE), at your option.
