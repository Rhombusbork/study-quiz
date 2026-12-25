// 앱 시작점. 홈 ↔ 풀이 ↔ 결과 화면 전환을 담당한다.

import { loadAllDecks, findMissingFiles } from "./loader.js";
import { findStructures, isLocalOnlyImage } from "./ui/richtext.js";
import { validateDeckHeader, validateQuestions, findDuplicateDeckIds } from "./validator.js";
import { renderHome } from "./ui/home.js";
import { renderQuiz } from "./ui/quiz.js";
import { renderResult } from "./ui/result.js";
import { saveSession } from "./storage.js";
import { installShortcutHelp } from "./ui/shortcuts.js";
import {
  BATCH_SIZE, RECENT_WRONG_SOURCE, RETRY_WRONG_SOURCE,
  buildQuestionIndex, recentWrongList, makeReviewEntry,
} from "./recentWrong.js";

// 렌더러는 여기서 import만 해도 각 파일 안에서 스스로 등록된다(registerRenderer 호출).
// 새 유형을 추가할 때는 렌더러 파일 하나 추가 + 여기에 import 한 줄만 있으면 된다.
import "./renderers/mcq.js";
import "./renderers/short.js";
import "./renderers/selfcheck.js";
import "./renderers/write.js";

const app = document.getElementById("app");

// loader가 읽어온 결과를 validator로 검사해서, 화면이 바로 쓸 수 있는 형태로 정리한다.
// 반환값의 각 항목은 둘 중 하나다.
//   - { path, fatal: "이유" }                             → 덱 전체를 제외
//   - { path, deck, questionErrors, validQuestions }       → 정상(문제별 오류는 있을 수 있음)
function buildDeckEntries(loadResults) {
  // 1) 파일 읽기 실패 / 머리말 오류 → 덱 전체 제외 대상 걸러내기
  const headerChecked = loadResults.map((r) => {
    if (!r.ok) return { path: r.path, fatal: `파일을 읽지 못함 (${r.error})` };
    const headerErrors = validateDeckHeader(r.deck);
    if (headerErrors.length > 0) {
      return { path: r.path, fatal: `필수 항목 오류: ${headerErrors.join(", ")}` };
    }
    return { path: r.path, deck: r.deck };
  });

  // 2) 머리말을 통과한 덱들 사이에서 deckId 중복 검사
  const passedHeader = headerChecked.filter((r) => !r.fatal);
  const duplicateIds = findDuplicateDeckIds(
    passedHeader.map((r) => ({ path: r.path, deckId: r.deck.deckId }))
  );

  // 3) 문제별 검사 (헤더도 통과하고 deckId도 안 겹치는 덱만)
  return headerChecked.map((r) => {
    if (r.fatal) return r;
    if (duplicateIds.has(r.deck.deckId)) {
      return { path: r.path, fatal: `deckId "${r.deck.deckId}"가 다른 덱과 중복됨` };
    }
    const { questionErrors, validQuestions } = validateQuestions(r.deck.questions);
    return { path: r.path, deck: r.deck, questionErrors, validQuestions };
  });
}

let deckEntries = [];
let screen = "home"; // home | quiz | result
let quiz = null; // 풀이 중인 퀴즈 (뒤로가기 처리용)
let qIndex = { byQid: new Map(), byFp: new Map() }; // 불러온 모든 문제 색인 (최근 오답용)
// 최근 오답을 20문제씩 이어 풀 때의 상태: { subject|null, seen: 이번에 이미 낸 qid }. 일반 덱을 열면 비운다.
let review = null;

// 지금 보고 있는 과목은 주소 끝의 #과목명 에 담는다.
// 이렇게 하면 과목 페이지를 즐겨찾기할 수 있고, 브라우저 뒤로가기로 과목 목록에 돌아갈 수 있다.
function currentSubject() {
  return decodeURIComponent(location.hash.slice(1)) || null;
}

