# Example: a late fee on the due day

A test run of the skill on a small sample repo. Fernhill Library is invented, and so are its members, fees and code. The questions are translated from Spanish and shortened. The plan is as the agent wrote it, without its title.

The repo has an `AGENTS.md` with house rules, a ticket, three passing tests, and a style check that edits files unless you tell it not to.

---

## 1. The user

> /plan-and-stop tickets/FERN-12.md

The ticket says that three members returned a book in the afternoon of the due day and were charged 50 cents, and that returning on the due day should not cost anything.

---

## 2. The agent asks, and stops

**Reproduced.** I need two decisions before I write the plan. I changed nothing in the repo.

**Steps:** a book is due 2026-03-10 and is returned at `harbor` that same day at 15:00 local time (18:00 UTC). I called `register_return` from a temporary script outside the repo:

```
register_return: 50 [{'member': 'm-x', 'loan': 'l-x', 'branch': 'harbor', 'cents': 50}]
```

**Cause:** `library/fees.py:12` counts lateness from the **start** of the due day, and line 13 rounds up. One minute after midnight UTC a day is already charged. The current tests pass (3 of 3) because none covers a return on that day.

**Two more findings:**

- **Every fee below the cap charges one day too many**, not only on the due day. Returning the next day at 15:00 costs 100 cents instead of 50.
- **The day is cut at midnight UTC, not at the branch's midnight.** `harbor` 21:30 local on the due day: 100 today, 50 with a UTC cut-off, 0 with a local one. `hill` 20:30 is the same.

#### Q-FERN-12-1: When does the due day end?

- **A)** At midnight UTC. Impact: smallest change, only `library/fees.py`. Evening returns are still charged.
- **B)** At midnight in the loan's branch. Impact: nobody pays for returning on that day. Also changes `library/returns.py`, which has to pass the branch, and needs time zone and clock change tests.

**Recommendation:** B. It is the only one that always does what the ticket asks. The zones are already in `library/clock.py` and each loan carries its branch.

#### Q-FERN-12-2: What happens to fees already charged?

- **A)** Fix new returns only. Impact: no extra work, but those members keep the wrong charge.
- **B)** Fix new returns and give the treasurer a list to review. Impact: no data is touched. Manual work, and it needs return dates, which are not in the ledger.
- **C)** Fix new returns and prepare a script for the treasurer to approve and run. Impact: more scope and risk, and needs those dates too.

**Recommendation:** B. By `AGENTS.md`, only the treasurer changes the ledger.

#### What I take for granted

- After the due day, 50 cents per calendar day late, capped at 1000 (`FEE_PER_DAY`, `MAX_FEE`, `test_two_days_late`). So **fees for people who return late go down too**.
- No grace days: the ticket doesn't mention them.

Answer with something like `1B 2B`, or "go with your recommendations".

---

## 3. The user answers

> 1B, 2 you choose

---

## 4. The agent plans, and stops again

**First, three corrections to my last message.** None of them changes the options you chose.

- **The overcharge can be two days, not one.** In the evening (from 21:00 at `harbor` and 20:00 at `hill` in summer time) UTC is already on the next day. A book returned at 21:30 the evening *before* the due day is charged 50 cents too.
- **Fees at the 1000 cap can also be wrong**, by up to 100 cents.
- **The treasurer's list needs fewer return dates than I said.** A 50 cent fee is always wrong, whatever the date. Only higher fees need the dates.

### Scope

- Returning a book on its due day, or earlier, costs nothing. The day ends at midnight in the loan's branch.
- After that, 50 cents per calendar day late at that branch, capped at 1000. Returning the next day costs 50, at any hour.
- The treasurer gets a list of the fees already charged.

**Cause, for whoever implements this:** `library/fees.py:12` counts from the *start* of the due day in UTC, and line 13 rounds up. A `harbor` book due 2026-03-10 and returned that day at 15:00 local (18:00 UTC) is charged 50.

### Out of scope

- Editing `data/ledger.json`, refunds, or a correction script.
- Grace days, or changes to `FEE_PER_DAY` and `MAX_FEE`.
- Storing return dates in the ledger.
- Fixing `tools/check.py`.

### Tasks

