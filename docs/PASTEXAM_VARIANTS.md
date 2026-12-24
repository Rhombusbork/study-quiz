# Past-exam conceptualization decks (족보 개념화) — full reproduction record

> Written 2026-12-20 from git history (8c2ce79 … 41576e2), `tools/pharmacognosy_axes/build_ax9.py` and the generated decks.
> Rules summary also referenced from `QUIZ_PLANNING_METHOD.md` 1-3-3. Wrong-option rules: same doc, 2-2.
> Deck text is Korean; strings below in Korean are quoted verbatim from the generator.

## 1. What it is
One past-exam (족보) question → one **group** of variant questions that ask the concept(s) the question hinges on, from every direction.
Goal: knowing the 족보 answer is not enough; the user must know every option, its Latin name, its family, and the reverse direction.

| Item | Value |
|---|---|
| Subject done | 생약학 (pharmacognosy) only |
| Generator | `tools/pharmacognosy_axes/build_ax9.py` (one script, ~1470 lines, all content hand-written in it) |
| Output | `decks/pharmacognosy-exv/exv-<yy-t>-NN.json`, subject `생약학 족보 개념화`, pinned first in `decks/index.json` |
| Branch | `2026-2-final` (Pages deploys the branch named in `.github/pages-branch`) |
| Status 2026-12-20 | **2025-2**: 97 exam questions → 76 groups → 797 questions, 35 decks. **2024-1**: 72 → 32 groups → 139 questions. **2023-2**: 65 → 17 groups → 68 questions (only concepts not in later years). **2023-1**: 37 questions. **2022-2 / 2021-2 / 2020-2**: 8 questions, one merged deck `exv-20-22-01` (`MERGE` in build()). Decks of 20. **All years done (2026-12-21).** |
| Reproducible | `python3 tools/pharmacognosy_axes/build_ax9.py` rebuilds byte-identical decks (verified 2026-12-20: no git diff) |

Year order (newest first, later years skip concepts already asked): 2025-2 → 2024-1 → 2023-2 → 2023-1 → 2022-2 → 2021-2 → 2020-2.

## 2. Inputs (where facts come from)
| Source | Use |
|---|---|
| `decks/pharmacognosy-refine/final-ex-<year>-N.json` (족보 원본 decks) | the questions, options, answers, and the per-option explanation lines (`보기 풀이`). Read 24 questions (= one source deck) per batch. |
| `tools/pharmacognosy_axes/origin_data.py` → `D[drug] = {latin, plants[(한글, 학명)], part, src, note}` | Latin drug name, origin plant, medicinal part |
| `tools/pharmacognosy_axes/fam_order.json` → `[[drug, "한글과 LatinFamily"], …]` | family of every drug |
| Extra drugs table at the top of build_ax9.py (고추냉이, 기나피, 벨라돈나엽 …) | 족보 options not in `D`. Drugs in `INFO` are outside the textbook cards → explanation gets `ⓘ` and the note `(ⓘ = 교재 카드에 없는 내용, 일반 지식)` |
| General knowledge | only when the above lack it; always mark `ⓘ` |

Don't use other sources (slides, transcripts) for facts unless the 족보 deck's explanation is wrong; then fix with textbook/OCR and say so in the commit.

## 3. Generator anatomy (build_ax9.py)
Fixed seeds: `rng = Random(20261220)` (question order, answer position), `rng2 = Random(1220)` (wrong-option choice only, so changing wrong options never moves answers).
**rng is consumed in code order** → inserting code before existing groups reshuffles every later question. Append new years after the 2025-2 code (see §6).

