# F.I.L. FOODS — video script

**Length:** about 8 minutes (inside a 5–10 minute cut).  
**On screen:** the app on sample data for the demo, then this deck for the checklist and the benchmark.  
**Delivery route:** leave it out. Do not open the rider brief.

| Time | Speaker | Slides |
|---|---|---|
| 0:00–0:55 | Jetrick M. Roxas, Project Leader | 1–2 |
| 0:55–2:45 | Hanna Joy L. Argueza, Tester | 3–4, live app |
| 2:45–3:40 | Lourdes Jed R. Villanueva, Designer | 5, live app |
| 3:40–7:25 | Michael Angelo C. Gamet, Lead Programmer | 6–10 |
| 7:25–8:00 | Jetrick M. Roxas | 11 |

The search and meal numbers come from `docs/benchmarking/FIL_Foods_Algorithm_Benchmark.ipynb`. Do not add System Usability Scale scores. Those forms are still blank. “Suggest a day of meals” is on the Menu, collapsed under the meal list: Daily nutrition targets, then the button. This cut does not open the delivery brief. The written checklist still includes Dijkstra for that screen.

Read the SAY lines. ON SCREEN is the recording, not extra narration.

---

## 0:00 – 0:55  Open — Jetrick

**ON SCREEN:** Slide 1, then slide 2. Hold still.

**SAY:**

F.I.L. FOODS is a meal service app. Food Is Life. One account places meals for one recipient. On a family account, the person who signs in and the person who eats are not the same person.

This video has three parts. Hanna walks through the app. Lourdes shows the search boxes. Michael Angelo, our lead programmer, maps each feature to an algorithm and reads the benchmark. I will close.

Hanna starts on the customer app. Lourdes stays on the searches. Michael takes the checklist and the numbers.

---

## 0:55 – 2:45  App demo — Hanna

### Customer

**ON SCREEN:** Sign in on sample data. Land on Home. Show the four tabs: Home, Meals, Orders, Account. Then open Meals. Scroll one meal that is available, then one that an allergy has disabled. Pause on the explanation. Slide 3 can sit beside this if you are picture-in-picture; otherwise cut the slide and show the phone.

**SAY:**

The customer has four tabs. Home, Meals, Orders, and Account. Staff is a different door on the same app: Admin, Dietitian, Kitchen, and Delivery. Each role only sees its own work.

Meals follow the recipient, not a generic cart. If a dish contains an allergen on the profile, that dish is disabled, and the screen says why. Preferences sort what is left. The account holder still places the order.

### The path of one order

**ON SCREEN:** Start an order far enough to show one meal time, then Delivery or Pickup. Do not finish a payment. Do not open a delivery route. Then the kitchen orders list. Point at food, first name, and order ID. Do not open an address.

**SAY:**

An order is one meal per meal time, then pickup or delivery. A dietitian reviews it before the customer pays. The kitchen does not receive an unpaid order. Pickup finishes when the kitchen marks it collected.

Kitchen sees the food, a first name, and the order ID. The address is not on that list. Allergies are on the detail, before they cook.

Lourdes will type in the search boxes.

---

## 2:45 – 3:40  Search on screen — Lourdes

**ON SCREEN:** Orders. Open Search. Type `carols`. Show Carlos Reyes. Clear it. Type `00359`. Show that order `00349` does not appear. Then Help, then FAQ. Type `pasword`. Show the password question. Slide 5 is the cue card if you need it in the edit.

**SAY:**

Orders search forgives a swapped name. I typed carols. Carlos comes back. The same box does not forgive a wrong digit. 00359 does not find 00349. Order numbers and tracking numbers are never spelling-corrected.

Help uses the same search. Pasword, missing the s, still finds the password question. An exact hit is listed above a typo.

These are the features. Michael will say which algorithm each one uses.

---

## 3:40 – 5:25  Checklist — Michael Angelo

**ON SCREEN:** Slide 6, then slide 7. Point at the row you are on.

**SAY:**

Search and the day of meals each have a simple baseline and the version the app keeps. Cleaning the text is not one of them. Before any comparison, the app lowercases, strips accents, and collapses spaces. Ána and ana are the same word. That step runs first, and it is not an algorithm. The written checklist has a sixth row, Dijkstra, on the delivery brief. This cut does not open that screen.

| Feature on screen | Algorithm | What the app does with it |
|---|---|---|
| FAQ and customer order search, exact hit | 1. Substring match | Letters must appear in order. `password` is found. `pasword` is not. Exact hits sort above typos. Meal search and Admin orders do not use this whole-string check. Their exact tier is an equal word inside the OSA matcher. |
| Tests and the notebook only | 2. Levenshtein distance | Insert, delete, or replace. A swap of two neighbours costs 2. No screen calls it. |
| Meals search, Orders search, Help → FAQ, Admin → Orders | 3. Optimal String Alignment | Same three edits, plus a neighbour swap at cost 1. `carols` to `carlos` is 1. This is the typo tier. |
| Tests and the notebook only | 4. Greedy equal-share | Each meal time picks the dish closest to an equal share of the day. Can break the calorie or fat ceiling. |
| Menu → Daily nutrition targets → “Suggest a day of meals” | 5. Exhaustive search | Tries every combination of one meal per slot and keeps the best plan inside the calorie and fat ceilings. The panel starts collapsed. |
| Delivery order brief (not in this cut) | 6. Dijkstra | Shortest path on a six-stop sample. Hub to Juan is Hub, West, Juan, 2.5 km. |

