<div align="center">

![Boris Kit · Claude Code](assets/boris-kit.svg)

**Set up Claude Code for your project with one message.**

[![Boris Kit 1.1.0](https://img.shields.io/badge/Boris_Kit-v1.1.0-ff956e?style=flat-square)](install.py)
[![Claude Code skills](https://img.shields.io/badge/Claude_Code-4_skills-ffda75?style=flat-square)](#skills)
[![Installer Python 3.9+](https://img.shields.io/badge/installer-Python_3.9%2B-89c4ff?style=flat-square)](AGENT-SETUP.md)

[Русский](README.md) · **English**

[Quick start](#start) · [Skills](#skills) · [Setup](#example) · [FAQ](#faq)

</div>

**Boris Kit** keeps the answers to recurring questions in your repository. How do you run the project? Which user flows matter? What counts as done?

Claude reads your code and proposes project instructions. You choose which changes to accept. The installer preserves your existing `CLAUDE.md`.

<a id="start"></a>

## Quick start

Open your project folder in Claude Code and send **one of the two prompts, including the URL**. Claude needs access to GitHub and your project files. It handles the download and setup.

The templates are in Russian. Both prompts ask Claude to adapt them to English.

### Start a new project

```text
https://github.com/aimnoux/boris-kit
Read README.en.md and AGENT-SETUP.md. Set up Boris Kit in this folder in English.
Ask what I want to build, help me choose a stack, and suggest a first user flow to test.
Show me the plan and wait for approval. Then set up the project and show how you verified it.
```

### Use an existing codebase

```text
https://github.com/aimnoux/boris-kit
Read README.en.md and AGENT-SETUP.md. Adapt Boris Kit to this project in English.
Inspect the code, instructions, and tests. Preserve my edits and suggest only what's missing.
Wait for approval. Then apply the changes, run checks, and show me what changed.
```

### Run your first check

After setup, send this in your project chat.

```text
/boris-verify Run the main flow from docs/PRODUCT.md in a test environment.
Include one edge case. Show expected and actual results.
```

If Claude can't run the app, it will flag what still needs manual verification.

<a id="skills"></a>

## Four Claude Code skills

| Goal | Skill | Example request |
| --- | --- | --- |
| Catch stale instructions | [`/boris`](templates/.claude/skills/boris/SKILL.md) | We changed the startup command. Which docs are out of date? |
| Test a user flow | [`/boris-verify`](templates/.claude/skills/boris-verify/SKILL.md) | Run the main flow from PRODUCT.md and check one edge case |
| Review a change | [`/boris-review`](templates/.claude/skills/boris-review/SKILL.md) | Review the diff against SECURITY.md and flag missing tests |
| Improve performance | [`/boris-optimize`](templates/.claude/skills/boris-optimize/SKILL.md) | Find the slowest build step and compare timings before and after the change |

[More prompts](templates/docs/boris/prompts.md) · [Recurring checks](templates/docs/boris/routines.md)

<a id="example"></a>

## What changes in your repository

Here's a full installation in a repository that already has a `CLAUDE.md` and none of the other kit files.

```diff
  CLAUDE.md                         kept as is
+ docs/PRODUCT.md                   acceptance criteria
+ docs/DESIGN.md                    interface guidelines
+ docs/SECURITY.md                  threat model
+ docs/boris/                       sample prompts and recurring tasks
+ .claude/skills/                   four Boris Kit skills
+ .boris-kit.json                   local rollback manifest
```

The installer adds nine kit files and a manifest. Running it again with the same manifest preserves your edits. If your existing `CLAUDE.md` needs updates, Claude will show you the proposed changes first.

<a id="files"></a>

<details>
<summary>Explore the files and templates</summary>

| File | What to keep there |
| --- | --- |
| [CLAUDE.md](templates/CLAUDE.md) | How to run the project, make changes, and verify them |
| [docs/PRODUCT.md](templates/docs/PRODUCT.md) | What users should be able to do and how to tell when it works |
| [docs/DESIGN.md](templates/docs/DESIGN.md) | Interface conventions, loading states, and errors |
| [docs/SECURITY.md](templates/docs/SECURITY.md) | Who can access data, what could go wrong, and how to test for it |
| [docs/boris/prompts.md](templates/docs/boris/prompts.md) | Sample prompts for everyday tasks |
| [docs/boris/routines.md](templates/docs/boris/routines.md) | Recurring checks and when to run them |

</details>

<a id="faq"></a>

## FAQ

<details>
<summary><strong>Can I use just part of the kit?</strong></summary>

Yes. Choose individual skills or documents when reviewing the plan. Claude will copy them manually and record what it added.

</details>

<details>
<summary><strong>Why are the /boris commands missing?</strong></summary>

If a command is missing, start a new session in the project or ask Claude to read the corresponding `.claude/skills/<name>/SKILL.md`.

</details>

<details>
<summary><strong>What requires separate approval?</strong></summary>

External integrations, permission changes, publishing, and scheduled jobs each require separate approval.

</details>

<a id="undo"></a>

<details>
<summary><strong>How do I roll back?</strong></summary>

```text
Show me what Boris Kit added and what changed after installation.
Wait for my approval, then remove only unchanged files created by the kit.
Show what remains and which edits need manual review.
```

Keep the local `.boris-kit.json` manifest out of Git and available for rollback. The installer leaves customized templates and manual edits in place. If the manifest is missing or the project moved to another drive, ask Claude to review changes manually.

</details>

<details>
<summary><strong>Technical instructions for the agent</strong></summary>

The installer requires Python 3.9+ and uses only the standard library. If you can't run scripts, follow the manual procedure in [AGENT-SETUP.md](AGENT-SETUP.md).

1. Fetch https://github.com/aimnoux/boris-kit into a separate temporary directory outside the target project. Record the commit SHA. If the browser fails, try Git or https://raw.githubusercontent.com/aimnoux/boris-kit/main/README.en.md. Report access limitations. Confirm both paths and use the requested revision. Read the setup guide, installer, and templates before running anything. Never execute remote code directly. Obtain separate approval for integrations, permissions, schedules, and publishing.
2. **New project.** Clarify the purpose, stack, and first testable outcome. Propose minimal application files, a user flow, and a way to verify it. Explain any stack recommendation in terms of the task.
3. **Existing project.** Read local instructions and the README. Inspect Git status, staged and unstaged changes, entry points, builds, tests, and CI. Record existing failures from safe local checks. Avoid secrets. Look for equivalent files and skill name conflicts. Link to existing guidance where possible.
4. Preview the changes. Explain what exists, what's missing, and how to verify it. Get approval before writing to the project. For a partial setup, copy only approved parts manually and track them for rollback.
5. For a full setup, run the installer after approval. Adapt new files using project facts and the user's answers. Replace sample content and questions. Make only approved targeted changes to existing files. Avoid duplicate rules. On repeat runs, check for drift and stop if everything is current.
6. Verify the kit and run the project's own checks. Record the launch command, user action, and observed result. If the app can't run yet, provide a manual test plan and mark the flow as unverified.
7. Show the final diff against the initial state, including new files that plain `git diff` omits. Identify your edits and explain rollback. Keep the installation manifest out of Git.

</details>

---

Boris Kit · v1.1.0 · An independent adaptation of [Boris Cherny’s 12 tips](https://x.com/bcherny/status/2135821781680509089) by [maxouni](https://t.me/maxouniai).