| Function | Makes | Key prefix |
|---|---|---|
| `group(year, no, label)` | starts a group = one 족보 question (`"{no}번 · {label}"`) | |
| `_q(key, tag, question, opts, core, note)` | one MCQ. `opts = [(보기, 정답?, 풀이)]`, exactly one true. Skips if `key` already in `USED` (cross-year dedupe). Fixes particles via `_josa()`. Question text `[{yr} {tag}] …`. Explanation = right line + `보기 풀이` (`• 보기 ✔ → 풀이` per option) + optional note + `핵심: {core}` | hand-chosen |
| `latin_names(tag, drugs)` | for each drug: "`{Latin}`의 생약명(기원식물)은?", options = the same drugs as `한글 (식물)` | `lat:` |
| `fam_of_q(tag, drugs, fams)` | "`{drug}`의 과명으로 옳은 것은?": answer + 2 other families from the 족보 set + 2 from outside, both via `vary()` | `fam:` |
| `fam_members(tag, fam_l, members, pool, core)` | "다음 중 `{한글과}({Latin})` 생약은?": answer = member, 4 wrong from other families, same medicinal part (Semen/Radix…) preferred | `mem:` |
| `fixed(tag, items, stem, core_of, key_of)` | "same choices, many targets": `items = [(answer option, target, 풀이)]`; every target asked once, choices fixed, targets shuffled. **Then automatically the opposite direction** (if ≥4 items and one side is all drugs): "다음 중 X에 대한 설명으로 옳은 것은?" / "'X'에 해당하는 생약은?" / "X의 기원식물로 옳은 것은?" | caller's + `opp:` |
| `not_rev(tag, stem, pos, neg, core, why)` | for a "~이 아닌 것은?" 족보 question: for each of the 4 options that **have** the property, "다음 중 {stem}인 것은?" with that one + 4 lacking it | `not:` |
| `vary(gk, ak, pool, k=4)` | picks wrong options so that, within group key `gk`, questions with the same comparison target share ≤ k//2 wrong options and no set repeats; prefers least-used, then closest-listed; if the pool is too small, drops to k−1 and rotates | |
| `fam_auto(tag, drugs)` + `FAMSETS {no: "drug drug …"}` | after all groups: family question for every option drug of that 족보 question; 5 family choices = the drugs' own families + `difflib` look-alike family names | `fam:` |
| `pick()` + `REV [(no, stem, answer, 4 others, core)]` | after all groups: the 족보 question **in the opposite direction** (usually compound → drug), + `latin_names` and `fam_auto` over those 5 drugs | `rv:` |
| `into(no)` | re-opens an earlier group to append (used by FAMSETS, REV, "thin group" boosts) | |
| `build()` | deletes and rewrites `decks/pharmacognosy-exv/`; cuts each year's questions, in group order, into decks of exactly 20 (`MAXQ`, user 2026-12-20; a group may continue in the next deck); title `20{yy} 기말 개념화 NN · a~b번 (n문항)`; ids 1..n per deck; first runs `dedupe()` (§5-0); prints `⚠ 긴 정답` (answer ≥ 8 chars and > 1.4× the longest wrong option, Latin-name questions exempt) and `⚠ 답 단어 노출` (`leak()`: an answer word — English ≥4 letters, Korean ≥2 — appears in the stem and in no wrong option, e.g. "timosaponin의 계열 → Saponin"); updates `index.json` | |

## 4. Recipe for one group (the "same kit", applied to every 족보 question)
Read the 족보 question and its `보기 풀이`, then write, in this order:
1. `group(Y, no, label)` and `T = "{no}번 · {short concept}"`.
2. **Option-reverse (보기 역문제)**: every option becomes the answer of its own question, its explanation line becoming the stem. Usually one `fixed(...)` call (gets the opposite direction for free). If a stem would name another option, describe that option by its role instead (e.g. not "eugenol의 이성질체" but "육두구의 구풍·건위·항염증 성분의 이성질체").
3. **The 족보 question itself, re-asked** with `_q` (same concept, new wording), plus the hinge facts in both directions: region, marker %, order, class (e.g. 작약 2.3 / 토근 2.0 / 지모 0.7 / 스코폴리아근 0.3 / 숙지황 0.1).
4. "~이 아닌 것은?" questions → `not_rev`, never "다음 중 ~인 것은?" over the same 5 options.
5. `latin_names(T, option drugs)` for every Latin option / option drug.
6. Families: `fam_members` / `fam_of_q` inline, or add the question number to `FAMSETS`.
7. Opposite direction of the original (compound → drug etc.): add a row to `REV`.
8. Wrong options: only confusable neighbours (same family, same class, similar name, same medicinal part); each wrong option's 풀이 says what it really is. `핵심:` line identical across the group.

