# codex-skills

Personal Codex [skills](skills/), [custom agents](agents/), and [AGENTS.md templates](templates/)
managed as one portable Git repository.

It is designed for AI/ML development work and includes plan-driven workflows for
long-running work, structured implementation with independent review, and guardrails
against over-engineering.

## Overview

The skills form a layered development workflow:

- `task-brief` defines the task with the user before execution.
- `plan-driven-development` coordinates long-running work as phases and bounded tasks.
- `implementation-workflow` carries one cohesive feature or behavior change from design through independent review
  - `design-first` → `tidy-first` → `build-incremental` → `code-simplify` → verify → review
- `test-driven-debug` fixes unintended behavior through cause tracing and a focused Red-Green cycle recorded in a Debug Note.
- `write-project-wiki` and `write-personal-wiki` preserve durable knowledge discovered along the way.

## Quick start

Install the skills first. The custom agents and AGENTS.md templates are subsequent
setup steps that build on the installed skills.

### 1. Install skills

Install the root `skills/` directory as a native Codex plugin:

```sh
codex plugin marketplace add arumaekawa/codex-skills
codex plugin add codex-skills@codex-skills
```

Start a new Codex task after installation. The plugin is the only installation
route for skills; the repository scripts do not write to `~/.agents/skills`.

### 2. Install custom agents

Clone the repository and install the custom agent definitions:

```sh
git clone https://github.com/arumaekawa/codex-skills.git
cd codex-skills
./scripts/install.sh agents --copy --backup
```

Included custom agents:

- [advisor](agents/advisor.toml): Assesses the overall approach, identifies blind
  spots, and advises on difficult decisions and course corrections. Uses
  `gpt-6-astra` with `xhigh` reasoning and a read-only sandbox.
- [code-reviewer](agents/code-reviewer.toml): Independently reviews changes for
  defects and verification gaps.
- [fast-worker](agents/fast-worker.toml): Handles straightforward, bounded tasks
  using `gpt-5.6-luna` with `medium` reasoning.

The [global AGENTS.md template](templates/AGENTS_global.md) includes guidance on
when to consult the advisor. Install the templates below to apply that guidance.

### 3. Install AGENTS.md templates

From the same checkout, deploy the global and project templates:

```sh
./scripts/install.sh templates --link --backup
```

### Personal wiki access

`write-personal-wiki` writes to `~/agent-wiki/wiki`, which is normally outside
the active project workspace. Create the directory before using the skill:

```sh
mkdir -p ~/agent-wiki/wiki
```

When Codex uses the `workspace-write` sandbox, add the directory's absolute path
to the user-level `~/.codex/config.toml`:

```toml
[sandbox_workspace_write]
writable_roots = ["/absolute/path/to/agent-wiki/wiki"]
```

