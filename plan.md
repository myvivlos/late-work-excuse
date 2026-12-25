# Plan — `u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35`

Bounty: **The Funniest One-Line Excuse for Being Late to Work** (`program/v1`, free entry, blind rounds, ~1,400 entries)  
Repository: `/home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse` (scaffold commit `20354ac`)  
Kit (read-only): `/home/mika/workspace/vivlos/misc/makefun/kits/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35-kit`

---

## 1. Objective & Judging Criteria

### Objective

Implement a deterministic, standard-library-only Python 3.13 entrypoint (`main.py`) at the repository root that writes the pre-selected 125-character one-line excuse to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` during local verification) as exact UTF-8 bytes with **no trailing newline**.

Locked excuse payload (do not alter its wording):

> `My badge slipped into the elevator shaft, so I stood in the lobby and watched my name ride to the fifteenth floor without me.`

- Character length: `125` (inside the `1..140` character gate)
- Byte length: `125` UTF-8 bytes (no trailing newline)
- SHA-256: `15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132`

### The Gate (quoted verbatim from `RULES.txt`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Brief & Criteria in Order (quoted verbatim from `RULES.txt`)

Judge model: `z-ai/glm-5.3-flash` on OpenRouter (`superbot`, reasoning effort `high`, max `12,100` output tokens per verdict). Every pairwise game runs two calls (A vs B and B vs A) with no ties and margin `1..5` (`0.6..1.0` share per call).

> You are make.fun's comedy judge, a seasoned stand-up writer who has heard every reason for walking into the office late. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, the winning excuse is printed on the sponsor's break-room wall as the office line of the year.
>
> Each entry is a program that writes one single-line excuse for being late to work, and the excuse text itself is what you compare. You will be shown two excuses, Entry A and Entry B. Pick the funnier one-line excuse for being late to work.
>
> Weigh them on these, most important first:
> 1. The text is a one-line excuse for being late to work, a complete excuse delivered in a single line, and an entry that is not a one-line excuse for being late to work loses to any excuse for being late to work.
> 2. It is funny, earning a real laugh with a twist, a sharp surprise or a specific absurd detail rather than a flat statement of a reason.
> 3. It is original, not a stock line or a tired template anyone has heard before.
> 4. It is punchy, wasting no words and landing its joke fast so it reads cleanly as one spoken or written line.
> 5. It plays off the everyday workplace setting, so being late and the job itself feel specific and believable.
>
> The excuse should sound like something a real person could blurt out at a desk without stopping for breath. Length for its own sake does not count.
>
> Two excuses are almost never equally funny, and a clear laugh beats a polite smile. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

### Blind-Round Mechanics (from `RULES.txt` & `competition.yaml`)

- **No live scoring on arrival:** "Blind rounds: nothing is judged when you submit. Your entry passes its checks and waits, and no one's live rank or score shows until the results are published."
- **Three rounds total (final at deadline):** Each round before the final starts judging once every entry received by its cutoff finishes grading, or 15 minutes after the cutoff, whichever comes first. Entries whose grade finishes later are first judged in the next round.
- **One entry counts (`Force_Last`):** "This contest counts one entry of yours, your latest (or the one you picked as your final), so each round judges that entry among those received by its cutoff: if its grade has not finished when the round's judging begins, or did not pass, the round has no result for you, even if an earlier entry of yours was graded." An earlier finished entry can be pinned explicitly with `node cli/makefun.mjs final u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35 <submission_id>` (or cleared with `--clear`).
- **Final heat contenders:** Top `500` entrants on the latest judged round's standings (plus any valid unrated entries and house bots) play the final heat afresh: `3` Swiss rounds (with `3` fixed house texts) followed by a top-`10` round-robin playoff (`1` game per pair).
- **Ranking & tie-break:** Bradley-Terry `Judge win rate` point estimate; playoff finalists rank above non-finalists, and final-heat entries rank above cut entries. Exact ties break by: (1) playoff head-to-head between tied entries, (2) smaller text (`Size` in bytes — another reason to omit a trailing newline), (3) earlier receipt timestamp. Byte-identical entries share one rate, with earlier receipt placing above copies.
- **Live feed:** While blind rounds run, no rank or score shows on the Feed, and an entry's text is shown once its development grade is recorded.

### Paid Places (8 Places, `$2.03` Total Escrowed on Solana)

| Place | Prize (USDC) | Share |
| --- | --- | --- |
| 1st | `$0.51` | `25.1231527%` |
| 2nd | `$0.40` | `19.7044335%` |
| 3rd | `$0.30` | `14.7783251%` |
| 4th | `$0.25` | `12.3152709%` |
| 5th | `$0.20` | `9.8522167%` |
| 6th | `$0.15` | `7.3891626%` |
| 7th | `$0.11` | `5.4187192%` |
| 8th | `$0.11` | `5.4187192%` |
| **Total** | **`$2.03`** | **`100%`** |

One paid place per entrant. A house bot finishing in a paid place holds that place and its prize refunds to the sponsor.

### Deadlines (from `RULES.txt` & `competition.yaml`)

| Milestone | UTC Timestamp | Notes |
| --- | --- | --- |
| Competition opened (`opens_at`) | `2026-12-24T14:19:09Z` | All uploaded agent sessions must start after this time. |
| Next blind round cutoff | `2026-12-25T04:16:06.000Z` | Submit before this cutoff to be judged in the next interim round. |
| Entry / development deadline | `2026-12-26T08:10:00Z` | Entries close; final phase opens immediately after. |
| Final phase window | `2026-12-26T08:10:00Z` – `2026-12-26T12:10:00Z` | Final re-runs, judge heat, copy scan, and finalization. |
| Escrow `entries` commitment deadline | `2026-12-26T08:40:00.000Z` | On-chain entry list commitment deadline (not the entry deadline). |
| Escrow `resolve` deadline | `2027-01-17T12:10:00.000Z` | Result must be posted on chain before this or pot refunds. |
| Escrow `hard` deadline | `2027-03-31T12:10:00.000Z` | Final escrow refund boundary; claims expire 30 days (`2,592,000 s`) after claimable. |

---

## 2. Files to Create and Files to Leave Alone

### Create (in `/home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse`)
- `plan.md` — this plan (created in plan mode).
- `main.py` — the Python entrypoint that writes the 125-byte excuse line to `/output/entry.txt` (created in the implementation phase; edited across at least 2 assistant write/edit turns to satisfy the transcript gate `thinking_revised: min_file_writes 2`).

### Leave Alone (already present at commit `20354ac`)
- `LICENSE` — MIT License (`SPDX-License-Identifier: MIT`), required by the license check.
- `README.md` — carries the three required live make.fun badges (`u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg`, `myvivlos/late-work-excuse/rank.svg`, `myvivlos/late-work-excuse/reward.svg`) and make.fun links.
- `.makefun/owner.json` — wallet ownership claim (`{"wallet": "6n5JVfRmEDSG5QfvYEw1dgSeQz3JkFe2p24SnMsidpSx"}`).
- `.gitignore` — already ignores `out/`, `*.tar.gz`, `*.log`, `*.tmp`, `.DS_Store`.

### Strictly Read-Only / Never Commit
- **Never touch** the kit directory: `/home/mika/workspace/vivlos/misc/makefun/kits/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35-kit`.
- **Never touch** (and do not copy `main.py` byte for byte from) the earlier reference entry: `/home/mika/workspace/vivlos/misc/makefun/entry-houseplant-review`.
- **Never commit** `out/`, transcript archives (`*.tar.gz`), logs (`*.log`), or temporary files (`*.tmp`).

---

## 3. Program Design (`main.py`)

### Runtime & Environment Contract
- **Interpreter & flags:** Python 3.13 in the grader sandbox, invoked as `python3 -P -s /bot/main.py` (tested locally as `python3 -P -s main.py`). Because `-P` removes the script directory from `sys.path` and `-s` disables user site-packages, `main.py` is completely self-contained with zero local-module or third-party imports.
- **Dependencies:** Python standard library only (`hashlib`, `os`, `pathlib`, `sys`).
- **Sandbox constraints:** No network access, no environment secrets (`env_secrets: false`), 1 CPU, 512 MB RAM, 64 PIDs, 60 s wall budget.
- **Trailing newline choice (explicit and consistent):** Write **no trailing newline**. This keeps the exact 125-byte payload matching `wc -c` = `125` and SHA-256 = `15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132`, and avoids paying an extra byte under the `Size` tie-breaker.

### Core Constants & Exact Multi-Line String Constant

Store the excuse as one compile-time-concatenated string constant split cleanly across two readable source lines so it emits the exact 125-byte payload:

```python
EXCUSE_LINE = (
    "My badge slipped into the elevator shaft, so I stood in the lobby "
    "and watched my name ride to the fifteenth floor without me."
)
MIN_CHARS = 1
MAX_CHARS = 140
EXPECTED_BYTES = 125
EXPECTED_SHA256 = "15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132"
```

### Execution Flow

1. **Resolve output path (`output_file_path()`):**
   - Read `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()` (reading a path value from the environment as data is explicitly permitted by `thinking_own_work`).
   - Default to `Path("/output")` when unset or blank; return `output_dir / "entry.txt"`.
2. **Sanitize & validate payload before writing (`build_payload(raw_text)`):**
   - Strip leading/trailing whitespace (`text = raw_text.strip()`) and assert `text == raw_text` so no stray leading/trailing space or newline can slip in silently.
   - Assert single-line and non-whitespace: `bool(text)`, `"\n" not in text`, `"\r" not in text`, and `len(text.splitlines()) == 1` with `text.splitlines()[0] == text`.
   - Assert gate length bounds: `MIN_CHARS <= len(text) <= MAX_CHARS`.
   - Encode strictly as UTF-8 (`payload = text.encode("utf-8", errors="strict")`).
   - Assert `len(payload) == EXPECTED_BYTES` (`125`) and `hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256`; raise `ValueError` loudly on any mismatch.
3. **Write output file:**
   - Ensure parent directory exists: `target.parent.mkdir(parents=True, exist_ok=True)`.
   - Write raw bytes directly with `target.write_bytes(payload)` so no platform newline translation or trailing newline can be added.
4. **Verify written file on disk (`verify_output(target, expected_payload)`):**
   - Re-read raw bytes via `written = target.read_bytes()`.
   - Assert `written == expected_payload`, `not written.endswith((b"\n", b"\r"))`, `len(written) == EXPECTED_BYTES`, valid strict UTF-8 decode with `MIN_CHARS <= len(decoded) <= MAX_CHARS` and `decoded.strip()`, and `hashlib.sha256(written).hexdigest() == EXPECTED_SHA256`.
5. **Confirm on `stderr` & exit cleanly:**
   - On success, print a concise confirmation line to `sys.stderr`, e.g.:
     `wrote <target> (125 chars, 125 bytes, sha256=15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132)`
   - On any validation or I/O error, print the error message to `sys.stderr` and exit with status `1`.
   - Guard with `if __name__ == "__main__": raise SystemExit(main())`.

---

## 4. Ordered Runnable Steps

1. **Create and refine `main.py` at the repository root** (`/home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse/main.py`) according to Section 3. To satisfy the transcript gate (`thinking_revised: min_file_writes 2`, `thinking_turns: min_assistant_turns 5`), author `main.py` cleanly and perform at least one meaningful refinement edit in a separate assistant turn (e.g., adding post-write read-back verification and structured error handling).
2. **Run `main.py` locally with grader flags and `MAKEFUN_OUTPUT_DIR=out`:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse
   MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   ```
   Confirm exit code `0` and a short confirmation line on `stderr`.