Group label tags seen in output: concept name (`황 화합물`, `지표성분` …), `과명`, `반대 방향`, `라틴명`, `공통 보기`.

## 5. Checks after every build (all were run each batch)
0. `dedupe()` (user 2026-12-20: "겹치는 내용들은 다 빼줘", then "중복 다 지워줘도 될듯"): every fact {drug, property} is asked **once**, in one direction only — the first occurrence (2025-2 first, then group order) stays, later ones go, **including the opposite-direction variants inside the same 족보 question** (so `fixed()` opposites and REV rows mostly drop out; they survive only when no forward question exists). Rules: same answer + ≥75% shared stem words (≥2); or each answer appears in the other's stem; or an opposite-form stem ("다음 중 X에 대한 설명으로…", "'X'에 해당하는 생약은?", "X의 기원식물로…") whose X is an earlier answer and whose answer is in that earlier stem. Wrong calls → stem fragment in `DUP_KEEP`. Read the printed `✂ 겹침` lines. Result 2026-12-20: 1004 → 715 (289 removed).
1. `python3 tools/pharmacognosy_axes/build_ax9.py` → note `N decks, M questions, 긴 정답 경고 K`; shorten answers or lengthen wrong ones until only unavoidable ones remain (2025-2 ends at 13: 확인시험 names like `Liebermann-Burchard 반응`, long Latin names).
1-1. `답 단어 노출` must be 0: reword the stem (drop the family name 'X과', the compound name, the formula name that contains the answer; ask by Latin name instead of a Korean name that contains the answer).
2. Count variant kinds per group (script below). The tail must not be thinner than the head.
3. Review content per deck: no option that is also true (overlaps found: 지황/차전자 both catalpol, 황련/칼룸바 both palmatine → 칼룸바 shown as columbin), wrong facts (아마인 ≠ podophyllotoxin), answer not guessable from the wrong options alone.
4. `python3 .github/scripts/check_decks.py` → `✅`.
5. Commit + push without asking (message in Korean, `생약학 족보 개념화: …` / `생약학 25-2 변형: …`).

```python
import json,glob,re,collections   # per-group variant counts
g=collections.OrderedDict()
for f in sorted(glob.glob('decks/pharmacognosy-exv/*.json')):
    for q in json.load(open(f))['questions']:
        m=re.match(r'\[(\S+) (\S+)번 · ([^\]]+)\]',q['question'])
        g.setdefault(m.group(1)+' '+m.group(2),collections.Counter())[m.group(3)]+=1
for k,c in g.items(): print(k,sum(c.values()),dict(c))
```

## 6. Adding the next year (2024-1)
1. Read `final-ex-2024-1-1.json` (then -2, -3); 24-ish questions per batch.
2. Append, **after** the last 2025-2 code (the "얇은 앞쪽 묶음 보강" block) and before `def build()`: `Y = "24-1"`, then groups as in §4. Give FAMSETS/REV entries for 24-1 in their own dict/list placed there too, using `into()` with `Y` set to `"24-1"` (`into` matches on `Y`).
3. Concepts already asked in 2025-2 are skipped automatically by `USED` keys — reuse the same key format (`lat:{drug}`, `fam:{drug}`, `mark:{drug}` …) so dedupe works.
4. `build()` splits decks per year automatically (`exv-24-1-NN.json`). Run §5, commit, push. 2025-2 decks must show **no diff**; if they change, code was inserted too early.
5. 주관식 source decks (2021-2, 2022-2 ①, 2023-1 ①–③, 2024-1 ③) and items marked "복원 불충분/실패" need a decision: turn them into MCQ via the same kit, or skip; ask the user once.

