<div align="center">

# Awesome Craft CodeGen [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.

<img src="assets/craft-codegen.svg" alt="Pixel-art workshop with a code-editor crate, a token-to-code pipeline and a test board on a workbench, labelled CRAFT CODEGEN" width="100%">

![Tools](https://img.shields.io/badge/tools-56-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-9-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-2.33M-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-CodeGen?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-CodeGen?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen/commits/main)

</div>

Open-source tools can now cover a large part of a code-generation workflow: open code models, DeepSeek models and kernels, coding agent harnesses and CLIs, app and UI generators, IDE assistants, review and test generators, local serving engines, benchmarks, and prompt or rule collections. Official DeepSeek repositories are also listed in Awesome Craft DeepSeek. Several coding agents and harnesses are also listed in Awesome Craft Agents, and some Copilot alternatives are also listed in Awesome Craft GitHub. General inference servers are listed in Awesome Craft AI. Microsoft 365 Copilot tools are listed in Awesome Craft Copilot, not here. This list is about agent harnesses that run models against a codebase, not the Harness CI/CD company. Codestral is a Mistral code model; there is no dedicated official GitHub repository for it in this snapshot, so it has no entry of its own — check the licence published with the weights before use. Every GitHub entry below was checked on 2026-11-17. Check each project's code licence and, separately, the licence of any model weights you download. Some model weights use a custom Model License, the Llama community licence or other non-OSI terms; some clients use the Functional Source License or split open-core licences; those cases, and archived or unmaintained projects, are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Open code models](#open-code-models)
- [DeepSeek models and tooling](#deepseek-models-and-tooling)
- [Coding harnesses](#coding-harnesses)
- [App and UI generators](#app-and-ui-generators)
- [IDE autocomplete and assistants](#ide-autocomplete-and-assistants)
- [Code review, tests and docs](#code-review-tests-and-docs)
- [Local serving for code models](#local-serving-for-code-models)
- [Benchmarks](#benchmarks)
- [Prompts and rules](#prompts-and-rules)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">56</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">2.33M</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">323.3k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">26/56</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-17. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-17. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-17. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">2.33M</span>) and combined forks (<span class="ev-est">323.3k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (56 of 56 entries for stars, 56 of 56 for forks).
- Pushed in the last 30 days (<span class="ev-est">26/56</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-18. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>DeepSeek Harness</b></td><td>DeepSeek models and tooling</td><td align="right"><span class="ev-fact">282.6k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>OpenCode</b></td><td>Coding harnesses</td><td align="right"><span class="ev-fact">227.4k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Ollama</b></td><td>Local serving for code models</td><td align="right"><span class="ev-fact">187.3k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Codex CLI</b></td><td>Coding harnesses</td><td align="right"><span class="ev-fact">135.6k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">5</td><td><b>llama.cpp</b></td><td>Local serving for code models</td><td align="right"><span class="ev-fact">135.4k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">6</td><td><b>DeepSeek-V3</b></td><td>DeepSeek models and tooling</td><td align="right"><span class="ev-fact">104.9k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">7</td><td><b>vLLM</b></td><td>Local serving for code models</td><td align="right"><span class="ev-fact">97.1k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">8</td><td><b>OpenHands</b></td><td>App and UI generators</td><td align="right"><span class="ev-fact">93.6k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">9</td><td><b>DeepSeek-R1</b></td><td>DeepSeek models and tooling</td><td align="right"><span class="ev-fact">92.0k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">10</td><td><b>Screenshot to Code</b></td><td>App and UI generators</td><td align="right"><span class="ev-fact">81.3k</span></td><td><code>██████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Open code models" : 41903
    "DeepSeek models and tooling" : 554347
    "Coding harnesses" : 659038
    "App and UI generators" : 351186
    "IDE autocomplete and assistants" : 92332
    "Code review, tests and docs" : 25012
    "Local serving for code models" : 458779
    "Benchmarks" : 37470
    "Prompts and rules" : 107931
```

### Licences

![MIT](https://img.shields.io/badge/MIT-29-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-20-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-4-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square) ![CC0-1.0](https://img.shields.io/badge/CC0--1.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence, and the licence of any model weights, before you use a code-generation tool or download a checkpoint. GitHub Copilot clients, which may use GitHub's terms rather than an OSI licence, are listed in Awesome Craft GitHub.

## Open code models

Official repositories for open code-generation models. A repository licence often covers the code only; model weights can use a different licence, including a custom Model License or the Llama community licence. Codestral has no dedicated official GitHub repository in this snapshot; check the licence published with the weights before use.

- [Code Llama](https://github.com/meta-llama/codellama) - A family of large language models for code based on Llama 2, with foundation, Python and instruction-following variants. The repository has been archived. The licence file points to the Llama licence rather than an OSI licence; check those terms before use. This snapshot last saw a push on 2024-05-21. ![Stars](https://img.shields.io/github/stars/meta-llama/codellama?style=flat-square&label=%E2%AD%90)
- [CodeGeeX4](https://github.com/zai-org/CodeGeeX4) - Open-source multilingual code generation model in the CodeGeeX4 series, continually trained on GLM-4-9B. The code in the repository is Apache-2.0; the README says the model weights use a separate Model License, that CodeGeeX4-9B weights are open for academic research, and that commercial use requires a registration form. The repository was previously published as THUDM/CodeGeeX4. This snapshot last saw a push on 2024-08-25. Stale: last push 2024-08-25, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/zai-org/CodeGeeX4?style=flat-square&label=%E2%AD%90)
- [Granite Code Models](https://github.com/ibm-granite/granite-code-models) - Decoder-only code models from IBM for code generative tasks, trained with code written in 116 programming languages. The README says the models are distributed under Apache 2.0. The repository has been archived. This snapshot last saw a push on 2024-11-13. ![Stars](https://img.shields.io/github/stars/ibm-granite/granite-code-models?style=flat-square&label=%E2%AD%90)
- [OpenCoder](https://github.com/OpenCoder-LLM/OpenCoder-LLM) - An open cookbook for code large language models, with model, dataset and paper resources. The repository licence is MIT. This snapshot last saw a push on 2024-12-08. Stale: last push 2024-12-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/OpenCoder-LLM/OpenCoder-LLM?style=flat-square&label=%E2%AD%90)
- [Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) - Official repository for Qwen3-Coder, Qwen's agentic code model family, including Qwen3-Coder-480B-A35B-Instruct, Qwen3-Coder-30B-A3B-Instruct and Qwen3-Coder-Next. The Qwen2.5-Coder and CodeQwen1.5 repository URLs now redirect here. GitHub reports no standard SPDX licence and no licence file was found in the repository root; check the licence of any model weights you download. This snapshot last saw a push on 2026-03-24. ![Stars](https://img.shields.io/github/stars/QwenLM/Qwen3-Coder?style=flat-square&label=%E2%AD%90)
- [Seed-Coder](https://github.com/ByteDance-Seed/Seed-Coder) - A family of open-source code LLMs comprising base, instruct and reasoning models of 8B size, previously known as Doubao-Coder. The project is licensed under MIT. This snapshot last saw a push on 2025-06-06. Stale: last push 2025-06-06, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/ByteDance-Seed/Seed-Coder?style=flat-square&label=%E2%AD%90)
- [StarCoder2](https://github.com/bigcode-project/starcoder2) - A family of code generation models (3B, 7B and 15B), trained on 600+ programming languages from The Stack v2 and some natural language text. The README says the models are intended for code completion and are not instruction models. The repository licence is Apache-2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-03-06. Stale: last push 2024-03-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/bigcode-project/starcoder2?style=flat-square&label=%E2%AD%90)

## DeepSeek models and tooling

Official DeepSeek model repositories, the official DeepSeek Harness, and supporting kernels and storage. These projects are also listed in Awesome Craft DeepSeek. Several model READMEs distinguish a MIT code licence from a separate Model License; DeepSeek-R1 states that both the code and the weights are MIT, while its distilled variants keep their original Qwen or Llama licences.

- [3FS](https://github.com/deepseek-ai/3FS) - The Fire-Flyer File System, a high-performance distributed file system from DeepSeek aimed at AI training and inference workloads. Also listed in Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/3FS?style=flat-square&label=%E2%AD%90)
- [DeepEP](https://github.com/deepseek-ai/DeepEP) - A high-performance communication library from DeepSeek that provides expert-parallel all-to-all GPU kernels for MoE dispatch and combine. Also listed in Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepEP?style=flat-square&label=%E2%AD%90)
- [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) - A high-performance tensor-core kernel library from DeepSeek that brings together GEMM and related primitives used in modern large language models. Also listed in Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepGEMM?style=flat-square&label=%E2%AD%90)
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) - The official DeepSeek agent harness (dsh), built on an everything-is-a-plugin architecture. The project is MIT-licensed and describes itself as a developer preview with compatibility-breaking changes. Review the safety notice in the repository before running it. Also listed in Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/deepseek-harness?style=flat-square&label=%E2%AD%90)
- [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) - Official code and resources for DeepSeek Coder models. The README says this code repository is licensed under the MIT License, that use of the models is subject to the Model License, and that DeepSeek Coder supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-11-11. Stale: last push 2025-11-11, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepSeek-Coder?style=flat-square&label=%E2%AD%90)
- [DeepSeek-Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2) - An open-source mixture-of-experts code language model further pre-trained from an intermediate checkpoint of DeepSeek-V2. The README says the code repository is licensed under the MIT License, that use of the Base and Instruct models is subject to the Model License, and that the series supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-11-11. Stale: last push 2025-11-11, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepSeek-Coder-V2?style=flat-square&label=%E2%AD%90)
- [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) - Official repository for the DeepSeek-R1 and DeepSeek-R1-Zero reasoning models. The README says the code repository and the model weights are licensed under the MIT License. Distilled variants derived from Qwen-2.5 or Llama 3 remain under those original licences. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-04-09. Stale: last push 2025-06-27, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepSeek-R1?style=flat-square&label=%E2%AD%90)
- [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) - Official repository for DeepSeek-V3, a mixture-of-experts language model. The README says the code repository is licensed under the MIT License, that use of the Base and Chat models is subject to the Model License, and that the series supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-08-28. Stale: last push 2025-08-28, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepSeek-V3?style=flat-square&label=%E2%AD%90)
- [FlashMLA](https://github.com/deepseek-ai/FlashMLA) - DeepSeek's library of optimized attention kernels for inference. The README notes a 30 September 2026 release that removed support for earlier models, including DeepSeek V3, and changed the KV-cache format. Also listed in Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/FlashMLA?style=flat-square&label=%E2%AD%90)

## Coding harnesses

Open-source agent harnesses and CLIs that can run a model of your choice, DeepSeek included, against a local codebase. This means the agent-harness sense, not the Harness CI/CD company. Several of these tools are also listed in Awesome Craft Agents or Awesome Craft GitHub; those entries are kept short and cross-referenced.

- [Aider](https://github.com/Aider-AI/aider) - A command-line tool that lets you pair program with LLMs to start a new project or build on an existing codebase. Also listed in Awesome Craft Agents and Awesome Craft GitHub. This snapshot last saw a push on 2026-05-22. ![Stars](https://img.shields.io/github/stars/Aider-AI/aider?style=flat-square&label=%E2%AD%90)
- [Cline](https://github.com/cline/cline) - An open-source coding agent for the IDE, terminal and desktop. Also listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/cline/cline?style=flat-square&label=%E2%AD%90)
- [Codex CLI](https://github.com/openai/codex) - A coding agent from OpenAI that runs locally on your computer. Also listed in Awesome Craft Agents. Confirm any model-service terms before use. ![Stars](https://img.shields.io/github/stars/openai/codex?style=flat-square&label=%E2%AD%90)
- [Crush](https://github.com/charmbracelet/crush) - A coding agent for the terminal that wires your tools, code and workflows into the LLM of your choice. GitHub reports no standard SPDX licence; the licence file is the Functional Source License 1.1 with a later MIT conversion (FSL-1.1-MIT), which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/charmbracelet/crush?style=flat-square&label=%E2%AD%90)
- [Goose](https://github.com/aaif-goose/goose) - A general-purpose AI agent that runs on your machine, including for code, research, writing and automation. The current official repository is aaif-goose/goose (the block/goose path redirects there). Also listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/aaif-goose/goose?style=flat-square&label=%E2%AD%90)
- [Kilo Code](https://github.com/Kilo-Org/kilocode) - An open-source AI coding agent for VS Code, JetBrains and the CLI. The README says the main branch is not accepting new features and that new feature pull requests must target the v2 branch. The Kilo CLI is a fork of OpenCode. ![Stars](https://img.shields.io/github/stars/Kilo-Org/kilocode?style=flat-square&label=%E2%AD%90)
- [Mistral Vibe](https://github.com/mistralai/mistral-vibe) - An open-source coding agent for the terminal from Mistral: it reads your code, edits files and runs commands, asking before it does anything risky. Apache-2.0. Use is subject to Mistral's privacy policy; telemetry can be turned off in the config file. ![Stars](https://img.shields.io/github/stars/mistralai/mistral-vibe?style=flat-square&label=%E2%AD%90)
- [OpenCode](https://github.com/anomalyco/opencode) - An open-source coding agent. The repository was previously published as sst/opencode. Also listed in Awesome Craft Agents and Awesome Craft GitHub. ![Stars](https://img.shields.io/github/stars/anomalyco/opencode?style=flat-square&label=%E2%AD%90)
- [Qwen Code](https://github.com/QwenLM/qwen-code) - An open-source AI coding agent for the terminal, editor, desktop, browser and chat. ![Stars](https://img.shields.io/github/stars/QwenLM/qwen-code?style=flat-square&label=%E2%AD%90)
- [Roo Code](https://github.com/RooCodeInc/Roo-Code) - An editor coding agent. The README says the Roo Code extension was shut down on 15 May, points to ZooCode as a community fork, and notes that Roo Code originated from Cline. The repository has been archived. This snapshot last saw a push on 2026-05-15. ![Stars](https://img.shields.io/github/stars/RooCodeInc/Roo-Code?style=flat-square&label=%E2%AD%90)

## App and UI generators

Tools that generate applications or user interfaces from a prompt, a screenshot or a design. OpenHands is also listed in Awesome Craft Agents.

- [bolt.diy](https://github.com/stackblitz-labs/bolt.diy) - An open-source AI developer workspace for building full-stack web applications in the browser with a model provider of your choice. The GitHub repository is marked as a fork. The project is MIT-licensed; the README notes that it uses the WebContainers API, which has specific commercial licensing terms for enterprise deployment. ![Stars](https://img.shields.io/github/stars/stackblitz-labs/bolt.diy?style=flat-square&label=%E2%AD%90)
- [Dyad](https://github.com/dyad-sh/dyad) - A local, open-source AI app builder that runs on your machine. Content outside src/pro/ is Apache 2.0; content under src/pro/ uses the Functional Source License 1.1 with a later Apache-2.0 conversion, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/dyad-sh/dyad?style=flat-square&label=%E2%AD%90)
- [gpt-engineer](https://github.com/AntonOsika/gpt-engineer) - A CLI platform for experimenting with code generation. The repository has been archived. The gpt-engineer-org/gpt-engineer URL redirects here. This snapshot last saw a push on 2024-11-17. ![Stars](https://img.shields.io/github/stars/AntonOsika/gpt-engineer?style=flat-square&label=%E2%AD%90)
- [Onlook](https://github.com/onlook-dev/onlook) - A free, local-first editor where designers craft experiences in code. The source code is distributed under Apache 2.0. ![Stars](https://img.shields.io/github/stars/onlook-dev/onlook?style=flat-square&label=%E2%AD%90)
- [Open Lovable](https://github.com/firecrawl/open-lovable) - An example app by the Firecrawl team for chatting with an AI to build React apps. A Firecrawl API key and an LLM provider key are required, plus a Vercel or E2B sandbox. ![Stars](https://img.shields.io/github/stars/firecrawl/open-lovable?style=flat-square&label=%E2%AD%90)
- [OpenHands](https://github.com/OpenHands/OpenHands) - A self-hosted developer control center for coding agents and automations, able to run OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode or any ACP-compatible agent. Also listed in Awesome Craft Agents. ![Stars](https://img.shields.io/github/stars/OpenHands/OpenHands?style=flat-square&label=%E2%AD%90)
- [OpenUI](https://github.com/wandb/openui) - A tool that lets you describe a UI and see it rendered live, and convert the result to React, Svelte or Web Components. The README says the repository is no longer maintained and invites forks. This snapshot last saw a push on 2026-06-30. ![Stars](https://img.shields.io/github/stars/wandb/openui?style=flat-square&label=%E2%AD%90)
- [Screenshot to Code](https://github.com/abi/screenshot-to-code) - Converts screenshots, mockups, Figma designs and screen recordings into functional code using AI. ![Stars](https://img.shields.io/github/stars/abi/screenshot-to-code?style=flat-square&label=%E2%AD%90)

## IDE autocomplete and assistants

Editor plugins and self-hosted assistants for inline completion and chat. Continue and Tabby are also listed in Awesome Craft GitHub, and Continue is also listed in Awesome Craft Agents. AI Engineer Coach, a Visual Studio Code extension that reviews local AI coding-session logs and also runs as a canvas in the GitHub Copilot app, is listed in Awesome Craft Copilot.

- [Avante.nvim](https://github.com/avante-corp/avante.nvim) - A Neovim plugin designed to emulate the behaviour of the Cursor AI IDE, with AI-driven suggestions that can be applied to source files. The repository was previously published as yetone/avante.nvim. Also listed in Awesome Craft GitHub. ![Stars](https://img.shields.io/github/stars/avante-corp/avante.nvim?style=flat-square&label=%E2%AD%90)
- [Continue](https://github.com/continuedev/continue) - A coding agent available as a CLI, a Visual Studio Code extension and a JetBrains plugin. The README says the continuedev/continue repository is no longer actively maintained and is read-only, and that a final 2.0.0 release was published. Also listed in Awesome Craft Agents and Awesome Craft GitHub. This snapshot last saw a push on 2026-07-21. ![Stars](https://img.shields.io/github/stars/continuedev/continue?style=flat-square&label=%E2%AD%90)
- [Tabby](https://github.com/TabbyML/tabby) - A self-hosted AI coding assistant presented as an open-source, on-premises alternative to GitHub Copilot, with a self-contained setup and an OpenAPI interface. GitHub reports no standard SPDX licence; content outside the ee/ directory is Apache 2.0, and content under ee/ has a separate licence. Also listed in Awesome Craft GitHub. This snapshot last saw a push on 2026-06-30. ![Stars](https://img.shields.io/github/stars/TabbyML/tabby?style=flat-square&label=%E2%AD%90)
- [Twinny](https://github.com/twinnydotdev/twinny) - An AI coding assistant for Visual Studio Code that can stay inside your network, with code completion, inline edits, chat and code review on a model server you choose. The repository was previously published as rjmacarthy/twinny. ![Stars](https://img.shields.io/github/stars/twinnydotdev/twinny?style=flat-square&label=%E2%AD%90)

## Code review, tests and docs

Agents and CLIs that review pull requests, generate tests to raise coverage, or draft project README files.

- [PR-Agent](https://github.com/The-PR-Agent/pr-agent) - An open-source, AI-powered code review agent. The README describes it as a community-maintained legacy project of Qodo, distinct from Qodo's primary product. The Codium-ai/pr-agent and qodo-ai/pr-agent URLs redirect here. ![Stars](https://img.shields.io/github/stars/The-PR-Agent/pr-agent?style=flat-square&label=%E2%AD%90)
- [Qodo Cover](https://github.com/qodo-ai/qodo-cover) - A tool that automatically generates tests to extend code coverage, and can run in a GitHub CI workflow or locally as a CLI. The repository licence is AGPL-3.0. The Codium-ai/cover-agent URL redirects here. This snapshot last saw a push on 2025-06-24. ![Stars](https://img.shields.io/github/stars/qodo-ai/qodo-cover?style=flat-square&label=%E2%AD%90)
- [ReadmeAI](https://github.com/eli64s/readme-ai) - A developer tool that automatically generates README files from a repository URL or path, using hosted APIs or local models. This snapshot last saw a push on 2026-08-19. ![Stars](https://img.shields.io/github/stars/eli64s/readme-ai?style=flat-square&label=%E2%AD%90)

## Local serving for code models

Widely used local and self-hosted inference engines that can serve code models. These projects are general LLM servers, not code-specific, and are listed here only as a short pointer; the fuller entries are in Awesome Craft AI, and some also appear in Awesome Craft DeepSeek.

- [llama.cpp](https://github.com/ggml-org/llama.cpp) - An inference engine that aims to run large language models with minimal setup on a wide range of hardware, locally and in the cloud. Also listed in Awesome Craft AI and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/ggml-org/llama.cpp?style=flat-square&label=%E2%AD%90)
- [Ollama](https://github.com/ollama/ollama) - A tool for running open models locally or in the cloud. Also listed in Awesome Craft AI. ![Stars](https://img.shields.io/github/stars/ollama/ollama?style=flat-square&label=%E2%AD%90)
- [SGLang](https://github.com/sgl-project/sglang) - An open-source inference framework for large language, vision-language and diffusion models. Also listed in Awesome Craft AI and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/sgl-project/sglang?style=flat-square&label=%E2%AD%90)
- [vLLM](https://github.com/vllm-project/vllm) - A fast library for LLM inference and serving. Also listed in Awesome Craft AI and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/vllm-project/vllm?style=flat-square&label=%E2%AD%90)

## Benchmarks

Public benchmarks and evaluation harnesses for code generation and software-engineering agents. HumanEval's README says it is unmaintained; BigCodeBench has been archived.

- [BigCode Evaluation Harness](https://github.com/bigcode-project/bigcode-evaluation-harness) - A framework for evaluating code generation models, inspired by EleutherAI's lm-evaluation-harness. This snapshot last saw a push on 2025-07-22. Stale: last push 2025-07-22, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/bigcode-project/bigcode-evaluation-harness?style=flat-square&label=%E2%AD%90)
- [BigCodeBench](https://github.com/bigcode-project/bigcodebench) - A benchmark for solving practical, challenging tasks via code, designed for HumanEval-like function-level code generation in a more realistic setting. The repository has been archived. This snapshot last saw a push on 2025-10-15. ![Stars](https://img.shields.io/github/stars/bigcode-project/bigcodebench?style=flat-square&label=%E2%AD%90)
- [EvalPlus](https://github.com/evalplus/evalplus) - A rigorous evaluation framework for language models for code, including expanded test suites such as HumanEval+. Stale: last push 2025-10-02, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/evalplus/evalplus?style=flat-square&label=%E2%AD%90)
- [HumanEval](https://github.com/openai/human-eval) - An evaluation harness for the HumanEval problem-solving dataset described in the paper Evaluating Large Language Models Trained on Code. The README says the repository is deprecated and unmaintained, is provided for historical reference, and that generated code should only be run in a robust security sandbox. ![Stars](https://img.shields.io/github/stars/openai/human-eval?style=flat-square&label=%E2%AD%90)
- [LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench) - Official repository for LiveCodeBench, a holistic and contamination-free evaluation of large language models for code. This snapshot last saw a push on 2025-07-16. Stale: last push 2025-07-16, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/LiveCodeBench/LiveCodeBench?style=flat-square&label=%E2%AD%90)
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) - An agent that lets a language model of your choice use tools to fix issues in real GitHub repositories. The README says most current development is on mini-swe-agent, which has superseded SWE-agent, and recommends mini-SWE-agent going forward. The princeton-nlp/SWE-agent URL redirects here. This snapshot last saw a push on 2026-07-16. ![Stars](https://img.shields.io/github/stars/SWE-agent/SWE-agent?style=flat-square&label=%E2%AD%90)
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) - A benchmark for evaluating large language models on real-world software issues collected from GitHub. The princeton-nlp/SWE-bench URL redirects here. ![Stars](https://img.shields.io/github/stars/SWE-bench/SWE-bench?style=flat-square&label=%E2%AD%90)
- [Terminal-Bench](https://github.com/harbor-framework/terminal-bench-1) - A benchmark for testing AI agents in real terminal environments, from compiling code to setting up servers. The repository is published as harbor-framework/terminal-bench-1; the laude-institute/terminal-bench URL redirects here. This snapshot last saw a push on 2026-07-11. ![Stars](https://img.shields.io/github/stars/harbor-framework/terminal-bench-1?style=flat-square&label=%E2%AD%90)

## Prompts and rules

Collections of custom instructions, agent files and editor rules for code-generation tools. Awesome Copilot is also listed in Awesome Craft GitHub.

- [AGENTS.md](https://github.com/agentsmd/agents.md) - A simple, open format for guiding coding agents: a dedicated, predictable place in a repository to provide context and instructions. The repository was previously published under the OpenAI organisation. ![Stars](https://img.shields.io/github/stars/agentsmd/agents.md?style=flat-square&label=%E2%AD%90)
- [Awesome Copilot](https://github.com/github/awesome-copilot) - A community-created collection of custom agents, instructions, skills, hooks, workflows and plugins for GitHub Copilot. Also listed in Awesome Craft GitHub. ![Stars](https://img.shields.io/github/stars/github/awesome-copilot?style=flat-square&label=%E2%AD%90)
- [Awesome Cursor Rules](https://github.com/PatrickJS/awesome-cursorrules) - A collection of Cursor Project Rules: Markdown-based configuration files that give the Cursor editor project-specific guidance and reusable coding standards. This snapshot last saw a push on 2026-05-30. ![Stars](https://img.shields.io/github/stars/PatrickJS/awesome-cursorrules?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-CodeGen&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-CodeGen&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
