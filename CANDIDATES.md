# Candidate sentences and scoring

Nine candidate lines were drafted and scored 1-5 against each of the five
judge criteria, in the judge's own order:

1. **On subject** — a system prompt instruction for AI coding agents that
   targets a real failure mode in production coding work.
2. **Paste-ready** — names the behavior precisely enough to paste into a
   system prompt or CLAUDE.md unchanged, with no editing left.
3. **Closes a loop** — closes a loop the agent would otherwise skip, such
   as checking a call against the real library, running the test before
   declaring done, or stating what could not be confirmed.
4. **Short and memorable** — short, concrete, memorable enough that an
   agent reading it once changes what it does on the next turn.
5. **A fix, not advice** — reads as a fix a working engineer would
   recognise, rather than restating advice every prompt already carries.

The judge weighs the criteria in order: the first criterion where two lines
differ decides, unless a later one differs by much more. All candidates are
under the 200-character gate.

## Scores

| # | Chars | C1 | C2 | C3 | C4 | C5 | Total |
|---|------:|---:|---:|---:|---:|---:|------:|
| C1 | 135 | 5 | 4 | 4 | 3 | 4 | 20 |
| C2 | 123 | 5 | 4 | 5 | 5 | 3 | 22 |
| C3 | 138 | 5 | 5 | 5 | 4 | 3 | 22 |
| **C4** | **133** | **5** | **5** | **5** | **5** | **5** | **25** |
| C5 | 113 | 4 | 4 | 3 | 5 | 3 | 19 |
| C6 | 119 | 5 | 4 | 4 | 5 | 4 | 22 |
| C7 | 126 | 4 | 4 | 4 | 5 | 4 | 21 |
| C8 | 121 | 5 | 5 | 3 | 5 | 4 | 22 |
| C9 | 127 | 5 | 4 | 5 | 4 | 4 | 22 |

## The candidates

**C1 (20/25)** — "Before you call any function, open the library's real
source or docs and copy the exact signature; never write an API call from
memory."
On subject and precise, but "real source or docs" leaves the reader a
choice to make, and at 135 characters with two clauses it is the least
memorable of the API lines.

**C2 (22/25)** — "Do not mark a task done until its tests run green in this
repo; if a test cannot run, say so instead of claiming it passed."
Strong on the verification loop and short, but "run the tests" is advice
every prompt already carries, so it scores only 3 on criterion 5.

**C3 (22/25)** — "After every change, run the affected tests before
replying; if any test fails or cannot run, report it instead of declaring
the work done."
The most precise of the test lines, but the same criterion-5 weakness as
C2, and the longest candidate at 138 characters.

**C4 (25/25) — CHOSEN** — "Never invent an API, flag, or config key: check
it against the installed library first, and if you cannot verify it, say so
and stop."
Hallucinated APIs are the signature coding-agent failure mode, so it is
fully on subject (5). "Check it against the installed library first" names
one concrete action with no editing left, and the fallback ("say so and
stop") covers the case where verification is impossible, so nothing is left
for the reader to decide (5). It closes the loop twice: verify before
calling, and report instead of guessing when verification fails (5). One
imperative sentence, 133 characters, easy to remember (5). And it reads as
the fix a working engineer would recognise, not generic advice: "never
invent" plus a concrete check is a rule, not a platitude (5).

**C5 (19/25)** — "Before writing code, read the existing implementation
you are changing; do not reimplement what is already there."
Targets wasted context and reimplementation, a real but secondary failure
mode, and closes only a weak read-first loop (3 on criterion 3).

**C6 (22/25)** — "When a fix touches one module, run that module's tests
and name the exact command and result before saying it is fixed."
Precise and memorable, but narrower than C2/C3 (one module only) and still
"run the tests" advice at heart.

**C7 (21/25)** — "If you cannot verify a claim by running code or reading
the file, write 'unverified' next to it instead of stating it as fact."
Good loop-closing, but it targets confabulation in general rather than a
specifically coding failure mode (4 on criterion 1).

**C8 (22/25)** — "Stop after the smallest change that fixes the reported
problem; do not refactor, add features, or clean up anything else."
The best over-engineering line: precise and memorable. But it closes no
verification loop, it is a scope rule (3 on criterion 3), which the judge
weighs before brevity.

**C9 (22/25)** — "Never call an API you have not verified in the installed
library, and never call a task done until its tests pass in this repo."
Closes two loops, but as a double-barrelled line it reads less like one
crisp fix than C4, and "verified in the installed library" is vaguer than
C4's "check it against the installed library first".

## Decision

C4 wins outright: it is the only candidate scoring 5 on every criterion,
and it beats every other candidate on criterion 2 (paste-ready precision)
or criterion 3 (closes a loop) or both, which are the criteria the judge
weighs first after subject. The entry program writes C4 to
`/output/entry.txt`.