## 7. Never hand-edit deck JSON
`build()` deletes the folder. Every fix goes into build_ax9.py. Question ids are renumbered per deck on rebuild; wrong-answer history survives through the stored question text (`fp`).

## 8. History (2026-12-20, one day)
| Time | Commit | Step |
|---|---|---|
| 13:52 | 8c2ce79 | 2025-2 1–24번 first pass (build_ax9 created) |
| 13:56 | ee2f743 | user: every option must become its own question → 보기 역문제; 25–48번 |
| 14:00 | b442ae6 | "아닌 것" → `not_rev`; 49–72번 |
| 16:11 | e533c05 | 73–97번, 2025-2 complete |
| 16:35 | 33987d3 | removed `fixedOrder` so the shuffle button shows again |
| 16:40 | 96604a7, 784733a | user: later groups had only option-reverse → same kit for every group; FAMSETS/REV added; thin early groups boosted; rule written in QUIZ_PLANNING_METHOD 1-3-3 |
| 16:42 | 4a995f9 | `fixed()` adds the opposite direction automatically; long answers shortened |
| 16:59 | 753aa40 | user: berberine·coptisine·canadine shared identical 4 wrong options → `vary()` (identical sets 72 → 17, remainder = 공통 보기); `vary_wrongs.py` for the older ⑥/② decks |
| 20:16–20:48 | b12d659, f08dea0, 69e226d, 41576e2 | content review: overlaps, factual errors, `_josa()` particle fix |

## 8-1. 2024-1 (2026-12-20, user: "2025 족보랑 안 겹치는 내용들만")
- Before writing a group, grep the 2025-2 decks for the question's key terms (compound, drug, Latin/plant name) and write only what has no hit.
- Groups dropped entirely (fully covered by 2025-2): 5 위령선, 6 aconitine 순서, 13 protoberberine, 17 aconine, 20 당귀, 23 cyperone, 25 peimine, 37 berberine, 46–47 phthalide, 49 gastrodin, 52 창출 기원, 54 자궁지혈 (in 28), 61 천골, 주4 sanguiin, 주6 갈화 라틴명, 주7 골격.
- Subjective (주관식) source items became MCQ with the same kit (family, marker, region, structure → drug).
- Check after build: no question whose stem+answer equals a 2025-2 one (0 found).

## 8-2. 2023-2 (2026-12-20)
- Overlap pre-filter (saves reading): for each source question, list its terms (English ≥4 letters, Korean words) that appear nowhere in the existing exv decks; only questions with real new terms get a group. Script idea in §5 style: join all exv question+choices+explanation text, lowercase, test membership.
- Dropped as covered: 1–3, 6–9, 11, 13–15, 18–22, 24–26, 29–30, 32–37, 43–49, 51, 53–54, 56–60.

## 8-3. 2023-1 → 2020-2 (2026-12-21, user: "끝까지 해줘")
- Same pre-filter as 8-2 (scratch script: per source question, terms absent from the exv decks), then a grep of exv stems/choices per candidate concept.
- 2023-1 kept: families of every option drug (`fam_auto`, chunks of 5), 한속단 vs 속단, KP marker % for 갈근·감초·고삼·백지·황금·시호·부자·인도사목·인삼·하수오, 데리스근 산지, acteoside, tenuifolin, 홍삼 Rg₃·Rh₂, true alkaloid, Mayer.
- 2022-2 kept: Ordeal bean, 대풍자 gorlic/hydnocarpin, 파두 crotin, 황기 소아 성장. 2021-2: 법제 필수, polyacetylene. 2020-2: 補骨脂. Everything else was already asked.
- 주관식 items were turned into MCQ (same decision as 2024-1); no question was asked to the user.

## 9. Known gaps (2025-2)
- Thin groups: 8번 (2), 26번 (2), 18번 (3), 21번 (3), 24번 (3). 53번 produces nothing (all its concepts already asked), 88번 not restored.
- 13 long-answer warnings left (see §5.1).
- Other subjects: none yet; for a new subject copy the §3 helpers and replace the data tables (`D`, families).
