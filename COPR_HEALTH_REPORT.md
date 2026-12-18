# Copr Health Check — 2026-12-18

## TL;DR (action required — not fixable by a PR)

**The Copr build pipeline has been dead since ~Oct 4, 2026 (~10–11 weeks).**
Every scheduled `Update COPR` workflow run fails, so **no package has been
built on Copr since early October**, even though version-bump commits keep
landing. Two independent breakages:

1. **Copr API token expired** (the primary blocker). The "Sync COPR project and
   package settings" step fails with:
   `Error: Login invalid/expired. Please visit https://copr.fedorainfracloud.org/api to get or renew your API token.`
   This aborts the job before the "Trigger COPR builds" step ever runs.
   → **You must renew the Copr API token and update the GitHub secrets
   `COPR_LOGIN`, `COPR_USERNAME`, `COPR_TOKEN`** (repo: Settings → Secrets and
   variables → Actions). No code change can fix this.

2. **`check_upstream.py` GitHub API calls are unauthenticated** → intermittent
   `HTTP 403: rate limit exceeded` in the "Detect upstream version" step
   (today's Dec 18 run died here). The script already honors `GITHUB_TOKEN`,
   but the workflow step has no `env:` block passing it. One-line workflow fix,
   already proposed in open **PR #153**.

Both must be resolved for builds to resume: on days the rate limit is hit the
run dies at step 2; on the other days it dies at step 1 (the token).

## Runaway PR pileup (needs cleanup)

Because no PR can be validated/merged while the pipeline is down, this daily
"Copr Health Check" routine has been **re-diagnosing the same failures and
opening a new PR every day since mid-September — 157 open PRs**:

| Area | Open PRs |
|------|---------:|
| wacli (Go toolchain SRPM) | ~58 |
| opencode (SRPM) | ~30 |
| gogcli (opensuse-leap-16.0) | ~11 |
| CI rate-limit fix (#153) | 1 |
| (plus older duplicates) | … |

Recommendation: after restoring the token + merging a rate-limit fix, keep one
best PR per real issue, **close the rest**, and consider pausing this routine
until the token is fixed so it stops generating duplicates.

## The three underlying package failures (real, but already have fix PRs)

I reproduced these locally (Docker + Fedora 43) to confirm root causes:

- **wacli** — SRPM generation fails: upstream `go.mod` now requires `go >= 1.27.0`
  but the builder's Go is 1.26 with `GOTOOLCHAIN=local`, so `go mod tidy` aborts.
  `gogcli` solves this with `GO_VERSION_COMPAT="1.25"` in its `.copr/Makefile`;
  `wacli`'s `.copr/Makefile` lacks it. Fix = add `GO_VERSION_COMPAT`.
  Existing PRs: #178, #176, #146, etc.

- **opencode** — the last Copr failure (#11062850) was an *old* version (Oct 2).
  I rebuilt the **current** spec (2.5.1) SRPM locally and it **succeeds**
  (note: the SRPM is ~265 MB because it bundles prebuilt binaries — worth
  confirming Copr accepts that size). Likely just needs a rebuild once the
  pipeline is live. Existing PRs: #171, #163, #142.

- **gogcli** — builds everywhere except `opensuse-leap-16.0` (both arches);
  SRPM is fine, failure is in the chroot build phase (Go toolchain floor on
  Leap 16). Pre-existing, chroot-specific. Existing PRs: #177, #167, #148.

## Why I did not open another PR

Every genuine fix is already present in the 157 open PRs, and none can be
validated while the Copr token is expired. Opening PR #158 would add noise to
an already-runaway queue without moving anything forward. The blocker is the
expired token, which only you can rotate.
