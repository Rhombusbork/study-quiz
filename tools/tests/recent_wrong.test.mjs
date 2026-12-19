// 최근 오답 기능 확인 (jsdom). 실행: npm i jsdom@24 후 node tools/tests/recent_wrong.test.mjs <저장소 경로> (2026-12-19)
import { JSDOM } from "jsdom";
import fs from "node:fs";
import path from "node:path";
const REPO = process.argv[2];
const dom = new JSDOM(`<!doctype html><div id="app"></div>`, { url: "http://localhost/?v=a", pretendToBeVisual: true });
const w = dom.window;
w.scrollTo = () => {};
for (const k of ["window","document","location","history","localStorage","HTMLElement","Node","KeyboardEvent","Event","CustomEvent","getComputedStyle","requestAnimationFrame","navigator"]) {
  try { globalThis[k] = k === "window" ? w : w[k]; } catch { Object.defineProperty(globalThis, k, { value: w[k], configurable: true }); }
}
w.alert = () => {}; w.confirm = () => true;
globalThis.fetch = async (url, opts = {}) => {
  const p = decodeURIComponent(new URL(url, "http://localhost/").pathname.slice(1));
  const f = path.join(REPO, p);
  if (!fs.existsSync(f)) return new Response("nf", { status: 404 });
  return new Response(opts.method === "HEAD" ? null : fs.readFileSync(f), { status: 200 });
};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const $ = (s) => w.document.querySelector(s);
const $$ = (s) => [...w.document.querySelectorAll(s)];
const assert = (c, m) => { if (!c) { console.log("FAIL:", m); process.exitCode = 1; } else console.log("ok:", m); };

