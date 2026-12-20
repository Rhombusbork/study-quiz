# Quiz app (~/study/quiz)

Personal quiz web app. Put a deck JSON in `decks/` and add one line to `decks/index.json` and it's playable in the app.
Deployed with GitHub Pages: pushing to the exam branch makes main's workflow deploy the branch named in `.github/pages-branch`. Shared rules: `~/study/CLAUDE.md`.

## Task → doc
| Task | Read |
|---|---|
| Building exam-prep decks | `docs/QUIZ_PLANNING_METHOD.md` (plan → approval → build) |
| 족보 개념화 (past-exam → variant groups) | `docs/PASTEXAM_VARIANTS.md` |
| Refinery decks (`*-refine`) | `~/study/system/method/퀴즈_변환.md` (sheet → `sheet2deck.py`, never hand-written JSON) |
| Deck JSON format, fields, images | `docs/덱_형식.md`; structures/reactions `docs/FORMAT.md` |
| Changing app code | `docs/앱_구조.md` (design principles, renderers, engine, storage); log in `docs/DEVLOG.md` afterwards |
| Running the app | `docs/HOW_TO_RUN.md` |

## Always
- Plain HTML, CSS, JS (ES modules), no build. External libraries only after discussion.
- If design principles or the deck format must change, ask the user before changing code.
- Material in `~/study/materials/<과목>/`, the user's records in `~/study/system/notes/<과목>/`.
- Changes across many decks: edit the generator/app code once and rebuild, never hand-edit JSON one by one (`~/personal_assistant/docs/token_saving.md` #9).
- **The default link shows every deck folder except those listed in `"hidden"` of `decks/index.json`** (`?v=a` shows only the hidden ones). New folders appear by default; to hide old decks, add the folder name there. `"pinned"` lists folders shown first on the home screen, in that order. New decks the user asks for still go in their own folder, never into a `sheet2deck.py` folder (it wipes them).
- Decks are committed on the exam branch (now `2026-2-final`) and pushed without asking. main holds only app code.

## Cloud (phone) sessions
No `~/study/system` = cloud. Ask for attachments; never invent material. Work on the exam branch; if push fails, give a PR link to the exam branch.
