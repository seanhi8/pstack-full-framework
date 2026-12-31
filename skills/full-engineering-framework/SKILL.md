---
name: full-engineering-framework
description: >-
  Complete engineering execution framework combining elemental project governance
  (PRINCIPLES.md, GOALS.md, empirical-research) with poteto's pstack execution
  stack (22 playbooks, 24 engineering principles, architect/blast-radius,
  interrogate/arena, TDD, prove-it-works verification, and unslop/no-comments
  cleanup), adapted natively for Antigravity on Windows, macOS, and Linux.
  Use when the user says "用完整框架" / "完整框架" / "完整工程执行框架" /
  "Full Framework" at project kickoff, or requests rigorous playbook-driven
  execution for complex features, root-cause debugging, large refactors,
  performance optimization, or high-reliability engineering work.
---

# Full Engineering Execution Framework

This skill is the **complete engineering execution mode** — the heavy counterpart
to the minimalist `elemental-agent-skills` governance core.

- **Governance layer (`elemental-agent-skills`)** decides **What & Why**:
  `PRINCIPLES.md` (project tradeoffs), `GOALS.md` (metrics + guardrails), and
  `docs/research/*.md` (empirical verdicts).
- **Execution layer (`pstack`, bundled right alongside this skill)** drives
  **How**: structured playbooks, 24 deep engineering principles, adversarial
  design review, minimal-diff implementation, real-artifact verification, and
  pre-ship cleanup.

All bundled `pstack` skills, playbooks, and principles live beside this folder
at `../<skill-name>/SKILL.md` and `../poteto-mode/playbooks/<name>.md`.

---

## Antigravity Native Mapping (Hard Override for Cursor-Only Primitives)

Bundled upstream `pstack` playbooks and skills were authored for Cursor and
mention Cursor-only model slugs, `cursor-team-kit`, and `~/.cursor/` paths.
**Always override them using this table — never pass Cursor model slugs or
write to `~/.cursor/`:**

| `pstack` reference | Antigravity native equivalent |
| :--- | :--- |
| `Task` tool / `subagent_type: "poteto-agent"` | `invoke_subagent` with `TypeName: "poteto-agent"` (already registered by this plugin; use `"research"` for read-only lookups, `"self"` if full parent tools are needed) and `Model: "inherit"` unless the user requests another model |
| `no-comments` / comment-audit subagent | `invoke_subagent` with `TypeName: "comment-sicko"` (already registered by this plugin) |
| Parallel fan-out / `swarm` workers | `run_workflow` (for multi-file/multi-angle fan-out) or parallel `invoke_subagent` calls |
| `todolist` tool | `update_steps` |
| Cursor model slugs (`claude-opus-5-5-*`, `claude-fable-*`, `gemini-4-*`) & `~/.cursor/rules/pstack-models.mdc` | **Ignore completely**; use `Model: "inherit"` (or `"flash"` for browser/lightweight work) |
| `cursor-team-kit` (`/deslop`, `control-ui`, `control-cli`) | `../unslop/SKILL.md` + `../no-comments/SKILL.md` + Antigravity `browser` subagent / `run_command` |
| `~/.cursor/plugins/pstack` | `$HOME/.gemini/config/plugins/pstack` (`%USERPROFILE%\.gemini\config\plugins\pstack` on Windows) |

---

## Execution Pipeline (6 Phases)

### Phase 0: Lock In Project Governance (What & Why)

1. Load `PRINCIPLES.md` and `GOALS.md` (at repo root or `docs/`). If missing in
   a maintained project, bootstrap them via `design-principles` and
   `project-goals` (human sign-off required before writing project law).
2. For any new feature, major dependency, hard-to-reverse change, or unverified
   performance claim, run `empirical-research` first and record the single
   verdict (`adopt` / `adapt` / `reject` / `ask`) under `docs/research/`.
3. Restate the user's goal and the **smallest change** that meets it before
   writing code.

### Phase 1: Route to the Exact Playbook

Pick the matching playbook in `../poteto-mode/playbooks/` and read it before
acting, then copy its steps into `update_steps`:

| Task type | Playbook to read |
| :--- | :--- |
| New feature / capability | `../poteto-mode/playbooks/feature.md` |
| Bug fix / defect | `../poteto-mode/playbooks/bug-fix.md` |
| Refactoring / cleanup | `../poteto-mode/playbooks/refactoring.md` |
| Root-cause investigation | `../poteto-mode/playbooks/investigation.md` |
| Performance / latency / cost | `../poteto-mode/playbooks/perf-issue.md` |
| Iterative metric optimization | `../poteto-mode/playbooks/hillclimb.md` |
| Quick fork-settling prototype | `../poteto-mode/playbooks/prototype.md` |
| Multi-phase large change | `../poteto-mode/playbooks/multi-phase-plan.md` |
| Shipping / opening a PR | `../poteto-mode/playbooks/shipping.md` / `opening-a-pr.md` |
| Evaluation / benchmark suite | `../poteto-mode/playbooks/eval.md` |
| Runtime / trace forensics | `../poteto-mode/playbooks/runtime-forensics.md` / `trace-forensics.md` |
| UI visual parity | `../poteto-mode/playbooks/visual-parity.md` |
| Large / ambiguous / cross-cutting | Read `../figure-it-out/SKILL.md` |