function showHome() {
  screen = "home";
  quiz = null;
  renderHome(app, deckEntries, currentSubject(), {
    // 주소만 바꾸면 아래 hashchange 처리기가 화면을 다시 그린다.
    onSelectSubject: (subject) => {
      location.hash = subject ? encodeURIComponent(subject) : "";
    },
    onSelectDeck: (entry) => { review = null; showQuiz(entry); },
    onImported: showHome,
    getRecentWrong: () => recentWrongList(qIndex),
    onRecentWrong: startRecentWrong,
  });
  window.scrollTo(0, 0);
}

// 뒤로가기·앞으로가기 또는 과목 클릭으로 #과목명 이 바뀌면 홈 화면을 다시 그린다.
window.addEventListener("hashchange", () => {
  if (deckEntries.length > 0) showHome();
});

// 브라우저·폰 뒤로가기 (2026-12-14): 풀이 중이면 이전 문제로, 첫 문제면 과목 목록으로,
// 결과 화면이면 과목 목록으로. 풀이 시작 때 기록을 하나 쌓아 두고, 뒤로가기로 빠질 때마다 다시 쌓는다.
window.addEventListener("popstate", () => {
  if (screen === "quiz" && quiz) {
    if (quiz.back()) history.pushState({ quiz: true }, "");
    else showHome();
  } else if (screen === "result") {
    showHome();
  }
});

// 최근 오답 풀기 시작 (subject = null이면 전체 과목). 가장 최근에 틀린 것부터 20문제씩 낸다.
function startRecentWrong(subject) {
  review = { subject, seen: new Set() };
  nextReviewBatch();
}

function remainingReview() {
  return review ? recentWrongList(qIndex, { subject: review.subject, exclude: review.seen }) : [];
}

function nextReviewBatch() {
  const list = remainingReview();
  if (list.length === 0) { review = null; showHome(); return; }
  const batch = list.slice(0, BATCH_SIZE);
  const done = review.seen.size;
  batch.forEach((item) => review.seen.add(item.qid));
  const label = review.subject ?? "전체 과목";
  const range = `${done + 1}~${done + batch.length}번째`;
  showQuiz(makeReviewEntry(batch, {
    source: RECENT_WRONG_SOURCE,
    subject: review.subject,
    title: `최근 오답 · ${label} (${range}, 남은 오답 ${list.length - batch.length}개)`,
  }), { review: true });
}

// 결과 화면 "틀린 것만 다시": 이번 세션에서 틀린 문제만 원래 qid로 다시 낸다.
// origin: 처음 푼 진짜 덱. "틀린 것만 다시"를 몇 번 이어 풀어도 결과 화면의 "다음 챕터"는 그 덱의 다음 덱으로 간다 (2026-12-19).
function retryWrong(deck, results, inReview, origin) {
  const items = results
    .filter((r) => !r.correct)
    .map((r) => qIndex.byQid.get(r.qid))
    .filter(Boolean);
  if (items.length === 0) return;
  const title = `${(origin ?? deck).title} — 틀린 것만 (${items.length}문제)`;
  // 일반 덱이면 같은 덱 안이라 출처 표시가 필요 없다.
  const entry = makeReviewEntry(items, { source: RETRY_WRONG_SOURCE, subject: deck.subject, title });
  if (!inReview) entry.validQuestions.forEach((q) => delete q.sourceTitle);
  showQuiz(entry, { review: inReview, origin });
}

// opts.review: 최근 오답 흐름 안에서 연 퀴즈인지 (결과 화면에 "다음 오답 20문제"를 띄울지)
function showQuiz(entry, opts = {}) {
  screen = "quiz";
  history.pushState({ quiz: true }, "");
  quiz = renderQuiz(app, entry, (results, deck, playedTotal) => {
    // 문제를 하나라도 풀었으면 세션(한 번 끝까지 푼 기록)을 저장한다.
    if (results.length > 0) {
      saveSession({
        source: deck.deckId,
        finishedAt: new Date().toISOString(),
        total: results.length,
        correct: results.filter((r) => r.correct).length,
        results: results.map((r) => ({ qid: r.qid, correct: r.correct })),
      });
    }
    showResult({ deck, results, playedTotal }, entry, opts);
  });
}