Replace the example with the actual absolute path. If the table or
`writable_roots` array already exists, add the path to the existing configuration
instead of replacing other settings. Start a new Codex task after changing the
configuration. See the [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference#configtoml)
for details.

## Skills

These skills plan and carry out development work alongside repository instructions and tests.

### Workflow

| Skill | Description | Use when |
|---|---|---|
| [task-brief](skills/task-brief/SKILL.md) | Clarifies the Goal, Context, Constraints, and Done when, then obtains user confirmation before planning or implementation. | Before complex implementation, significant refactoring, behavior changes, multi-file changes, or ExecPlan creation. |
| [plan-driven-development](skills/plan-driven-development/SKILL.md) | Manages and executes long-running work through a living ExecPlan organized into phases and bounded tasks. | When one Goal requires multiple dependent tasks or work spans phases or sessions. |
| [implementation-workflow](skills/implementation-workflow/SKILL.md) | Executes one cohesive feature or behavior change from design through verification and independent review, using a living Implementation Note to track decisions and results. | For non-trivial feature implementations and behavior changes. |
| [test-driven-debug](skills/test-driven-debug/SKILL.md) | Traces bugs to their cause and uses a regression-test Red-Green cycle with focused preservation tests when needed, recorded in a living Debug Note. | For bug fixes and corrections to unintended behavior, including issues found during code review or testing. |
| [review-code](skills/review-code/SKILL.md) | Reviews changes for simplicity, readability, consistency, and correctness, and reports a change summary and prioritized findings. | When reviewing a code change, including research and development code. |
| [subagent-supervision](skills/subagent-supervision/SKILL.md) | Guides bounded delegation and critical evaluation of subagent reports. | Whenever work is delegated to one or more subagents. |

### Code Design

| Skill | Description | Use when |
|---|---|---|
| [design-first](skills/design-first/SKILL.md) | Derives the behavior to change and preserve, code scope, implementation approach, and verification from repository evidence. | Before changing code, unless a concrete and unambiguous implementation design is already provided. |

### Implementation

| Skill | Description | Use when |
|---|---|---|
| [tidy-first](skills/tidy-first/SKILL.md) | Applies only the behavior-preserving structural tidies needed to make the designed change safer and clearer. This skill is inspired by Kent Beck's *Tidy First?*. | When a concrete design exists and the current structure obstructs the upcoming behavior change. |
| [build-incremental](skills/build-incremental/SKILL.md) | Implements the designed behavior incrementally in practical, verifiable behavior slices. | After a concrete implementation design is complete and behavior implementation begins. |
| [code-simplify](skills/code-simplify/SKILL.md) | Removes unnecessary helpers, adapters, fallbacks, scaffolding, and excessive abstraction from the current change. | After implementation and before completion, while preserving the intended behavior. |

### Documentation

| Skill | Description | Use when |
|---|---|---|
| [write-project-wiki](skills/write-project-wiki/SKILL.md) | Records durable project-specific knowledge discovered during work in the project wiki. | When specifications, architecture, APIs, data formats, project workflows, or project gotchas should be preserved. |
| [write-personal-wiki](skills/write-personal-wiki/SKILL.md) | Evaluates discovered knowledge and records findings that are reusable across projects in the personal wiki. | When general technical knowledge, workflows, gotchas, external research, or non-sensitive internal R&D knowledge may be reusable. |
| [setup-wiki-backed-project-skills](skills/setup-wiki-backed-project-skills/SKILL.md) | Installs a wiki workflow and repository-local skill for creating wiki-backed project skills. | When setting up this pattern in a repository that uses or prescribes `docs/wiki`. |

### Repositories and worktrees

| Skill | Description | Use when |
|---|---|---|
| [create-or-clone-repository](skills/create-or-clone-repository/SKILL.md) | Creates or clones repositories with ghq using its configured layout. | Before creating or cloning a repository, including as a step within another task. |
| [manage-git-worktrees](skills/manage-git-worktrees/SKILL.md) | Creates, reuses, inspects, and removes Git worktrees with gwq. | When a task needs a separate checkout, parallel branch work, or worktree management. |

### Typical workflow

Break down requested tasks and turn them into a workflow.

```text
User request
├─ Single bounded task
│  ├─ Feature implementation or behavior change → `implementation-workflow`
│  ├─ Bug fix or unintended behavior → `test-driven-debug`
│  └─ Non-code task → Execute directly
│
└─ Complex / long-running task
   └─ `task-brief` → User confirmation
      └─ `plan-driven-development` → ExecPlan
         └─ Phase: A verifiable milestone
           └─ Task: Single bounded task
              ├─ Feature implementation or behavior change → `implementation-workflow`
              ├─ Bug fix or unintended behavior → `test-driven-debug`
              └─ Non-code task → Execute directly
```

Each cohesive, non-trivial feature implementation or behavior change follows this workflow. The main agent performs the implementation directly and delegates independent review to [code-reviewer](agents/code-reviewer.toml).

```text
`implementation-workflow`
├─ Define task → create Implementation Note
├─ Design → `design-first`
├─ Tidy → `tidy-first`
├─ Implement → `build-incremental`
├─ Simplify → `code-simplify`
├─ Verify
└─ Subagent review & resolution cycle
```

Bug fixes use a focused Red-Green workflow with one living Debug Note.

```text
`test-driven-debug`
├─ Define issue → create Debug Note
├─ Identify cause
├─ Establish Red; add focused preservation tests if needed
├─ Fix cause
└─ Establish Green
```

## Usage

### Local components

After the skills plugin is installed, the repository installer manages two local
components:

```text
agents/*.toml                → $CODEX_HOME/agents/*.toml
templates/AGENTS_global.md   → $CODEX_HOME/AGENTS.md
templates/AGENTS_project.md  → $CODEX_HOME/templates/AGENTS.md
```

`CODEX_HOME` defaults to `~/.codex`. Agents default to copy mode because the
Codex custom-agent loader can reject symbolic links with `Too many levels of
symbolic links`, causing agent startup to fail. Templates default to link mode
for a persistent checkout. Install the components separately:

```sh
./scripts/install.sh agents --copy
./scripts/install.sh templates --link
```

Explicit `--link` and `--copy` flags override either component's default.
Use copy mode for templates too in a disposable environment or container.

Existing targets are refused by default. To preserve them under
`$CODEX_HOME/backups/` and continue, use:

```sh
./scripts/install.sh agents --copy --backup
./scripts/install.sh templates --link --backup
```

If installation fails, files created by that attempt are removed and backed-up
originals are restored before the command exits.

### Update

Update the skills through the Git marketplace snapshot and reinstall the plugin:

```sh
codex plugin marketplace upgrade codex-skills
codex plugin add codex-skills@codex-skills
```

Update every recorded local component from the same checkout:

```sh
./scripts/update.sh
```

This runs `git pull --ff-only`, validates the checkout, and verifies or refreshes
all recorded local components. Use `./scripts/update.sh --no-pull` after updating
the checkout separately. If a release adds or removes a managed file, uninstall
and reinstall that component.

To migrate an existing linked agent installation to copy mode:

```sh
./scripts/uninstall.sh agents
./scripts/install.sh agents --copy --backup
```

`update.sh` preserves each component's installed mode, so migration requires
reinstallation. After editing agent definitions locally, run
`./scripts/update.sh --no-pull` to refresh the installed copies.

### Project initialization

```sh
./scripts/init-project.sh /path/to/project
```

This copies `templates/AGENTS_project.md` to the project's `AGENTS.md`. It never
overwrites an existing file.

### Verification

```sh
./scripts/verify.sh
./scripts/verify.sh --installed
./scripts/verify.sh --installed agents
./scripts/verify.sh --installed templates
python3 scripts/test-install.py
```

The first command validates the repository structure, selected skill set, plugin
metadata, shell syntax, and basic secret/path hygiene. The second also confirms
that managed installed files have not been replaced or modified. Python 3 is
required for JSON validation; Git is required by the default update flow.

### Uninstall

```sh
./scripts/uninstall.sh --check
./scripts/uninstall.sh agents --check
./scripts/uninstall.sh templates --check
./scripts/uninstall.sh
./scripts/uninstall.sh agents
./scripts/uninstall.sh templates
```

Without a component argument, uninstall checks or removes every recorded local
component. With `agents` or `templates`, it operates only on that component.
Targets are removed only when links still point to this checkout or copies still
match the installer's snapshot. Backups are never removed automatically. Remove
the skills separately through the Codex plugin manager.

## Release history

- [v0.5.0](https://github.com/arumaekawa/codex-skills/releases/tag/v0.5.0) —
  Added repository, worktree, and wiki-backed project skill workflows, and updated
  fast-worker to gpt-6-luna.
- [v0.4.0](https://github.com/arumaekawa/codex-skills/releases/tag/v0.4.0) —
  Added advisor and fast-worker agents, documented role selection, set reviewer
  reasoning to medium, and simplified project agent rules.
- [v0.3.0](https://github.com/arumaekawa/codex-skills/releases/tag/v0.3.0) —
  Refined global agent guidance and made Task Brief clarification conditional.
- [v0.2.0](https://github.com/arumaekawa/codex-skills/releases/tag/v0.2.0) —
  Added test-driven debugging and refined the planning and implementation workflows.
- [v0.1.0](https://github.com/arumaekawa/codex-skills/tree/v0.1.0) —
  Initial release.

## Development

To test skill changes from a checkout already registered as the local
`codex-skills` marketplace:

```sh
python3 ~/.codex/skills/.system/plugin-creator/scripts/update_plugin_cachebuster.py .
codex plugin add codex-skills@codex-skills
```

The helper updates `.codex-plugin/plugin.json`; keep the cachebuster while
testing and restore it before committing unless the change is intentional.
Run `./scripts/update.sh --no-pull` to refresh copied agents and validate linked
templates. Start a new Codex task after either kind of change.

## Feedback

Feedback is always welcome! If you have an idea for improvement or run into a
problem, feel free to [open an issue](https://github.com/arumaekawa/codex-skills/issues).
