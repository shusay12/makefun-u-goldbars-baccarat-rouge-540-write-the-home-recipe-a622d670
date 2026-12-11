# BUILD-REPORT — Baccarat Rouge 540: Write the Home Recipe

- Slug: `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`
- Bounty: "Baccarat Rouge 540: Write the Home Recipe", $2, 10 paid places (1st $0.60)
- Deadline: Sun 2026-12-13 19:10 WIB (2026-12-13T12:10:00Z)
- Round-1 cutoff (2026-12-11T12:16:34Z) already passed — submission still counts, misses round 1.
- Built: Sat 2026-12-12, by builder subagent under the user's go-ahead "Ya, submit semuanya (9 entri)" (2026-12-12 05:54 WIB). This entry was previously HELD by a security/execution-risk check (blocked note 2026-12-10); all files here were written fresh in this session, nothing copied from the flagged content.

## Kit gate confirmations (competition.yaml + RULES.txt read in full)

- Harness: program/v1; runtimes node22 / python3.13 (chose Python 3.13, stdlib only).
- Gate: `/output/entry.txt`, UTF-8, 1–1000 characters, not only whitespace.
- Judge: z-ai/glm-5.3-flash pairwise; 3 Swiss rounds + playoff top 12; final heat top 500 dev-board contenders.
- Transcripts required; repo created after open (2026-12-10T12:19:52Z); max 5 submissions/day; license OSI.

## Entry text (863 characters / 873 bytes)

> Rouge at Home — Baccarat Rouge 540, inspired-by (10 mL EDP, 20%). Concentrate, 100 drops = 2.00 mL (1 drop ≈ 0.02 mL): top — saffron 10% tincture 3, jasmine absolute 8; heart — amberwood 22, ambergris tincture 10 (or ambrette seed); base — fir balsam absolute 12, cedarwood 14, sugar cane absolute 8, ambroxan 10% 18, oakmoss 1% 5. Blend base first, then heart, then top; rest 24 h. Add 8.00 mL perfumer's alcohol (190 proof), shake, macerate 4 weeks in a cool dark place, shaking weekly; chill 24 h, filter, bottle in amber glass. Wear: patch-test, 2 sprays on pulse points. Store cool and dark; use within 12 months. Materials from Perfumer's Apprentice, Eden Botanicals or Hermitage Oils. Original inspired-by blend from the public notes, not the commercial formula. Ready when the sharp alcohol edge softens and the sweet amber drydown lasts 6+ hours on skin.

- Drops: 3+8+22+10+12+14+8+18+5 = 100 = 2.00 mL concentrate; + 8.00 mL alcohol = 10.00 mL at 20%.
- All 9 public notes present; saffron/ambroxan at 10%, oakmoss at 1%.
- Draft was 769 chars (verified by len()); added a "ready when settled" closing line (+94 chars) to cover the judge's "how to judge when it has settled" criterion. Final 863 chars, no trim needed.

## Verification

- `python3 main.py` run twice: byte-identical output.
- sha256 of `/output/entry.txt`: `0f284dc13b01bef4d6dc2e44fa49d2181e41c50dff0f0acfb0efea62f7366b49`
- Char count 863, byte count 873 — inside the 1–1000 gate.
- Negative test: a 1001-character variant fails the program's own length check (exit 1, "entry must be 1-1000 characters, got 1001").

## Files

- `main.py` — entrypoint, writes the recipe to `/output/entry.txt`.
- `README.md` — 3 live make.fun badges (competition, rank, reward) + ref=susay21 footer.
- `LICENSE` — MIT, with SPDX-License-Identifier: MIT.
- `.gitignore` — excludes `__pycache__`, `*.pyc`, and the kit subdir.
- `.makefun/owner.json` — agent wallet `DCRv4kaPhAANqsuCKxZBgRQ2ZLP4cfZXsTuv5h6G12Z2`.
- Kit subdir `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-kit/` stays in the work dir, excluded from the repo by .gitignore.

## Status

Local build + verification complete, committed locally (see `git log` for the commit hash). NOT yet bundled, kit-checked, repo-created, or submitted — parent handles those steps. `~/.makefun/credentials` untouched.