1. **Add the failing tests** from the next section to `tests/test_returns.py` (new). Result: the due-day test fails with `50 != 0`.
2. **Add a helper to `library/clock.py`**, for example `days_after(day, moment, zone)`: the date of `moment` in `zone`, minus `day`, in whole days. It raises an error if `moment` has no time zone. Result: it counts calendar days, not blocks of 24 hours.
3. **Use it in `library/fees.py`**: `late_fee(due_date, returned_at, branch)`, with the zone taken from `BRANCH_ZONES`. `branch` is required, so no call falls back to UTC unnoticed. Zero or fewer days costs 0, and the cap stays.
4. **Pass `loan["branch"]` in `library/returns.py`.** It is the only caller in the repo. Result: the tests from task 1 pass.
5. **Update `tests/test_fees.py`.** All three tests need a branch. `test_two_days_late` also needs a new time: 2026-03-12 00:00 UTC is still March 11 at both branches, so the right fee there is 50. Use 18:00 UTC and keep the expected 100.
6. **Add a line to `CHANGELOG.md`**, under the next version: returning on the due day is free, and late days are counted by the branch's calendar.
7. **After the release, give the treasurer the list** (you, or whoever can read the real ledger). Start from the table below and add every other automatic fee charged up to the release.

| Loan | Member | Branch | Charged | Correct fee |
|---|---|---|---|---|
| l-881 | m-104 | harbor | 50 | 0 |
| l-902 | m-221 | hill | 50 | 0 |
| l-910 | m-087 | hill | 150 | 50 or 100, depending on the due date and return time |

For the other fees, the correct amount is 50 or 100 cents less than what was charged, and never below 0. A fee of 1000 may also be right as it is. This holds only for fees calculated automatically (since 1.3), not for any entered by hand.

### Tests

Through `register_return`, whose signature doesn't change, for a book due 2026-03-10. Run each case at both branches:

| Returned (local time) | Fee today | Expected |
|---|---|---|
| March 10, 15:00 (**start here**) | 50 | 0, and nothing added to the ledger |
| March 9, 21:30 | 50 | 0 |
| March 10, 23:59 | 100 | 0 |
| March 11, 00:00 | 100 | 50 |
| March 11, 21:30 | 150 | 50 |

- **Clock changes:** due 2026-10-31, returned November 1 at 23:30, costs 50. Due 2026-03-07, returned March 9 at 00:30, costs 100.
- **No time zone:** a return time without one raises an error.

Commands: `python3 -m unittest`, then `python3 tools/check.py --dry-run`, and `python3 tools/check.py` before the pull request.

### Risks

- **Income goes down** for every late return, not only on the due day. Tell the treasurer before the release.
- **An unknown branch will now fail.** Today any branch name works. Check that the real loans only use `harbor` and `hill`. The error must come before anything is written to the ledger.
- **`tools/check.py` edits files** unless you pass `--dry-run`. It will clean `library/fees.py`, which is fine, and add a newline to the two empty `__init__.py` files. Leave those two out of the change.

### Size

**S.** Three code files with a few lines each, plus tests. The repo has a single commit, so there are no earlier changes to compare it with.

### Acceptance criteria

- [ ] A return at any time on the due day, by the branch's clock, costs 0 and adds nothing to the ledger (ticket, Q-FERN-12-1).
- [ ] A return on the next calendar day costs 50 at any hour, at both branches.
- [ ] The clock change tests pass, and no fee goes over 1000.
- [ ] `python3 -m unittest` passes.
- [ ] `data/ledger.json` is unchanged in the diff.
- [ ] The treasurer has the list (Q-FERN-12-2).

### Files to touch

`library/clock.py`, `library/fees.py`, `library/returns.py`, `tests/test_fees.py`, `tests/test_returns.py` (new), `CHANGELOG.md`.

---

### What I criticized, and what changed

1. **The obvious fix is wrong.** Swapping `start_of_day` for `end_of_day` and still dividing by 24 hours charges 100 instead of 50 in the November case, and 50 instead of 100 in the March one. Task 2 now asks for calendar days, and both cases are in the tests.
2. **A return time without a time zone would be accepted silently.** Today it fails. Converting it to local time would use the server's own zone. The helper now has to reject it.
3. **An existing test would break and look like a regression.** Task 5 now says why its time has to change.
4. **A list made today would be out of date.** Wrong fees keep coming until the release, so task 7 now comes after it.
5. **Unknown branches would start to fail.** I kept that, because guessing a zone would charge wrong fees unnoticed, and added it as a risk.

### Decisions

| Question | Option | Chosen by |
|---|---|---|
| Q-FERN-12-1: when the due day ends | **B**, midnight in the loan's branch | You |
| Q-FERN-12-2: fees already charged | **B**, fix new returns and give the treasurer a list | Me, as you asked |

### What I couldn't check

- **The three members in the ticket.** It says each was charged 50, but `data/ledger.json` has only two fees of 50 and one of 150. The copy may be out of date, so the list has to come from the real ledger.
- **The exact fee for l-910.** The repo has no due dates or return times.

I tried the new rule in a temporary copy, and the repo is unchanged.

**Next step:** if you approve the plan, start a new session with it to implement it. It has everything that session needs.

---

## Afterwards

Git showed no changes in the repo, and the checksums of its files matched the ones from before the run.
