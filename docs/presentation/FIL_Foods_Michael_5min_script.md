# Algorithms and the benchmark — 5-minute report

**Speaker:** Michael Angelo C. Gamet, Lead Programmer  
**Slides:** `FIL_Foods_Michael_5min.pptx` (speaker notes match this script)  
**Leave out of this talk:** the delivery route. The written checklist includes it as Dijkstra. Do not open the rider brief in these five minutes.

Read at a steady pace. The times assume about two and a half minutes per page of this script.

---

## 0:00 – 0:20  Title

F.I.L. FOODS uses five algorithms in this report. Search and the day of meals each have a baseline, and a version the app keeps. I will map each feature, then read what the benchmark measured.

## 0:20 – 1:25  Feature to algorithm

Cleaning the text is not one of them. Before any comparison, the app lowercases, strips accents, and collapses spaces. Ána and ana are the same word. That step runs first.

Substring is the exact tier of FAQ search and customer order search. password is found. pasword is not. Exact hits are listed first. Meal search and Admin orders do not use that whole-string check. Their exact tier is an equal word inside Optimal String Alignment.

Levenshtein is the baseline. A swap of two neighbours costs two. No screen calls it.

Optimal String Alignment is what the search boxes keep. carols to carlos is one. That is Meals search, Orders search, Help, FAQ, and Admin orders.

Greedy equal-share is the meal baseline. Each slot picks alone, and the day can break a ceiling.

Exhaustive search tries every combination and keeps the best plan inside the calorie and fat ceilings. On the Menu, open Daily nutrition targets, then Suggest a day of meals. The panel starts collapsed. The benchmark still measures it.

## 1:25 – 2:20  The short name

The typo budget is fixed. Zero mistakes on a word of one or two letters, one mistake on three to five letters, two mistakes on six or more. Meal search uses its own budget: one mistake, or two once the word has five letters.

Jhon to John is a swap. The word is four letters, so only one mistake is allowed. Optimal String Alignment finds John. Levenshtein scores that swap as two and misses it. On Carlos, both still pass, because the name is six letters and two mistakes are allowed. The screens keep the one-mistake count.

Order numbers and tracking numbers never enter this check. 00359 does not find 00349.

## 2:20 – 3:05  The day of meals

The day is 1,800 kilocalories, 90 grams of protein, 60 grams of fat, three slots. Greedy picks each slot alone. Its plan is Tapsilog, Chicken Adobo, and Pork Sinigang: 1,845 kilocalories and 64 grams of fat. That breaks both ceilings.

Exhaustive search tries all eight combinations and keeps Tapsilog, Chicken Adobo, and Grilled Bangus: 1,785 kilocalories, 101 grams of protein, 60 grams of fat. Feasibility is ranked first, so a plan that fits is never worse than a plan that does not.

## 3:05 – 3:50  What passed

The notebook is a Python port of the same functions. It does not run inside the phone. The acceptance set is five sample orders and nine FAQ entries. Timing uses generated names, seed 20261112. It is not production traffic.

On 26 order searches, substring passes 20. It misses the typos. Levenshtein passes 26. Optimal String Alignment passes 26. On the FAQ, substring passes 4 of 7. Both distance counts pass 7 of 7.

FAQ and customer orders still run substring first. An exact hit is cheaper, and it is listed above a typo. Optimal String Alignment runs when that exact tier misses. Meal search and Admin orders use an equal-word check, then the same typo tier.

## 3:50 – 4:40  What it cost

One query, Santoz, against 10,000 synthetic names, median of five trials after a warm-up. Substring is 27.9 milliseconds. Levenshtein is 115.2. Optimal String Alignment is 152.6. Peak memory for the two distance counts is almost the same, about 139 kilobytes.

We did not keep Optimal String Alignment because it is faster. It is slower than both baselines. We kept it because the specification counts a swapped pair as one typing mistake, and that is the case the short name exposes.

At four meals per slot, exhaustive search takes about 0.2 milliseconds and greedy takes about 0.03. At 24 meals per slot, exhaustive search takes about 57 milliseconds and greedy stays under a fifth of a millisecond. Three slots is the day, and the exact feasible plan is the one we keep.

## 4:40 – 5:00  Close

Substring finds the exact text on FAQ and customer order search, and it runs first there. Optimal String Alignment repairs the typo, including one swapped pair, and that is what the search boxes use. Exhaustive search is the day of meals on the Menu, and it stays inside the calorie and fat ceilings. The baselines are there so the comparison is honest. They are not what the screens call. Dijkstra is on the checklist, on the delivery brief, and it is outside this five minutes.
