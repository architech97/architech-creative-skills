# Review and pull-request workflow

Changes to a website are proposed, reviewed and approved. Nothing goes live because an agent thinks it is better.

## Rules

1. **Diagnose before changing.** For a read-only or open-ended audit, present findings first. A specific fix request supplies scope; it is not permission to expand it.
2. **Change only approved items.** Keep a list of what was approved and check the diff against it.
3. **Work on a branch.** Never commit directly to `main`.
4. **Open a draft PR.** Mark it ready only when the owner asks.
5. **Merge only with explicit approval** of that PR. "Looks better" or silence is not approval.
6. **Never deploy or publish** as part of this workflow unless the owner asks for it.
7. **One writer per file.** Shared files (global CSS, header, footer, shared scripts, pinned sub-repo references) are agreed before editing. If another branch touches the same file, coordinate and reconcile rather than overwrite.

## Steps

### 1 · Prepare
- Start from an up-to-date `main` on a new branch named for the change (for example `design/header-lockup-mobile`).
- Record the baseline commit and screenshots.
- If the working tree has unrelated changes, leave them alone and report them.

### 2 · Implement
- Smallest diff that achieves the approved change.
- Don't reformat unrelated files.
- Don't delete files, routes or sections unless approved.
- Keep links, form fields, IDs, test hooks and scripts that other code depends on.
- If a token changes, update `DESIGN.md` in the same commit.
- Run the project's build, type check, tests and linters.

### 3 · Verify
- Run the matrix in [ui-qa.md](ui-qa.md), with before and after pairs for each changed area.
- Confirm nothing outside the approved list changed (`git diff --stat` against the baseline).

### 4 · Open the draft PR

```markdown
## Summary
<what changed and why, linked to the approved audit items>

## Approved scope
- [x] Finding 1: <...>
- [x] Finding 3: <...>
Not included: <findings not approved>

## Changes
- <file>: <change>

## Evidence
| Page | Mobile before | Mobile after | Desktop before | Desktop after |
|---|---|---|---|---|
| / | <img> | <img> | <img> | <img> |

## Checks
- Build: <pass/fail>
- Tests / lint: <pass/fail>
- Keyboard: <checked>
- Reduced motion: <checked>
- Accessibility / performance: <results>

## Kept on purpose
- <brand choices a tool flagged but DESIGN.md keeps>

## Open questions
- <...>
```

### 5 · Review
- Ask for a review of the exact revision in the PR. If the branch changes after review, review again.
- Address review comments on the same branch; don't open competing PRs for the same files.

### 6 · Merge
- Only after the owner's explicit approval of that PR.
- If the site is split across repositories (for example a shell site that pins a sub-site build to a commit), update the pin in its own reviewed change after the sub-site change is approved.

## Report to the owner

Separate clearly:
- **Done**: changes made on the branch.
- **Verified**: what was checked, how, and the evidence (screenshots, check output).
- **Proposed**: suggestions not yet approved.
- **Blocked**: what couldn't be done and what is needed.

Never report delegated work as complete without inspecting the returned evidence yourself.

## Rollback

- Keep the baseline commit in the PR description.
- If a merged change causes a problem, propose a revert PR; don't force-push shared branches.
