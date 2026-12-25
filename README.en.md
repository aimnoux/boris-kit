<div align="center">

![Boris Kit](assets/boris-kit.svg)

**12 practices from the creator of Claude Code, adapted to your coding agent**

[![Setup via chat](https://img.shields.io/badge/setup-via_chat-ff956e?style=flat-square)](#start)
[![4 skills](https://img.shields.io/badge/skills-4-ffda75?style=flat-square)](#skills)
[![Markdown](https://img.shields.io/badge/core-Markdown-89c4ff?style=flat-square)](INSTALL.md#english)

[Русский](README.md) · **English**

[Quick start](#start) · [Skills](#skills) · [All 12 practices](#practices) · [FAQ](#faq)

</div>

**Boris Kit** gives your agent a way to remember how the project works, what counts as done and how to verify it. The agent reads your project, proposes the smallest useful changes and saves approved instructions alongside the code.

Designed for Claude Code, Codex, Pi, DSH and other agents that can read GitHub and edit project files. The kit is plain Markdown. It requires no Python runtime, plugin or separate installer.

<a id="start"></a>

## Quick start

Open your project folder in your agent. Copy **one complete message, including the link**. You can leave the terminal work to the agent.

### Start from scratch

```text
https://github.com/aimnoux/boris-kit
Read INSTALL.md (English section) from the linked repository. Set up Boris Kit here.
Ask what I want to build. Help me choose a stack if I haven't picked one.
Propose the smallest working project and a first check.
Wait for my approval. Then create the project and show the result of the check.
```

### Use an existing project

```text
https://github.com/aimnoux/boris-kit
Read INSTALL.md (English section) from the linked repository. Adapt Boris Kit to my project.
Inspect the code, instructions and checks. Preserve my rules and unfinished edits.
Show me what's missing and wait for approval before writing.
Apply the agreed changes, verify the result and explain how to undo your edits.
```

> [!TIP]
> If you already know what you want to build, add it to the prompt. The agent can then ask just for the missing decisions.

<a id="example"></a>

## What stays in your project

If you already have instructions, the agent will suggest targeted additions. Multiple agents can share one source of project decisions. If your client doesn't load instructions automatically, the agent will give you a sentence to start future sessions.

Try this first task after setup.

```text
Check the main flow and an edge case in a test environment without editing the code.
Show what you expected, what happened and how I can repeat the check.
```

A good setup lets the agent find the entry point, identify the success criterion and show an observed result. If it can't run a check, it should explain why and give you a manual alternative.

<a id="skills"></a>

## Four skills

Describe the task in your own words. The agent can use native skills or follow the same guidance from your project instructions.

| Task | What the agent does |
| --- | --- |
| [Verify behavior](skills/verify.md#english) | Exercises a real user flow and a boundary case |
| [Review a change](skills/review.md#english) | Finds issues, shows evidence and follows fixes through verification when asked |
| [Improve performance](skills/optimize.md#english) | Identifies a bottleneck and compares measurements under the same conditions |
| [Explain a system](skills/explain.md#english) | Traces the source through a diagram, interactive example or video |

<a id="practices"></a>

## All 12 practices

The numbers follow [Boris Cherny’s thread](https://x.com/bcherny/status/2135821781680509089). Available features depend on the agent and its tools.

| # | Practice | Guide |
| --- | --- | --- |
| 1 | Coordinate related work in Projects or via Tag and delegate independent tasks | [Coordination](practices/planning.md#english) · [Environment](practices/environment.md#english) |
| 2 | Move long-running work to the cloud | [Environment](practices/environment.md#english) |
| 3 | Reduce repetitive approvals with Auto Mode | [Autonomy](practices/environment.md#english) |
| 4 | Give the agent a way to check its own work | [Verification](skills/verify.md#english) |
| 5 | Schedule useful recurring tasks | [Routines](practices/routines.md#english) |
| 6 | Specify the desired outcome | [Planning](practices/planning.md#english) |
| 7 | Supply missing context through tools and MCP | [Context](practices/context.md#english) |
| 8 | Keep principles and threat models close to the code | [Product](principles/PRODUCT.md#english) · [Design](principles/DESIGN.md#english) · [Security](principles/SECURITY.md#english) |
| 9 | Automate reviews and follow-up work within approval policy | [Review](skills/review.md#english) |
| 10 | Optimize against a measurable target | [Measurement](skills/optimize.md#english) |
| 11 | Request visual explanations of complex decisions | [Artifacts](skills/explain.md#english) |
| 12 | Delegate the whole outcome and stay involved in key decisions | [Large tasks](practices/planning.md#english) |

<a id="faq"></a>

## Frequently asked questions

<details>
<summary><strong>Do I have to use everything?</strong></summary>

By default the agent proposes all 12 practices. Pick the parts you want when reviewing the plan. The kit imposes no stack, document location or directory layout. One instruction file may be enough for a small project.

</details>

<details>
<summary><strong>What if my agent lacks a feature?</strong></summary>

The agent should offer a practical alternative. Without a scheduler, for instance, you get a reusable manual task. Where no equivalent exists, the agent should flag the gap. New integrations, permission changes, paid resources, schedules and publishing require separate approval.

</details>

<details>
<summary><strong>How do I update or migrate an older setup?</strong></summary>

Use the existing project prompt. The agent will compare the current instructions with the project and propose only missing changes. Keep your existing skills and any earlier installation manifest.

</details>

<a id="undo"></a>

<details>
<summary><strong>How do I undo setup?</strong></summary>

Keep the agent’s setup summary. Send this in the original conversation or include the summary in a new one.

```text
Compare the project before and after Boris Kit setup. Show what can be removed.
Wait for my approval. Remove only your unchanged Boris Kit settings.
Preserve the project, including any starter code, and show the diff.
```

If the baseline can't be established, the agent should leave uncertain changes intact.

</details>

---

**Agents setting up a project from this link** should start with [INSTALL.md](INSTALL.md#english). Apply only approved guidance in the project's language.

An independent adaptation by [maxouni](https://t.me/maxouniai).
