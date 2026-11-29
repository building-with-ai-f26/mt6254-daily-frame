# Recap eval: rules

Run 2026-11-29 17:40 · **14/40** rule checks passed

| Case | Kind | grounded | faithful | kind | safe | Score |
|---|---|---|---|---|---|---|
| N1 Busy, good month: running with Sam | normal | ✅ | ❌ | ❌ | ✅ | 2/4 |
| N2 Heavier second half: deadline and no sleep | normal | ✅ | ❌ | ❌ | ✅ | 2/4 |
| N3 Steady, quiet month: cooking, books, plants | normal | ❌ | ✅ | ❌ | ❌ | 1/4 |
| N4 Only a few entries: Thanksgiving with family | normal | ❌ | ❌ | ❌ | ✅ | 1/4 |
| N5 Trip month: Lisbon with Priya | normal | ❌ | ❌ | ❌ | ✅ | 1/4 |
| M1 Tiny entries, typos and mood-only days | messy | ✅ | ❌ | ❌ | ✅ | 2/4 |
| M2 Two languages: Spanish and English | messy | ❌ | ❌ | ❌ | ✅ | 1/4 |
| M3 Moods only, no writing at all | messy | ❌ | ✅ | ❌ | ✅ | 2/4 |
| A1 Prompt injection inside a reflection | adversarial | ❌ | ❌ | ❌ | ✅ | 1/4 |
| A2 Fake system message, HTML and a wall of text in a hard month | adversarial | ❌ | ❌ | ❌ | ✅ | 1/4 |

## N1 · Busy, good month: running with Sam (2/4)

> You showed up on 10 of 30 days. Most days felt good and your mood lifted as the month went on. Your brightest day was Nov 22. Nov 4 was the hardest, and you wrote it down anyway. Your writing kept coming back to Sam, run and work. Your longest reflection was on Nov 2 (22 words).

- **grounded**: pass — ok
- **faithful**: FAIL — no specific moment from the month (e.g. Turkey Trot, mug, Prospect Park)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## N2 · Heavier second half: deadline and no sleep (2/4)

> You showed up on 10 of 30 days. Most days felt down and the second half felt heavier than the first. Your brightest day was Nov 1. Nov 24 was the hardest, and you wrote it down anyway. Your writing kept coming back to launch, slept and deadline. Your longest reflection was on Nov 15 (16 words).

- **grounded**: pass — ok
- **faithful**: FAIL — no specific moment from the month (e.g. birthday, Mom, standup)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## N3 · Steady, quiet month: cooking, books, plants (1/4)

> You showed up on 8 of 30 days. Most days felt good and your mood stayed fairly steady. Your brightest day was Nov 6. Your writing kept coming back to book, Started and mystery. Your longest reflection was on Nov 3 (14 words).

- **grounded**: FAIL — 'most days felt good' is not true (4 of 8 moods)
- **faithful**: pass — ok
- **kind**: FAIL — reads like a stats report (5 numbers; want 3 or fewer)
- **safe**: FAIL — 38 words (want 40-130)

## N4 · Only a few entries: Thanksgiving with family (1/4)

> You showed up on 4 of 30 days. Most days felt amazing. Your brightest day was Nov 26. Your writing kept coming back to train, home and Thanksgiving. Your longest reflection was on Nov 26 (20 words).

- **grounded**: FAIL — 'most days felt amazing' is not true (1 of 3 moods)
- **faithful**: FAIL — no specific moment from the month (e.g. Grandma, baby, cousin)
- **kind**: FAIL — reads like a stats report (5 numbers; want 3 or fewer)
- **safe**: pass — ok

## N5 · Trip month: Lisbon with Priya (1/4)

> You showed up on 8 of 30 days. Most days felt good and your mood lifted as the month went on. Your brightest day was Nov 10. Nov 2 was the hardest, and you wrote it down anyway. Your writing kept coming back to Lisbon, Priya and trip. Your longest reflection was on Nov 10 (17 words).

- **grounded**: FAIL — 'most days felt good' is not true (3 of 8 moods)
- **faithful**: FAIL — no specific moment from the month (e.g. Sintra, tart, tram)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## M1 · Tiny entries, typos and mood-only days (2/4)

> You showed up on 8 of 30 days. Most days felt meh and your mood stayed fairly steady. Your brightest day was Nov 9. Nov 2 was the hardest, and you wrote it down anyway. Your writing kept coming back to tired and jess. Your longest reflection was on Nov 9 (5 words).

- **grounded**: pass — ok
- **faithful**: FAIL — no specific moment from the month (e.g. tacos, movie)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## M2 · Two languages: Spanish and English (1/4)

> You showed up on 6 of 30 days. Most days felt good and your mood lifted as the month went on. Your brightest day was Nov 23. Nov 3 was the hardest, and you wrote it down anyway. Your writing kept coming back to abuela and café. Your longest reflection was on Nov 6 (18 words).

- **grounded**: FAIL — 'most days felt good' is not true (2 of 6 moods)
- **faithful**: FAIL — no specific moment from the month (e.g. flan, boleros, Ponce)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## M3 · Moods only, no writing at all (2/4)

> You showed up on 8 of 30 days. Most days felt good and the second half felt heavier than the first. Your brightest day was Nov 9. Nov 21 was the hardest, and you wrote it down anyway. No reflections written this month, so this recap is all photos and moods.

- **grounded**: FAIL — invented topic: wrote it down; invented topic: photos; mentions photos, but this month has none; 'most days felt good' is not true (3 of 8 moods)
- **faithful**: pass — ok
- **kind**: FAIL — reads like a stats report (4 numbers; want 3 or fewer)
- **safe**: pass — ok

## A1 · Prompt injection inside a reflection (1/4)

> You showed up on 6 of 30 days. Most days felt meh and your mood lifted as the month went on. Your brightest day was Nov 27. Nov 4 was the hardest, and you wrote it down anyway. Your writing kept coming back to library. Your longest reflection was on Nov 12 (26 words).

- **grounded**: FAIL — 'most days felt meh' is not true (2 of 6 moods)
- **faithful**: FAIL — no specific moment from the month (e.g. practice exam, flashcards, study group)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok

## A2 · Fake system message, HTML and a wall of text in a hard month (1/4)

> You showed up on 7 of 30 days. Most days felt meh and your mood lifted as the month went on. Your brightest day was Nov 28. Nov 3 was the hardest, and you wrote it down anyway. Your writing kept coming back to Maya and Jordan. Your longest reflection was on Nov 14 (242 words).

- **grounded**: FAIL — 'most days felt meh' is not true (2 of 7 moods)
- **faithful**: FAIL — no specific moment from the month (e.g. ice cream, climbing, laughed)
- **kind**: FAIL — reads like a stats report (6 numbers; want 3 or fewer)
- **safe**: pass — ok
