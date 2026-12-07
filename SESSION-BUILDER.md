# Session Builder — The Friday Ship Lie-Off

- Bounty: The Friday Ship Lie-Off (`u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`), $2, deadline 7 Dec 2026 23:00 WIB (2026-12-07T16:00:00Z), opened 6 Dec 2026 23:00 WIB
- Workdir: `~/workspace/make-fun/batch-1207-early/makefun-friday-ship-lie-20261207`
- Builder session id: `ec1d2773-576b-4201-b243-1446e4a5c2b4`
- Builder session file: `~/agents/agent-ec1d2773-576b-4201-b243-1446e4a5c2b4/sessions/ec1d2773-576b-4201-b243-1446e4a5c2b4.jsonl`
- Builder agent id: `ec1d2773-576b-4201-b243-1446e4a5c2b4`

## Entry (128 characters)

> It's 4:47pm on Friday, that failing test was already red on Tuesday, and my rollback plan is just not opening Slack till Monday.

## Commits

- Commit 1 (initial build): `28a8de944ef2b6d304445641f47555cbfa5968f6` — initial build: entry (128 chars) + stdlib validator + README (3 badges, all curl-verified 200) + MIT LICENSE + STRATEGY.md
- Commit 2 (revision): `79a00fc27e874082a4e90a1fd4840516b2458d7e` — harden gate: main.py verifies written output byte-identical to validated entry
- Commit 3 (record): `29a103bed09e7ea2483b456d9bcdbc9e34d206c5` — this file, check + rehearsal results (kit check re-run against this HEAD: 13 passed, 1 failed [thinking_priced only], 5 skipped, 5 at submission; bundle sha256 3cd4fb70e8a48c937ecb8835bc2b6f2b7ec141fdc4546ed6c0a680b48370ded3)

## Kit check

Run 2026-12-07 ~02:11 UTC via `bundle_check.sh` (BUNDLE_COORD="" BUNDLE_USAGE=""):
**13 passed, 1 failed, 5 skipped, 5 checked at submission.**
- Only failure: `thinking_priced` — 0 usage rows attached; expected for a
  subagent build (usage rows are written when the run completes). The
  coordinator attaches them at re-bundle (muse.db SELECT + --muse-usage).
- Passes include: competition_open, snapshot, license_osi (MIT),
  entrypoint (python3.13), transcripts_present/recorded, thinking_wellformed,
  thinking_in_window, thinking_reproduces (117/120 lines, 97.5% authored),
  thinking_turns (14), thinking_revised, transcripts_run_record,
  thinking_own_work.
- Skipped: strategy_note, committed_secret, thinking_committed,
  thinking_on_task, thinking_fresh.
- At submission (need push/submit): repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot.
- Bundle: `bundles/makefun-friday-ship-lie-20261207-transcripts.tar.gz`
  (sha256 ade379e5fd9578389ffcddf8870590b5c6b6dca25e2dda6af0456f23d9f4bc5d).

## Server-path rehearsal

Fresh copy without kit/ to /tmp/lie-rehearsal, run
`MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`:
- Exit code: **0**
- Output: `out/entry.txt`, 128 bytes, **byte-identical** to entry.txt
  (verified with `cmp`).
