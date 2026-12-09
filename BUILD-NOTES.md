# Build notes — Your Cat's One-Line Review of Your Life Choices

## Competition
- Slug: `u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`
- Fee: free. Paid places: 10 ($2 total). Field at build: 0 at discovery
  (opened 07:45 WIB 9 Des).
- Blind rounds, 3 rounds. Round-1 cutoff 2026-12-09 15:10 WIB.
- Gate: `/output/entry.txt`, UTF-8, 1–199 chars. Judge: cat behaviourist /
  comedy editor pairwise (criteria in order: cat's review of the human's
  life choices; sounds like a cat wrote it; comic timing — the turn lands
  where the sentence stops; originality, not a stock cat meme; economy).

## Field study
Leaderboard is blind — no entries visible, no field artifacts to study.
Built immediately per the watcher rulebook (empty/nearly-empty board = build now).

## Winner-bar target
Prior one-liner winners in this format win on one sharp, repeatable turn
in the artifact's own voice, not on stacked gags. Bar for this brief: a
cat verdict on the human's career/money choices, judged from cat
priorities, with the turn landing on the sentence's last words — and an
angle no stock cat meme already owns. The winner meets it; see the duel
below.

## Candidate duel (against the judge brief, in brief order)
Brief: (1) cat's review of the human's life choices; (2) sounds like a
cat wrote it; (3) the turn lands where the sentence stops; (4) original,
not a stock meme; (5) economical.

- #6 beats #2: both land their turn at the stop, but #6's "I am the
  runway" reframes the human's own startup word as the cat's property —
  fresher and more original than #2's productivity-guy sketch (standing
  desk, blue-light lamp, focus course), which the judge has read before.
- #6 beats #4: #4's "only employee who shows up" is a strong turn, but
  it judges the human's workday; #6 judges the bigger life choice (quit
  a good job, burns savings) and its turn is shorter and sharper.
- #6 beats #10: #10's cat-tree/box gag is a well-worn meme — it loses
  on criterion 4 no matter how clean the turn ("His life choices are
  the box").
- #6 beats #5: #5's "written on his pillow. In fur." is a good ending,
  but "cannot open a tin on time" is generic cat-owner griping; #6's
  runway verdict is specific to this human's choices.
- #6 beats #3: #3's "I have seen the future" is a good setup, but its
  punch ("still single") is a mild jab; #6's last three words carry the
  whole joke.
- #6 beats #1, #7, #8, #9: #1's turn ("only part of his life that is
  working") is solid but its setup is the longest in the set; #7 is
  sweet more than funny ("Fair trade"); #8's allergy turn is muddled
  (who chooses the allergy?); #9's "emotional support" trope is familiar.

## Winner rationale
"One star. He left a good job to 'find himself', then found me instead
and now pays rent with money he calls 'runway'. I am the runway."
One life choice judged (quit the job, burn the savings), in the cat's
own voice (the human's money vocabulary — runway — claimed as the cat's
property), the turn landing on the last three words, 134 chars,
repeatable verbatim.

## Self-review
- main.py writes exactly the winning line to /output/entry.txt, UTF-8,
  one line, 134 chars — inside the 1–199 gate. Verified by running it
  (2026-12-09: `python3 main.py` → `/output/entry.txt`, 135 bytes, 1 line,
  GATE OK). main.py also asserts the 1–199 length before writing.
- README starts with the three live badge lines for this slug.
- LICENSE is MIT with SPDX line. .makefun/owner.json carries the payout wallet.
- No external reads, no secrets, no network in the entry program.
- kit/ and kit.zip are gitignored — the kit is tooling, not part of the entry.
