# Writing structures, reactions and mechanisms

Put these anywhere inside `question`, `choices`, `explanation` strings and a picture appears there.

## 1. Structures `[[smi:SMILES]]`

```json
"question": "다음 화합물의 이름은? [[smi:c1ccccc1O]]"
```

- SMILES examples: ethanol `CCO` · acetic acid `CC(=O)O` · benzene `c1ccccc1` · L-alanine `N[C@@H](C)C(=O)O`
- If options are structures, write `answer` the same way: `"answer": "[[smi:CC(=O)O]]"`
- Not in short-answer `answer` (use names).

## 2. Reactions `[[rxn:반응물>>생성물|위|아래]]`

```
[[rxn:C=CC>>CC(Br)C|HBr|CH₂Cl₂, 0 °C]]
```

- Reactants left of `>>`, products right. Several joined with `.`: `CCO.CC(=O)O>>CCOC(C)=O`
- `|위|아래`: text above/below the arrow (reagents, conditions). Optional. `?` asks for the reagent.
- `?` as product asks for the product: `[[rxn:CC(=O)c1ccccc1>>?|NaBH₄|CH₃OH]]` → reactant → arrow (reagent) → **?**
  (Write reagents as text above the arrow, not structures. Small reagents like Na⁺ or CH₃MgBr in the reactants draw far too large.)
- Write subscripts directly with `₂ ₃`.

## 3. Curved (electron-pushing) arrows = image file `[[img:경로|설명]]`

SMILES can't express curved arrows, so use an image.

1. Draw the mechanism with ChemDraw, Ketcher (free) etc. and save as **SVG or PNG**
2. Put it in `decks/<과목>/images/` (e.g. `decks/orgchem/images/sn2-mechanism.svg`)
3. Write the path in the question (relative to `decks/`):
   ```
   [[img:orgchem/images/sn2-mechanism.svg|SN2 메커니즘]]
   ```

## If it's wrong

The app doesn't stop; `파일명 (id N): 이유` appears at the top of the home screen and only that question is skipped.
A syntactically valid but **wrong molecule** isn't caught — check the picture by eye.

## 4. Blank-stage sets (biochemistry past exams `blank-*.json`)

Each blank question first shows the original past-exam question, then the answer sentence with blanks. The explanation ends with the full answer, all blanks filled. The last question is the whole essay.

- Current blank: `[ ① ]` · all other blanks `[ ? ]` (the app shuffles question order, so earlier blanks aren't filled in either)
- Blank questions are MC (options = words for the blank) or short answer (`answer` array with Korean and English spellings)
- Source note at the end of explanations: `(출처: 녹음 N강)` / `(출처: PPT … — 해당 녹음 없음)` / `(출처: 녹음·PPT 모두 없음 — 일반 교재 지식 기준)`
