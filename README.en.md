![Boris Kit · Claude Code](assets/boris-kit.svg)

<div align="center">

[Русский](README.md) · **English** · [Skills](#skills) · [Files](#files) · [Rollback](#undo)

</div>

**Boris Kit** gives Claude Code four skills and a set of instructions tailored to your project. Inspired by [12 tips from the creator of Claude Code](https://x.com/bcherny/status/2135821781680509089).

> **“Done. I tested it.”** What exactly did you test, Claude?
>
> With Boris Kit, you can agree on what counts as a pass. For a profile edit, Claude should reload the page and check that the new name stuck. [See the example ↓](#example)

## 🚀 Get started

Open your project folder in Claude Code and **send one complete message**. The link is included. Claude needs access to GitHub and your project files. You can leave the terminal work to Claude.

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

Claude will show a plan and wait for approval. Pick just the parts you need.

<a id="example"></a>
## 🔎 Catch a bug that looks like a success

You ask Claude to add profile editing. You change your name, click Save, and see “Saved”. Reload the page and your old name is back.

Here's how to give Claude that check.

```text
/boris-verify Change the name on a test profile from Max to Alex.
Save, reload the page, and check which name appears.
Show the expected and actual names at each step.
```

**Sample report for a broken save**

| Step | Expected | Observed |
| --- | --- | --- |
| Click Save | Alex | ✅ Alex |
| Reload the page | Alex | ❌ Max |

Add “After a reload, the user sees the last saved name” to [PRODUCT.md](templates/docs/PRODUCT.md). Claude can now use that rule in future checks.

<a id="skills"></a>
## 🧰 Four skills

Type a command in Claude Code and describe the task in your own words.

| Goal | Skill | Example request |
| --- | --- | --- |
| Catch stale instructions | [`/boris`](templates/.claude/skills/boris/SKILL.md) | We changed the startup command. Which docs are out of date? |
| Test a user flow | [`/boris-verify`](templates/.claude/skills/boris-verify/SKILL.md) | Check that a new name survives a reload |
| Review a change | [`/boris-review`](templates/.claude/skills/boris-review/SKILL.md) | Can one user edit another user’s profile? |
| Improve performance | [`/boris-optimize`](templates/.claude/skills/boris-optimize/SKILL.md) | Get profile load time under half a second. Compare before and after |

If a command is missing, start a new session in the project or ask Claude to read the corresponding `.claude/skills/<name>/SKILL.md`.

<a id="files"></a>
## 📂 Project files

The full kit includes ten files. Four define the skills above. You can edit the other six whenever your project changes.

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

The [installer](install.py) only creates missing files. Claude can update existing instructions with your approval. External integrations, permission changes, publishing, and scheduled jobs each require separate approval.

<a id="undo"></a>
## Rollback

```text
Show me what Boris Kit added and what changed after installation.
Wait for my approval, then remove only unchanged files created by the kit.
Show what remains and which edits need manual review.
```

Keep the local `.boris-kit.json` manifest out of Git and available for rollback. The installer leaves customized templates and manual edits in place. If the manifest is missing or the project moved to another drive, ask Claude to review changes manually.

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
