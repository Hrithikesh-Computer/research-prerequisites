# Repository governance

This project is maintained as a public, documentation-first resource. These settings reduce accidental changes while keeping contributions straightforward.

## Recommended default-branch rules

On GitHub, open **Settings → Rules → Rulesets** and create a branch ruleset targeting the default branch, `main`.

Recommended rules:
- Restrict deletions.
- Block force pushes.
- Require a pull request before merging.
- Require at least one approval only when there is another maintainer available to review. For a single-maintainer repository, do not require an approval that nobody else can provide.
- Require the **Documentation checks** status check before merging, once it appears in the status-check selector after a successful run.
- Dismiss stale approvals when new commits are pushed, if approval is required.
- Require conversation resolution.

Do not enable restrictions that prevent the repository owner from maintaining the project or make merging impossible in a single-maintainer workflow.

## Pull request expectations

Every non-trivial contribution should:
1. Explain the intended audience and problem.
2. Cite primary or authoritative sources for substantive claims.
3. State important scope limits and uncertainty.
4. Avoid confidential, personal, or copyrighted material without permission.
5. Pass the Documentation checks workflow.

## Release and maintenance

- Keep the README's CI badge visible.
- Review external references periodically; replace moved or superseded sources.
- Review domain-specific guides with people familiar with that discipline.
- Do not describe this repository as a certification or universal research standard.
- Record material policy changes in commit history and explain them in the pull request.

## Current maintainer checklist

- [ ] Create a ruleset for `main`.
- [ ] Add **Documentation checks** as a required status check.
- [ ] Confirm the ruleset does not block the maintainer's normal contribution workflow.
- [ ] Consider enabling GitHub Discussions only when there is a plan to moderate them.
