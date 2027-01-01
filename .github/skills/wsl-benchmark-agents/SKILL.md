---
name: wsl-benchmark-agents
description: Use when editing, reviewing, or verifying the Python WSL benchmark-agent orchestration consumer, its tests, or its upstream snapshot in this repository.
---

# WSL Benchmark Agents Consumer

Use this skill for changes in `photon-atom-bot/wsl-benchmark-agents`. The README describes this repository as an asynchronous Python orchestration consumer for smoke and unit tests of task lifecycle/status with a simulated agent; its unit-test job is intended to run without Ollama, Qdrant, or Redis. Do not generalize this scope into claims about production agents, real quantum or photonic execution, or external-service availability.

## Workflow

1. Read `README.md` and, when provenance or copied-source boundaries matter, `SOURCE.md` and the relevant license notices. Use the top-level layout to locate the requested area before opening files.
2. Identify whether the task concerns the consumer/tests or `upstream/WSL/benchmark/Agents/`. The README describes the latter as a versioned snapshot, not a demonstrated live GitHub dependency. Do not invent a dependency edge, interface, workflow path, or behavior; check repository evidence before relying on one.
3. Make the smallest change that addresses the request. Preserve the distinction between simulated-agent lifecycle/status testing and any broader benchmark, production, or hardware claims.
4. Choose verification to match the requested scope:
   - For syntax-only changes or requests, use syntax/static checks only on the affected files. Do not present those checks as runtime, integration, benchmark, or hardware validation.
   - For a behavior change that warrants tests, prefer the README-documented unit command, `python -m unittest discover -s tests -v`, only when appropriate dependencies are available and running it is authorized. The README states these unit tests do not access external services; do not extend that statement to undocumented tests or other commands.
   - For benchmark/performance work, first clarify the requested scope and avoid expensive, long-running, or hardware-affecting workloads unless explicitly asked. Do not infer that a test suite or benchmark measures real-agent or photonic/quantum performance.
5. Report the files changed, the exact checks actually run and their outcomes, and any limitations. Separate repository documentation from observed verification; if no test was run, say so. Never imply runtime, external-service, production-readiness, or hardware validation without direct evidence.