// 덱 읽기 (기본 링크 = hidden 아닌 폴더)
const idx = JSON.parse(fs.readFileSync(path.join(REPO, "decks/index.json")));
const hidden = new Set(idx.hidden);
const qmap = new Map(); // question text -> {qid, answer, subject}
const bySubj = new Map();
for (const p of idx.decks) {
  if (!hidden.has(p.split("/")[0])) continue;
  const d = JSON.parse(fs.readFileSync(path.join(REPO, "decks", p)));
  for (const q of d.questions) {
    if (!Array.isArray(q.choices) || typeof q.answer !== "string") continue;
    if ([q.question, ...q.choices].some((t) => /\[\[/.test(t))) continue;
    const qid = `${d.deckId}/${q.id}`;
    if (qmap.has(q.question.trim())) continue;
    qmap.set(q.question.trim(), { qid, answer: q.answer, subject: d.subject, q });
    if (!bySubj.has(d.subject)) bySubj.set(d.subject, []);
    bySubj.get(d.subject).push({ qid, q });
  }
}
const subjects = [...bySubj.keys()].filter((s) => bySubj.get(s).length >= 12);
console.log("subjects", subjects.map((s) => `${s}:${bySubj.get(s).length}`).join(", "));
const A = subjects[0], B = subjects[1];
const { fingerprint } = await import(path.join(REPO, "js/recentWrong.js"));
// 기록: A에서 45개 오답(그중 5개는 나중에 맞힘 → 빠짐), B에서 7개 오답, 옛 qid(지문만 맞음) 1개
const log = [];
let t = Date.parse("2026-12-01T00:00:00Z");
const at = () => new Date((t += 60000)).toISOString();
const aItems = bySubj.get(A).slice(0, 45);
for (const it of aItems) log.push({ qid: it.qid, correct: false, at: at() });
for (const it of aItems.slice(0, 5)) log.push({ qid: it.qid, correct: true, at: at() });
const bItems = bySubj.get(B).slice(0, 7);
for (const it of bItems) log.push({ qid: it.qid, correct: false, at: at() });
const renamed = bySubj.get(B)[10];
log.push({ qid: "old-deck-name/77", correct: false, at: at(), fp: fingerprint(renamed.q) });
w.localStorage.setItem("quizapp:v1", JSON.stringify({ version: 1, questionStats: {}, sessions: [], answerLog: log, bookmarks: [] }));

await import(path.join(REPO, "js/main.js"));
for (let i = 0; i < 100 && !$(".recent-wrong"); i++) await sleep(100);
const head = $(".recent-wrong-head")?.textContent;
console.log("home head:", head);
const btns = $$(".recent-wrong-buttons button").map((b) => b.textContent);
console.log("home buttons:", btns);
assert(head.includes("최근 오답 48문제"), "전체 48 (A 40 + B 7 + 이름 바뀐 1)");
assert(btns.includes(`${A} 40`) && btns.includes(`${B} 8`), "과목별 개수");

async function answerCurrent(correct) {
  const text = $(".question-text").textContent.trim();
  const info = qmap.get(text);
  if (!info) throw new Error("unknown q " + text.slice(0, 40));
  const choice = $$(".choice-btn").find((b) => (b.dataset.choice === info.answer) === correct);
  choice.click();
  await sleep(5);
  return info;
}
const next = async () => { $(".next-btn:not([hidden])").click(); await sleep(5); };

// A 과목 최근 오답 시작
$$(".recent-wrong-buttons button").find((b) => b.textContent === `${A} 40`).click();
await sleep(20);
assert($(".quiz-progress").textContent === "1 / 20", "첫 묶음 20문제");
assert($(".source-note").textContent.startsWith("출처: "), "출처 표시: " + $(".source-note").textContent);
// 첫 문제가 가장 최근에 틀린 A 문제(aItems[44])인지
const firstText = $(".question-text").textContent.trim();
assert(qmap.get(firstText).qid === aItems[44].qid, "가장 최근 오답부터");
const firstBatch = [];
for (let i = 0; i < 20; i++) { firstBatch.push((await answerCurrent(i >= 15)).qid); await next(); }
// 결과 화면
const rbtns = $$(".result-actions button").map((b) => b.textContent);
console.log("result buttons:", rbtns);
assert(rbtns.some((x) => x.startsWith("다음 오답 20문제 ▶ (남은 20개)")), "다음 오답 버튼(남은 20)");
assert(rbtns.some((x) => x.startsWith("✘ 틀린 것만 다시 15문제")), "틀린 것만 다시 15");
const data = JSON.parse(w.localStorage.getItem("quizapp:v1"));
const last = data.answerLog.slice(-20);
assert(last.every((a) => firstBatch.includes(a.qid) && a.fp), "기록은 원래 qid + fp");
assert(data.sessions.at(-1).source === "@recent-wrong", "세션 source @recent-wrong");
// 틀린 것만 다시
$$(".result-actions button").find((b) => b.textContent.startsWith("✘")).click();
await sleep(20);
assert($(".quiz-progress").textContent === "1 / 15", "틀린 것만 15");
for (let i = 0; i < 15; i++) { await answerCurrent(true); await next(); }
const r2 = $$(".result-actions button").map((b) => b.textContent);
assert(r2.some((x) => x.startsWith("다음 오답 20문제 ▶ (남은 20개)")), "틀린 것만 뒤에도 다음 오답 이어짐");
assert(!r2.some((x) => x.startsWith("✘")), "다 맞히면 틀린 것만 버튼 없음");
// 다음 오답
$$(".result-actions button").find((b) => b.textContent.startsWith("다음 오답")).click();
await sleep(20);
assert($(".quiz-progress").textContent === "1 / 20", "둘째 묶음 20");
const t2 = qmap.get($(".question-text").textContent.trim()).qid;
assert(!firstBatch.includes(t2), "둘째 묶음은 첫 묶음과 겹치지 않음");
for (let i = 0; i < 20; i++) { await answerCurrent(i < 2); await next(); }
const r3 = $$(".result-actions button").map((b) => b.textContent);
console.log("result3:", r3);
assert(!r3.some((x) => x.startsWith("다음 오답")), "남은 오답 없으면 다음 버튼 없음");
// 홈: A는 첫 묶음 0 + 둘째 묶음 18 = 18 남음
$$(".result-actions button").find((b) => b.textContent.startsWith("홈으로")).click();
await sleep(20);
const btns2 = $$(".recent-wrong-buttons button").map((b) => b.textContent);
console.log("home after:", btns2);
assert(btns2.includes(`${A} 18`), "A 남은 오답 18");
// 과목 페이지 버튼
$$(".deck-item").find((li) => li.querySelector(".deck-title").textContent === B).click();
await sleep(50);
console.log("subject page:", $(".recent-wrong")?.textContent);
assert($(".recent-wrong-main")?.textContent.includes("최근 오답 8문제"), "과목 페이지 B 8문제");
$(".recent-wrong-main").click();
await sleep(20);
assert($(".quiz-progress").textContent === "1 / 8", "B 8문제(이름 바뀐 문제 포함)");
// 일반 덱: 끝까지 풀고 틀린 것만 다시
w.location.hash = ""; await sleep(50);
$$(".deck-item").find((li) => li.querySelector(".deck-title").textContent === A).click(); await sleep(50);
const mcqDeck = idx.decks.filter((p) => hidden.has(p.split("/")[0])).map((p) => JSON.parse(fs.readFileSync(path.join(REPO, "decks", p)))).find((d) => d.subject === A && d.questions.length >= 4 && d.questions.every((q) => Array.isArray(q.choices) && qmap.get(q.question.trim())?.qid === `${d.deckId}/${q.id}`));
const deckLi = $$(".deck-item").find((li) => li.querySelector(".deck-title").textContent === mcqDeck.title); console.log("deck:", deckLi.querySelector(".deck-title").textContent, deckLi.querySelector(".deck-count").textContent);
deckLi.click(); await sleep(20);
const tot = Number($(".quiz-progress").textContent.split("/")[1]);
let wrongN = 0;
for (let i = 0; i < tot; i++) {
  const text = $(".question-text")?.textContent.trim();
  if (qmap.has(text) && $$(".choice-btn").length) { await answerCurrent(i % 3 !== 0); if (i % 3 === 0) wrongN++; }
  else { $(".fix-correct-btn")?.click(); const ta=$("textarea"); if (ta) { ta.value = "x"; $(".short-form button[type=submit]")?.click(); wrongN++; } else { $$(".selfcheck-buttons button")[0]?.click(); } await sleep(5); }
  await next();
}
const r4 = $$(".result-actions button").map((b) => b.textContent);
console.log("normal result:", r4, "expected wrong ~", wrongN);
assert(r4[0].startsWith("다음 챕터"), "일반 덱은 다음 챕터 그대로");
$$(".result-actions button").find((b) => b.textContent.startsWith("✘")).click(); await sleep(20);
console.log("retry progress:", $(".quiz-progress").textContent, "src note hidden:", $(".source-note").hidden);
// 틀린 것만 다시 푼 뒤에도 원래 덱의 다음 챕터로 넘어가기 (2026-12-19)
const nextLabel = r4[0];
const rtot = Number($(".quiz-progress").textContent.split("/")[1]);
for (let i = 0; i < rtot; i++) { await answerCurrent(i !== 0); await next(); }
const r5 = $$(".result-actions button").map((b) => b.textContent);
console.log("retry result:", r5, $(".result-summary").textContent);
assert(r5[0] === nextLabel, "틀린 것만 다시 뒤 다음 챕터 = 원래 덱의 다음");
assert(r5.some((x) => x.startsWith("✘ 틀린 것만 다시 1문제")), "남은 1문제 틀린 것만");
$$(".result-actions button").find((b) => b.textContent.startsWith("✘")).click(); await sleep(20);
await answerCurrent(true); await next();
const r6 = $$(".result-actions button").map((b) => b.textContent);
assert(r6[0] === nextLabel && $(".result-summary").textContent.startsWith(mcqDeck.title + " — 틀린 것만 (1문제)"), "두 번 이어도 다음 챕터·제목 유지");
$$(".result-actions button")[0].click(); await sleep(20);
assert($(".quiz-progress").textContent.startsWith("1 /"), "다음 챕터 시작");
console.log("done");
process.exit();
