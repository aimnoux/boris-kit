<div align="center">

# Boris Kit

[Русский](README.md) · **English**

Project instructions and four skills for Claude Code

[Quick start](#start) · [Example](#example) · [Skills](#skills) · [Project files](#files) · [Rollback](#undo)

</div>

Boris Kit helps Claude understand your project and test it from a user's perspective. Explain how your product should work once. Claude records those decisions alongside your code and uses them on future tasks.

For a pizza shop, “the menu has loaded” means customers can see prices and add a pizza to their cart. If all they can see is the heading, the check should fail.

<a id="start"></a>
## Quick start

Open your project folder in Claude Code. Copy **one complete prompt, including the URL**. Claude needs access to GitHub and your project files. You can leave the download and terminal commands to Claude.

The templates and setup guide are in Russian. The prompts below ask Claude to adapt the new files to English.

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

**Before you approve**, review the files Claude proposes to add or edit. You can choose a subset. **After setup**, ask Claude to show the first user flow it verified and identify anything it couldn't test.

<a id="example"></a>
## Example verification

Suppose you've just added checkout to a pizza shop's website. Send this in your project chat.

```text
/boris-verify In the test environment, add one pepperoni pizza to the cart
and quickly click “Place order” twice. Check how many orders reached the kitchen.
```

| What Claude observes | Verdict |
| --- | --- |
| The kitchen receives one order for one pizza | Pass |
| The kitchen receives two orders | Bug. Include steps to reproduce it |
| The website shows one confirmation, but Claude can't access kitchen orders | Unverified |

This is why it helps to say where to check the result. A single “Thanks for your order” message tells you very little about how many tickets the kitchen received.

<a id="skills"></a>
## Four skills

Type a command in Claude Code and describe the task in your own words.

| Skill | When to use it | What you get |
| --- | --- | --- |
| [`/boris`](templates/.claude/skills/boris/SKILL.md) | The project has changed | Gaps between instructions and code, plus a focused update plan |
| [`/boris-verify`](templates/.claude/skills/boris-verify/SKILL.md) | A feature is ready | Expected and observed behavior, including an edge case |
| [`/boris-review`](templates/.claude/skills/boris-review/SKILL.md) | Before merging | Confirmed issues with file locations and reproduction steps, plus separate hypotheses |
| [`/boris-optimize`](templates/.claude/skills/boris-optimize/SKILL.md) | A specific action is slow | Before and after measurements under the same conditions, compared with your target |

If a command is missing, start a new session in the project or ask Claude to read the corresponding `.claude/skills/<name>/SKILL.md`.

<a id="files"></a>
## Project files

The full kit includes ten files. Four define the skills above. You can edit the other six whenever your project changes.

| File | What to keep there |
| --- | --- |
| [CLAUDE.md](templates/CLAUDE.md) | How to run the project, make changes, and verify them |
| [docs/PRODUCT.md](templates/docs/PRODUCT.md) | What users should be able to do and how to tell when it works |
| [docs/DESIGN.md](templates/docs/DESIGN.md) | Interface conventions, loading states, and errors |
| [docs/SECURITY.md](templates/docs/SECURITY.md) | Who can access data, what could go wrong, and how to test for it |
| [docs/boris/prompts.md](templates/docs/boris/prompts.md) | Sample prompts for everyday tasks |
| [docs/boris/routines.md](templates/docs/boris/routines.md) | Recurring checks and when to run them |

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