// 같은 과목에서 index.json 순서로 다음 덱(다음 챕터)을 찾는다. 없으면 null.
function nextDeckEntry(deck) {
  const same = deckEntries.filter((e) => !e.fatal && e.deck.subject === deck.subject);
  const i = same.findIndex((e) => e.deck.deckId === deck.deckId);
  return i >= 0 && i + 1 < same.length ? same[i + 1] : null;
}

function showResult(data, entry, opts = {}) {
  screen = "result";
  quiz = null;
  const inReview = opts.review === true && review !== null;
  // 일반 덱이면 그 덱이 origin. 틀린 것만 다시 푼 결과에서는 넘겨받은 origin을 그대로 쓴다.
  const origin = inReview ? null : opts.origin ?? data.deck;
  const retryWrongCb = () => retryWrong(data.deck, data.results, inReview, origin);
  if (inReview) {
    const left = remainingReview().length;
    renderResult(app, {
      ...data,
      nextLabel: `다음 오답 ${Math.min(left, BATCH_SIZE)}문제 ▶ (남은 ${left}개) (Enter / N)`,
    }, {
      onHome: () => { review = null; showHome(); },
      onNext: left > 0 ? nextReviewBatch : null,
      onRetry: () => showQuiz(entry, opts),
      onRetryWrong: retryWrongCb,
    });
    window.scrollTo(0, 0);
    return;
  }
  const next = nextDeckEntry(origin);
  const current = deckEntries.find((e) => !e.fatal && e.deck.deckId === data.deck.deckId) ?? entry;
  renderResult(app, { ...data, nextTitle: next?.deck.title }, {
    onHome: showHome,
    onNext: next ? () => showQuiz(next) : null,
    onRetry: current ? () => showQuiz(current, opts) : null,
    onRetryWrong: retryWrongCb,
  });
  window.scrollTo(0, 0);
}

// 정상 문제들이 쓰는 그림 파일([[img:...]])이 실제로 있는지 확인하고,
// 없는 그림을 쓰는 문제는 다른 형식 오류와 똑같이 제외하고 홈에 경고로 표시한다.
async function excludeMissingImages(entries) {
  const imagesOf = (q) =>
    [q.question, q.explanation, q.hint, ...(q.choices ?? []), ...[q.answer].flat()]
      .filter((t) => typeof t === "string")
      .flatMap(findStructures)
      .filter((s) => s.kind === "img")
      .map((s) => s.value.split("|")[0].trim())
      // 내 컴퓨터 전용 그림은 없어도 문제를 빼지 않는다(GitHub Pages에서는 그림만 숨겨짐).
      .filter((path) => !isLocalOnlyImage(path));

  const usable = entries.filter((e) => !e.fatal);
  const missing = await findMissingFiles(usable.flatMap((e) => e.validQuestions.flatMap(imagesOf)));
  if (missing.size === 0) return;

  for (const e of usable) {
    e.validQuestions = e.validQuestions.filter((q) => {
      const lost = imagesOf(q).filter((path) => missing.has(path));
      if (lost.length === 0) return true;
      e.questionErrors.push({ id: q.id, reasons: lost.map((path) => `그림 파일 없음: ${path}`) });
      return false;
    });
  }
}

installShortcutHelp();

async function start() {
  const { indexError, results } = await loadAllDecks();
  deckEntries = buildDeckEntries(results);
  await excludeMissingImages(deckEntries);
  // index.json 자체의 문제는 덱 오류와 같은 자리(홈 경고 상자)에 보여준다.
  if (indexError) deckEntries.unshift({ path: "decks/index.json", fatal: indexError });
  qIndex = buildQuestionIndex(deckEntries);
  showHome();
  // 덱 바로 열기 (2026-12-25): 공부 시트의 ▶ 링크가 ?deck=<deckId> 로 들어오면 그 덱을 연다.
  // 홈을 먼저 그려 두므로 뒤로가기·홈 버튼은 그 덱의 과목 목록으로 간다.
  const wanted = new URLSearchParams(location.search).get("deck");
  const entry = wanted && deckEntries.find((e) => e.deck && e.deck.deckId === wanted);
  if (entry) {
    if (!location.hash) history.replaceState(null, "", "#" + encodeURIComponent(entry.deck.subject));
    showQuiz(entry);
  }
}

start();