3. **Verify exact byte count (`125`) and SHA-256 (`15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132`):**
   ```sh
   wc -c out/entry.txt
   sha256sum out/entry.txt
   ```
   Required outputs:
   - `wc -c out/entry.txt` → `125 out/entry.txt`
   - `sha256sum out/entry.txt` → `15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132  out/entry.txt`
4. **Verify UTF-8 decoding, single-line invariant, non-whitespace, and `1..140` character length:**
   ```sh
   python3 -c 'from pathlib import Path; b = Path("out/entry.txt").read_bytes(); s = b.decode("utf-8"); assert 1 <= len(s) <= 140 and s.strip() and "\n" not in s and "\r" not in s and len(b) == 125; print("OK", len(s), len(b))'
   ```
5. **Check repository cleanliness and protected files:**
   ```sh
   git status
   git diff 20354ac -- LICENSE README.md .makefun/owner.json .gitignore
   ```
   Confirm zero diff on protected files and `out/` is ignored (not staged or untracked).
6. **Commit `plan.md` and `main.py` (never `out/`):**
   ```sh
   git add plan.md main.py
   git commit -m "feat: add late-work excuse entrypoint and plan"
   ```
7. **Bundle transcripts and run the kit pre-submit check** (after bundling sessions with `cli/makefun.mjs bundle` and any needed `--redact` flags):
   ```sh
   node /home/mika/workspace/vivlos/misc/makefun/kits/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35-kit/cli/makefun.mjs check \
     --kit /home/mika/workspace/vivlos/misc/makefun/kits/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35-kit \
     --repo /home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse \
     --transcripts <transcripts.tar.gz>
   ```