The typo budget is fixed. Zero mistakes on a word of one or two letters, one mistake on three to five letters, two mistakes on six or more. Meal search uses its own budget: one mistake, or two once the word has five letters.

A short name is where Levenshtein and Optimal String Alignment split. Jhon to John is a swap. The word is four letters, so only one mistake is allowed. Optimal String Alignment finds John. Levenshtein scores that swap as two and misses it. On Carlos, both still pass, because the name is six letters and two mistakes are allowed. The screens keep the one-mistake count.

---

## 5:25 – 6:05  The day of meals — Michael Angelo

**ON SCREEN:** Slide 8. Two plans, side by side.

| | Breakfast | Lunch | Dinner | Totals | Inside the ceilings? |
|---|---|---|---|---|---|
| Greedy | Tapsilog | Chicken Adobo | Pork Sinigang | 1,845 kcal, 91 g protein, 64 g fat | No. Over calories and fat. |
| Exhaustive | Tapsilog | Chicken Adobo | Grilled Bangus | 1,785 kcal, 101 g protein, 60 g fat | Yes. Protein target met. |

**SAY:**

The day planner is the other pair. Greedy picks each slot alone. Exhaustive search looks at the whole day.

The day is 1,800 kilocalories, 90 grams of protein, 60 grams of fat, three slots. Greedy’s score looks slightly better if you only add the differences. Its plan is 1,845 kilocalories and 64 grams of fat. That breaks both ceilings. Exhaustive search tries all eight combinations and keeps Tapsilog, Chicken Adobo, and Grilled Bangus: 1,785 kilocalories, 101 grams of protein, 60 grams of fat. Feasibility is ranked first, so a plan that fits is never worse than a plan that does not.

The solver is in the code and in the tests. On the Menu, under the meals, open Daily nutrition targets and press Suggest a day of meals. The panel starts collapsed. The benchmark still measures it.

---

## 6:05 – 7:25  Benchmark — Michael Angelo

**ON SCREEN:** Slide 9. The bars read 20, 26, 26.

**SAY:**

The notebook is a Python port of the same functions. It does not run inside the phone. Acceptance cases and timing runs are separate. The acceptance set is five sample orders and nine FAQ entries. Timing uses generated names, seed 20261112, and it is not production traffic.

On 26 order searches where the workbook says what should come back, substring passes 20. It misses the typos. Levenshtein passes 26. Optimal String Alignment passes 26. On the FAQ, substring passes 4 of 7. Both distance counts pass 7 of 7.

FAQ and customer orders still run substring first. An exact hit is cheaper, and it is listed above a typo. Optimal String Alignment runs when that exact tier misses. Meal search and Admin orders use an equal-word check inside the OSA matcher, then the same typo tier.

**ON SCREEN:** Slide 10. 27.9 ms, 115.2 ms, 152.6 ms. OSA is the one you highlight.

**SAY:**

Speed is the other axis. One query, Santoz, against 10,000 synthetic names, median of five trials after a warm-up. Substring is 27.9 milliseconds. Levenshtein is 115.2. Optimal String Alignment is 152.6. The extra check is the neighbour swap, one more look in the same table. Peak memory for the two distance counts is almost the same, about 139 kilobytes on that Python run.

We did not keep Optimal String Alignment because it is faster. It is slower than both baselines. We kept it because the specification counts a swapped pair as one typing mistake, and that is the case the short name exposes.

On larger synthetic menus the time gap is the cost of that guarantee. At four meals per slot, 64 combinations, exhaustive search takes about 0.2 milliseconds and greedy takes about 0.03. At 24 meals per slot, 13,824 combinations, exhaustive search takes about 57 milliseconds and greedy stays under a fifth of a millisecond. Three slots and a real menu stay small. For this app, three slots is the day, and the exact feasible plan is the one we keep.

---

## 7:25 – 8:00  Close — Jetrick

**ON SCREEN:** Slide 11. Hold.

**SAY:**

Substring finds the exact text and runs first. Optimal String Alignment repairs the typo, including one swapped pair, and that is what the search boxes use. Exhaustive search is the day of meals that stays inside the calorie and fat ceilings. The baselines are there so the comparison is honest. They are not what the screens call.

---

## Shot list

Record in this order. Cut the gaps in the edit.

1. Slide 1, then slide 2. Jetrick. (open)
2. Sign-in or Home, four tabs visible.
3. Meals, one enabled dish and one allergy block.
4. Order flow only as far as meal time and Delivery or Pickup. No payment. No route.
5. Kitchen list: food, first name, order ID.
6. Orders search: `carols` → Carlos, then `00359` with no match on `00349`. Lourdes.
7. Help → FAQ: `pasword` → password question.
8. Slide 6, checklist.
9. Slide 7, the swap and the typo budget.
10. Slide 8, the two meal plans.
11. Slide 9, acceptance bars: 20, 26, 26.
12. Slide 10, timing: 27.9 / 115.2 / 152.6 ms.
13. Slide 11, close. Jetrick.

Sample data is enough. Say so if the phone shows a demo banner. The search code is the same code the tests call.