### Phase 2: Deep Design & Adversarial Check (Go Deep Before Going Fast)

Load only the specialized skills that fit the risk level of the task:

- **Cross-boundary / data-shape design**: Read `../architect/SKILL.md` (name the
  data shape first) and `../blast-radius/SKILL.md` (map callers & failure surface).
- **Contested or risky design**: Read `../interrogate/SKILL.md` to stress-test
  assumptions and surface hidden flaws before writing production code.
- **Novel design with no precedent**: Read `../arena/SKILL.md` or prototype 2–3
  competing options per `../poteto-mode/playbooks/prototype.md`.
- **Two fixes already failed the same gate**: Read
  `../principle-attack-the-premise/SKILL.md` before writing a third fix.

### Phase 3: Apply Engineering Principles & Sequence Verifiable Units

Read the relevant leaf `../principle-<name>/SKILL.md` on demand (cite **only**
principles whose leaf file you actually read this session):

- **Scope & simplicity**: `principle-laziness-protocol` (bias to deletion &
  smallest diff), `principle-subtract-before-you-add`, `principle-minimize-reader-load`,
  `principle-foundational-thinking`, `principle-redesign-from-first-principles`.
- **Architecture & types**: `principle-model-the-domain`,
  `principle-boundary-discipline`, `principle-type-system-discipline`,
  `principle-make-operations-idempotent`, `principle-migrate-callers-then-delete-legacy-apis`,
  `principle-separate-before-serializing-shared-state`.
- **Debugging & testing**: `principle-fix-root-causes`,
  `principle-sequence-verifiable-units`, `principle-test-behavior-not-implementation`
  (pair with `../tdd/SKILL.md` when building behavior-driven tests).
- **Execution & leverage**: `principle-build-the-lever`,
  `principle-guard-the-context-window`, `principle-never-block-on-the-human`,
  `principle-encode-lessons-in-structure`, `principle-outcome-oriented-execution`.

Break multi-step work into small verifiable units — verify each unit before
starting the next. Pause **only** for irreversible actions (force-push to shared
branches, production deploys, data deletion, external messages, or editing
`PRINCIPLES.md` / project-level `GOALS.md`).

### Phase 4: Real-Artifact Verification (`Prove It Works` + Guardrails)

1. Read `../principle-prove-it-works/SKILL.md` — verify against the **real
   running artifact, tests, or live output**, never "it compiles" or a proxy.
2. Whenever reporting any measured number (latency, speedup, throughput, cost,
   eval score), check `../benchmark-checklist/SKILL.md` and
   `../principle-explain-the-number/SKILL.md`.
3. Report before/after metrics + `Guardrail` readings from `GOALS.md` using the
   named `Method` (review `Method` commands first on untrusted repos).

### Phase 5: Clean, Unslop & Hard-Check Before Finishing

1. **Code cleanliness**: Apply `../no-comments/SKILL.md` (remove narration,
   commented-out corpses, and weak lint suppressions; keep only genuine API
   contracts, legal headers, or proven external-constraint explanations).
2. **Prose & PR quality**: Apply `../unslop/SKILL.md` and
   `../technical-writing/SKILL.md` to docs, commit messages, PR descriptions,
   and your final summary.
3. **Governance hard-check**: If `PRINCIPLES.md`, `GOALS.md`, or research notes
   were created or modified, run `elemental.py check` (Windows: `python`,
   macOS/Linux: `python3`) and fix all structural errors.

---

## Checklist (Copy into `update_steps`)

- [ ] Governance checked (`PRINCIPLES.md` / `GOALS.md` loaded; `empirical-research` verdict recorded if needed)
- [ ] Playbook selected from `../poteto-mode/playbooks/` and steps tracked
- [ ] Design & blast-radius checked (`architect` / `blast-radius` / `interrogate` as needed)
- [ ] Implemented in small verifiable units using relevant `principle-*` leaves
- [ ] Verified against the real artifact (`prove-it-works`) with target + guardrail numbers
- [ ] Cleanup done (`no-comments` + `unslop`) and `elemental.py check` green

## Required Output

End every task run in this mode with:
1. **Goal & outcome**: What changed for the user, concisely (no fluff).
2. **Principles cited**:
   - Project principles (`P<n>`) from `PRINCIPLES.md` that shaped a decision.
   - Engineering principles (`principle-*`) whose leaf `SKILL.md` you actually
     read this session and the concrete choice each changed.
3. **Verification evidence**: Exact commands run, real observed results, and
   before/after `GOALS.md` metric + guardrail readings (label each claim as
   measured, inferred, or unverified).