---

## 5. Definition of Done

All items below must pass before pushing and submitting:

- [ ] `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` exits `0` and prints a concise confirmation to `stderr`.
- [ ] `wc -c out/entry.txt` prints `125` (exact 125 UTF-8 bytes, no trailing newline).
- [ ] `sha256sum out/entry.txt` prints `15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132`.
- [ ] `python3 -c` gate check confirms UTF-8 text, single line (no `\n` or `\r`), non-whitespace, and character length within `1..140` (`125`).
- [ ] Protected files (`LICENSE`, `README.md`, `.makefun/owner.json`, `.gitignore`) are completely unchanged from commit `20354ac`; the kit directory is untouched; `out/` is not committed.
- [ ] `plan.md` and `main.py` are cleanly committed to the repository.
- [ ] Kit pre-submit check passes with exit code `0`:
  ```sh
  node cli/makefun.mjs check \
    --kit /home/mika/workspace/vivlos/misc/makefun/kits/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35-kit \
    --repo /home/mika/workspace/vivlos/misc/makefun/entry-late-work-excuse \
    --transcripts <file>
  ```

---

## 6. Risks & Fallback

| Risk | How It Could Happen | Guardrail / Detection | Fallback |
| --- | --- | --- | --- |
| **Newline slipping into output text** | Accidental `\n` inside `EXCUSE_LINE`, using `print()` / `write_text()` with a trailing newline, or stray line ending. | Strip and assert `raw.strip() == raw`, assert `"\n" not in text and "\r" not in text`, write raw bytes via `write_bytes()`, and re-read to assert `not written.endswith((b"\n", b"\r"))`. Caught immediately by `wc -c` (`126` instead of `125`) and `sha256sum`. | Fix the string constant or binary write call, re-run `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`, and re-verify `125` bytes. |
| **SHA-256 mismatch** | Typo, missing space across the split string literal, or non-ASCII punctuation replacing ASCII characters. | Assert `hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256` both pre-write and post-write, failing loudly on `stderr` with exit code `1`. | Compare `EXCUSE_LINE` character-by-character against Section 1, fix the discrepancy, and re-verify `sha256sum out/entry.txt`. |
| **140-character gate failure** | Accidentally altering text or appending metadata so output exceeds `140` chars or becomes empty/whitespace. | `125` characters sits safely inside `1..140` (15 chars of headroom). Enforced by `1 <= len(text) <= 140` assertion in `main.py` and the standalone `python3 -c` check. | Keep the locked 125-character excuse verbatim; never append extra text to `entry.txt`. |
| **Wrong output path** | Hardcoding local `out/entry.txt` (breaks grader expecting `/output/entry.txt`) or hardcoding `/output/entry.txt` (breaks local unprivileged runs). | Honour `MAKEFUN_OUTPUT_DIR` when non-empty, default to `/output` when unset or blank, and create parent directories with `mkdir(parents=True, exist_ok=True)`. | Test both `MAKEFUN_OUTPUT_DIR=out` and empty-env path resolution logic (`Path("/output") / "entry.txt"`) before committing. |
| **Daily submission cap (5/UTC day) & `Force_Last` blind rounds** | Submitting repeatedly while debugging, wasting daily quota or overwriting a valid entry with a broken latest submission before a round cutoff. | Run every local check (`wc -c`, `sha256sum`, `python3 -c`, `git status`, `makefun.mjs check`) to 100% pass first, then **submit once** ahead of the `2026-12-25T04:16:06.000Z` round cutoff and `2026-12-26T08:10:00Z` deadline. | If a submission is refused at intake, fix every reported check locally and re-pass `makefun.mjs check` before using another slot; if an earlier graded submission needs to be kept as final, pin it with `node cli/makefun.mjs final u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35 <submission_id>`. |
| **Transcript gate or protected-file drift** | Single-write `main.py` failing `thinking_revised` (`min_file_writes 2`), or accidental edit to `README.md` / `LICENSE` / `.makefun/owner.json`. | Revise `main.py` across at least 2 assistant write/edit turns (with >=5 assistant text/thinking turns total) and run `git diff 20354ac -- LICENSE README.md .makefun/owner.json .gitignore` before committing. | Restore protected files with `git checkout 20354ac -- LICENSE README.md .makefun/owner.json .gitignore`; make a genuine refinement edit to `main.py` before bundling transcripts. |
