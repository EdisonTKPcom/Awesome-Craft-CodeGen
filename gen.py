#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-17"
ACTIVE_SINCE = "2026-10-18"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video tools, including editors, code-based video such as Remotion, FFmpeg, subtitles and screen recording.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft CodeGen"
SLUG = "Awesome-Craft-CodeGen"
TAGLINE = "A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections."
SVG = "craft-codegen.svg"
SVG_ALT = "Pixel-art workshop with a code-editor crate, a token-to-code pipeline and a test board on a workbench, labelled CRAFT CODEGEN"
LEAD = (
    "Open-source tools can now cover a large part of a code-generation workflow: open code models, "
    "DeepSeek models and kernels, coding agent harnesses and CLIs, app and UI generators, IDE assistants, "
    "review and test generators, local serving engines, benchmarks, and prompt or rule collections. "
    "Official DeepSeek repositories are also listed in Awesome Craft DeepSeek. Several coding agents and "
    "harnesses are also listed in Awesome Craft Agents, and some Copilot alternatives are also listed in "
    "Awesome Craft GitHub. General inference servers are listed in Awesome Craft AI. Microsoft 365 Copilot "
    "tools are listed in Awesome Craft Copilot, not here. This list is about agent harnesses that run models "
    "against a codebase, not the Harness CI/CD company. Codestral is a Mistral code model; there is no "
    "dedicated official GitHub repository for it in this snapshot, so it has no entry of its own — check the "
    "licence published with the weights before use. Every GitHub entry below was checked on 2026-11-17. "
    "Check each project's code licence and, separately, the licence of any model weights you download. "
    "Some model weights use a custom Model License, the Llama community licence or other non-OSI terms; "
    "some clients use the Functional Source License or split open-core licences; those cases, and archived "
    "or unmaintained projects, are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence, and the licence of any model weights, before you use a code-generation tool "
    "or download a checkpoint. GitHub Copilot clients, which may use GitHub's terms rather than an OSI licence, "
    "are listed in Awesome Craft GitHub."
)
C = [
    ("Open code models", "", [
        (
            "Code Llama",
            "meta-llama/codellama",
            "A family of large language models for code based on Llama 2, with foundation, Python and instruction-following variants. The repository has been archived. The licence file points to the Llama licence rather than an OSI licence; check those terms before use. This snapshot last saw a push on 2024-05-21.",
        ),
        (
            "CodeGeeX4",
            "zai-org/CodeGeeX4",
            "Open-source multilingual code generation model in the CodeGeeX4 series, continually trained on GLM-4-9B. The code in the repository is Apache-2.0; the README says the model weights use a separate Model License, that CodeGeeX4-9B weights are open for academic research, and that commercial use requires a registration form. The repository was previously published as THUDM/CodeGeeX4. This snapshot last saw a push on 2024-08-25.",
        ),
        (
            "Granite Code Models",
            "ibm-granite/granite-code-models",
            "Decoder-only code models from IBM for code generative tasks, trained with code written in 116 programming languages. The README says the models are distributed under Apache 2.0. The repository has been archived. This snapshot last saw a push on 2024-11-13.",
        ),
        (
            "OpenCoder",
            "OpenCoder-LLM/OpenCoder-LLM",
            "An open cookbook for code large language models, with model, dataset and paper resources. The repository licence is MIT. This snapshot last saw a push on 2024-12-08.",
        ),
        (
            "Qwen3-Coder",
            "QwenLM/Qwen3-Coder",
            "Official repository for Qwen3-Coder, Qwen's agentic code model family, including Qwen3-Coder-480B-A35B-Instruct, Qwen3-Coder-30B-A3B-Instruct and Qwen3-Coder-Next. The Qwen2.5-Coder and CodeQwen1.5 repository URLs now redirect here. GitHub reports no standard SPDX licence and no licence file was found in the repository root; check the licence of any model weights you download. This snapshot last saw a push on 2026-03-24.",
        ),
        (
            "Seed-Coder",
            "ByteDance-Seed/Seed-Coder",
            "A family of open-source code LLMs comprising base, instruct and reasoning models of 8B size, previously known as Doubao-Coder. The project is licensed under MIT. This snapshot last saw a push on 2025-06-06.",
        ),
        (
            "StarCoder2",
            "bigcode-project/starcoder2",
            "A family of code generation models (3B, 7B and 15B), trained on 600+ programming languages from The Stack v2 and some natural language text. The README says the models are intended for code completion and are not instruction models. The repository licence is Apache-2.0; check the licence of any model weights you download. This snapshot last saw a push on 2024-03-06.",
        ),
    ]),
    ("DeepSeek models and tooling", "", [
        (
            "3FS",
            "deepseek-ai/3FS",
            "The Fire-Flyer File System, a high-performance distributed file system from DeepSeek aimed at AI training and inference workloads. Also listed in Awesome Craft DeepSeek.",
        ),
        (
            "DeepEP",
            "deepseek-ai/DeepEP",
            "A high-performance communication library from DeepSeek that provides expert-parallel all-to-all GPU kernels for MoE dispatch and combine. Also listed in Awesome Craft DeepSeek.",
        ),
        (
            "DeepGEMM",
            "deepseek-ai/DeepGEMM",
            "A high-performance tensor-core kernel library from DeepSeek that brings together GEMM and related primitives used in modern large language models. Also listed in Awesome Craft DeepSeek.",
        ),
        (
            "DeepSeek Harness",
            "deepseek-ai/deepseek-harness",
            "The official DeepSeek agent harness (dsh), built on an everything-is-a-plugin architecture. The project is MIT-licensed and describes itself as a developer preview with compatibility-breaking changes. Review the safety notice in the repository before running it. Also listed in Awesome Craft DeepSeek.",
        ),
        (
            "DeepSeek-Coder",
            "deepseek-ai/DeepSeek-Coder",
            "Official code and resources for DeepSeek Coder models. The README says this code repository is licensed under the MIT License, that use of the models is subject to the Model License, and that DeepSeek Coder supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-11-11.",
        ),
        (
            "DeepSeek-Coder-V2",
            "deepseek-ai/DeepSeek-Coder-V2",
            "An open-source mixture-of-experts code language model further pre-trained from an intermediate checkpoint of DeepSeek-V2. The README says the code repository is licensed under the MIT License, that use of the Base and Instruct models is subject to the Model License, and that the series supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-11-11.",
        ),
        (
            "DeepSeek-R1",
            "deepseek-ai/DeepSeek-R1",
            "Official repository for the DeepSeek-R1 and DeepSeek-R1-Zero reasoning models. The README says the code repository and the model weights are licensed under the MIT License. Distilled variants derived from Qwen-2.5 or Llama 3 remain under those original licences. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-04-09.",
        ),
        (
            "DeepSeek-V3",
            "deepseek-ai/DeepSeek-V3",
            "Official repository for DeepSeek-V3, a mixture-of-experts language model. The README says the code repository is licensed under the MIT License, that use of the Base and Chat models is subject to the Model License, and that the series supports commercial use. Also listed in Awesome Craft DeepSeek. This snapshot last saw a push on 2025-08-28.",
        ),
        (
            "FlashMLA",
            "deepseek-ai/FlashMLA",
            "DeepSeek's library of optimized attention kernels for inference. The README notes a 30 September 2026 release that removed support for earlier models, including DeepSeek V3, and changed the KV-cache format. Also listed in Awesome Craft DeepSeek.",
        ),
    ]),
    ("Coding harnesses", "", [
        (
            "Aider",
            "Aider-AI/aider",
            "A command-line tool that lets you pair program with LLMs to start a new project or build on an existing codebase. Also listed in Awesome Craft Agents and Awesome Craft GitHub. This snapshot last saw a push on 2026-05-22.",
        ),
        (
            "Cline",
            "cline/cline",
            "An open-source coding agent for the IDE, terminal and desktop. Also listed in Awesome Craft Agents.",
        ),
        (
            "Codex CLI",
            "openai/codex",
            "A coding agent from OpenAI that runs locally on your computer. Also listed in Awesome Craft Agents. Confirm any model-service terms before use.",
        ),
        (
            "Crush",
            "charmbracelet/crush",
            "A coding agent for the terminal that wires your tools, code and workflows into the LLM of your choice. GitHub reports no standard SPDX licence; the licence file is the Functional Source License 1.1 with a later MIT conversion (FSL-1.1-MIT), which is not an OSI licence.",
        ),
        (
            "Goose",
            "aaif-goose/goose",
            "A general-purpose AI agent that runs on your machine, including for code, research, writing and automation. The current official repository is aaif-goose/goose (the block/goose path redirects there). Also listed in Awesome Craft Agents.",
        ),
        (
            "Kilo Code",
            "Kilo-Org/kilocode",
            "An open-source AI coding agent for VS Code, JetBrains and the CLI. The README says the main branch is not accepting new features and that new feature pull requests must target the v2 branch. The Kilo CLI is a fork of OpenCode.",
        ),
        (
            "Mistral Vibe",
            "mistralai/mistral-vibe",
            "An open-source coding agent for the terminal from Mistral: it reads your code, edits files and runs commands, asking before it does anything risky. Apache-2.0. Use is subject to Mistral's privacy policy; telemetry can be turned off in the config file.",
        ),
        (
            "OpenCode",
            "anomalyco/opencode",
            "An open-source coding agent. The repository was previously published as sst/opencode. Also listed in Awesome Craft Agents and Awesome Craft GitHub.",
        ),
        (
            "Qwen Code",
            "QwenLM/qwen-code",
            "An open-source AI coding agent for the terminal, editor, desktop, browser and chat.",
        ),
        (
            "Roo Code",
            "RooCodeInc/Roo-Code",
            "An editor coding agent. The README says the Roo Code extension was shut down on 15 May, points to ZooCode as a community fork, and notes that Roo Code originated from Cline. The repository has been archived. This snapshot last saw a push on 2026-05-15.",
        ),
    ]),
    ("App and UI generators", "", [
        (
            "bolt.diy",
            "stackblitz-labs/bolt.diy",
            "An open-source AI developer workspace for building full-stack web applications in the browser with a model provider of your choice. The GitHub repository is marked as a fork. The project is MIT-licensed; the README notes that it uses the WebContainers API, which has specific commercial licensing terms for enterprise deployment.",
        ),
        (
            "Dyad",
            "dyad-sh/dyad",
            "A local, open-source AI app builder that runs on your machine. Content outside src/pro/ is Apache 2.0; content under src/pro/ uses the Functional Source License 1.1 with a later Apache-2.0 conversion, which is not an OSI licence.",
        ),
        (
            "gpt-engineer",
            "AntonOsika/gpt-engineer",
            "A CLI platform for experimenting with code generation. The repository has been archived. The gpt-engineer-org/gpt-engineer URL redirects here. This snapshot last saw a push on 2024-11-17.",
        ),
        (
            "Onlook",
            "onlook-dev/onlook",
            "A free, local-first editor where designers craft experiences in code. The source code is distributed under Apache 2.0.",
        ),
        (
            "Open Lovable",
            "firecrawl/open-lovable",
            "An example app by the Firecrawl team for chatting with an AI to build React apps. A Firecrawl API key and an LLM provider key are required, plus a Vercel or E2B sandbox.",
        ),
        (
            "OpenHands",
            "OpenHands/OpenHands",
            "A self-hosted developer control center for coding agents and automations, able to run OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode or any ACP-compatible agent. Also listed in Awesome Craft Agents.",
        ),
        (
            "OpenUI",
            "wandb/openui",
            "A tool that lets you describe a UI and see it rendered live, and convert the result to React, Svelte or Web Components. The README says the repository is no longer maintained and invites forks. This snapshot last saw a push on 2026-06-30.",
        ),
        (
            "Screenshot to Code",
            "abi/screenshot-to-code",
            "Converts screenshots, mockups, Figma designs and screen recordings into functional code using AI.",
        ),
    ]),
    ("IDE autocomplete and assistants", "", [
        (
            "Avante.nvim",
            "avante-corp/avante.nvim",
            "A Neovim plugin designed to emulate the behaviour of the Cursor AI IDE, with AI-driven suggestions that can be applied to source files. The repository was previously published as yetone/avante.nvim. Also listed in Awesome Craft GitHub.",
        ),
        (
            "Continue",
            "continuedev/continue",
            "A coding agent available as a CLI, a Visual Studio Code extension and a JetBrains plugin. The README says the continuedev/continue repository is no longer actively maintained and is read-only, and that a final 2.0.0 release was published. Also listed in Awesome Craft Agents and Awesome Craft GitHub. This snapshot last saw a push on 2026-07-21.",
        ),
        (
            "Tabby",
            "TabbyML/tabby",
            "A self-hosted AI coding assistant presented as an open-source, on-premises alternative to GitHub Copilot, with a self-contained setup and an OpenAPI interface. GitHub reports no standard SPDX licence; content outside the ee/ directory is Apache 2.0, and content under ee/ has a separate licence. Also listed in Awesome Craft GitHub. This snapshot last saw a push on 2026-06-30.",
        ),
        (
            "Twinny",
            "twinnydotdev/twinny",
            "An AI coding assistant for Visual Studio Code that can stay inside your network, with code completion, inline edits, chat and code review on a model server you choose. The repository was previously published as rjmacarthy/twinny.",
        ),
    ]),
    ("Code review, tests and docs", "", [
        (
            "PR-Agent",
            "The-PR-Agent/pr-agent",
            "An open-source, AI-powered code review agent. The README describes it as a community-maintained legacy project of Qodo, distinct from Qodo's primary product. The Codium-ai/pr-agent and qodo-ai/pr-agent URLs redirect here.",
        ),
        (
            "Qodo Cover",
            "qodo-ai/qodo-cover",
            "A tool that automatically generates tests to extend code coverage, and can run in a GitHub CI workflow or locally as a CLI. The repository licence is AGPL-3.0. The Codium-ai/cover-agent URL redirects here. This snapshot last saw a push on 2025-06-24.",
        ),
        (
            "ReadmeAI",
            "eli64s/readme-ai",
            "A developer tool that automatically generates README files from a repository URL or path, using hosted APIs or local models. This snapshot last saw a push on 2026-08-19.",
        ),
    ]),
    ("Local serving for code models", "", [
        (
            "llama.cpp",
            "ggml-org/llama.cpp",
            "An inference engine that aims to run large language models with minimal setup on a wide range of hardware, locally and in the cloud. Also listed in Awesome Craft AI and Awesome Craft DeepSeek.",
        ),
        (
            "Ollama",
            "ollama/ollama",
            "A tool for running open models locally or in the cloud. Also listed in Awesome Craft AI.",
        ),
        (
            "SGLang",
            "sgl-project/sglang",
            "An open-source inference framework for large language, vision-language and diffusion models. Also listed in Awesome Craft AI and Awesome Craft DeepSeek.",
        ),
        (
            "vLLM",
            "vllm-project/vllm",
            "A fast library for LLM inference and serving. Also listed in Awesome Craft AI and Awesome Craft DeepSeek.",
        ),
    ]),
    ("Benchmarks", "", [
        (
            "BigCode Evaluation Harness",
            "bigcode-project/bigcode-evaluation-harness",
            "A framework for evaluating code generation models, inspired by EleutherAI's lm-evaluation-harness. This snapshot last saw a push on 2025-07-22.",
        ),
        (
            "BigCodeBench",
            "bigcode-project/bigcodebench",
            "A benchmark for solving practical, challenging tasks via code, designed for HumanEval-like function-level code generation in a more realistic setting. The repository has been archived. This snapshot last saw a push on 2025-10-15.",
        ),
        (
            "EvalPlus",
            "evalplus/evalplus",
            "A rigorous evaluation framework for language models for code, including expanded test suites such as HumanEval+.",
        ),
        (
            "HumanEval",
            "openai/human-eval",
            "An evaluation harness for the HumanEval problem-solving dataset described in the paper Evaluating Large Language Models Trained on Code. The README says the repository is deprecated and unmaintained, is provided for historical reference, and that generated code should only be run in a robust security sandbox.",
        ),
        (
            "LiveCodeBench",
            "LiveCodeBench/LiveCodeBench",
            "Official repository for LiveCodeBench, a holistic and contamination-free evaluation of large language models for code. This snapshot last saw a push on 2025-07-16.",
        ),
        (
            "SWE-agent",
            "SWE-agent/SWE-agent",
            "An agent that lets a language model of your choice use tools to fix issues in real GitHub repositories. The README says most current development is on mini-swe-agent, which has superseded SWE-agent, and recommends mini-SWE-agent going forward. The princeton-nlp/SWE-agent URL redirects here. This snapshot last saw a push on 2026-07-16.",
        ),
        (
            "SWE-bench",
            "SWE-bench/SWE-bench",
            "A benchmark for evaluating large language models on real-world software issues collected from GitHub. The princeton-nlp/SWE-bench URL redirects here.",
        ),
        (
            "Terminal-Bench",
            "harbor-framework/terminal-bench-1",
            "A benchmark for testing AI agents in real terminal environments, from compiling code to setting up servers. The repository is published as harbor-framework/terminal-bench-1; the laude-institute/terminal-bench URL redirects here. This snapshot last saw a push on 2026-07-11.",
        ),
    ]),
    ("Prompts and rules", "", [
        (
            "AGENTS.md",
            "agentsmd/agents.md",
            "A simple, open format for guiding coding agents: a dedicated, predictable place in a repository to provide context and instructions. The repository was previously published under the OpenAI organisation.",
        ),
        (
            "Awesome Copilot",
            "github/awesome-copilot",
            "A community-created collection of custom agents, instructions, skills, hooks, workflows and plugins for GitHub Copilot. Also listed in Awesome Craft GitHub.",
        ),
        (
            "Awesome Cursor Rules",
            "PatrickJS/awesome-cursorrules",
            "A collection of Cursor Project Rules: Markdown-based configuration files that give the Cursor editor project-specific guidance and reusable coding standards. This snapshot last saw a push on 2026-05-30.",
        ),
    ]),
]
INTRO = {
    "Open code models": "Official repositories for open code-generation models. A repository licence often covers the code only; model weights can use a different licence, including a custom Model License or the Llama community licence. Codestral has no dedicated official GitHub repository in this snapshot; check the licence published with the weights before use.\n",
    "DeepSeek models and tooling": "Official DeepSeek model repositories, the official DeepSeek Harness, and supporting kernels and storage. These projects are also listed in Awesome Craft DeepSeek. Several model READMEs distinguish a MIT code licence from a separate Model License; DeepSeek-R1 states that both the code and the weights are MIT, while its distilled variants keep their original Qwen or Llama licences.\n",
    "Coding harnesses": "Open-source agent harnesses and CLIs that can run a model of your choice, DeepSeek included, against a local codebase. This means the agent-harness sense, not the Harness CI/CD company. Several of these tools are also listed in Awesome Craft Agents or Awesome Craft GitHub; those entries are kept short and cross-referenced.\n",
    "App and UI generators": "Tools that generate applications or user interfaces from a prompt, a screenshot or a design. OpenHands is also listed in Awesome Craft Agents.\n",
    "IDE autocomplete and assistants": "Editor plugins and self-hosted assistants for inline completion and chat. Continue and Tabby are also listed in Awesome Craft GitHub, and Continue is also listed in Awesome Craft Agents. AI Engineer Coach, a Visual Studio Code extension that reviews local AI coding-session logs and also runs as a canvas in the GitHub Copilot app, is listed in Awesome Craft Copilot.\n",
    "Code review, tests and docs": "Agents and CLIs that review pull requests, generate tests to raise coverage, or draft project README files.\n",
    "Local serving for code models": "Widely used local and self-hosted inference engines that can serve code models. These projects are general LLM servers, not code-specific, and are listed here only as a short pointer; the fuller entries are in Awesome Craft AI, and some also appear in Awesome Craft DeepSeek.\n",
    "Benchmarks": "Public benchmarks and evaluation harnesses for code generation and software-engineering agents. HumanEval's README says it is unmaintained; BigCodeBench has been archived.\n",
    "Prompts and rules": "Collections of custom instructions, agent files and editor rules for code-generation tools. Awesome Copilot is also listed in Awesome Craft GitHub.\n",
}
CATS = []
for n, _, _ in C:
    if n not in CATS:
        CATS.append(n)
RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
