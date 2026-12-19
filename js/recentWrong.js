// 최근 오답 모으기 (2026-12-19)
// 풀이 로그(answerLog)를 최신순으로 훑어, 문제마다 가장 최근 답이 틀린 것만 고른다.
// 다시 풀어 한 번 맞히면 그 답이 가장 최근 답이 되므로 자동으로 빠진다.
// 고른 문제들은 원래 전역 ID(qid)를 단 채 문제 배열로 엔진에 넘긴다(설계 원칙 2). 그래서 여기서 푼 답도 원래 문제 기록으로 쌓인다.
// 덱 이름·문제 번호가 바뀌어 qid로 못 찾으면, 문제 내용으로 만든 지문(fp)으로 한 번 더 찾는다(2026-12-19 이후 기록만 fp가 있음).

import { getLatestAnswers } from "./storage.js";

export const BATCH_SIZE = 20;
export const RECENT_WRONG_SOURCE = "@recent-wrong";
export const RETRY_WRONG_SOURCE = "@retry-wrong";

// 53비트 문자열 해시(cyrb53). 암호용이 아니라 같은 문제를 알아보는 용도.
function hash53(str) {
  let h1 = 0xdeadbeef;
  let h2 = 0x41c6ce57;
  for (let i = 0; i < str.length; i++) {
    const ch = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ ch, 2654435761);
    h2 = Math.imul(h2 ^ ch, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return 4294967296 * (2097151 & h2) + (h1 >>> 0);
}

// 문제 지문: 문제 문장 + 정답으로 만든다. 선지 순서나 해설이 바뀌어도 같은 값이 나온다.
export function fingerprint(q) {
  const norm = (t) => String(t ?? "").normalize("NFC").replace(/\s+/g, " ").trim();
  const answer = Array.isArray(q.answer) ? q.answer.map(norm).join("|") : norm(q.answer);
  return hash53(`${norm(q.question)}\u0000${answer}`).toString(36);
}

// 지금 불러온 덱들의 문제를 qid와 지문으로 찾을 수 있게 색인한다.
// 항목: { qid, q, entry } (entry는 main.js의 덱 항목)
export function buildQuestionIndex(entries) {
  const byQid = new Map();
  const byFp = new Map();
  for (const e of entries) {
    if (e.fatal) continue;
    for (const q of e.validQuestions) {
      const item = { qid: `${e.deck.deckId}/${q.id}`, q, entry: e };
      byQid.set(item.qid, item);
      const fp = fingerprint(q);
      if (!byFp.has(fp)) byFp.set(fp, item);
    }
  }
  return { byQid, byFp };
}

// 최근 오답 목록(가장 최근에 틀린 것부터). subject: 과목만 고르기, exclude: 이번에 이미 낸 qid(다음 20문제로 넘어갈 때).
// 지금 화면에 불러오지 않은 덱(다른 링크의 숨김 폴더 등)의 문제는 찾을 수 없어 빠진다.
export function recentWrongList(index, { subject = null, exclude = null } = {}) {
  const decided = new Set();
  const out = [];
  for (const a of getLatestAnswers()) {
    const item = index.byQid.get(a.qid) ?? (a.fp ? index.byFp.get(a.fp) : undefined);
    if (!item || decided.has(item.qid)) continue;
    decided.add(item.qid); // 같은 문제의 옛 qid 기록은 무시(가장 최근 답이 이미 정함)
    if (a.correct) continue;
    if (subject && item.entry.deck.subject !== subject) continue;
    if (exclude && exclude.has(item.qid)) continue;
    out.push(item);
  }
  return out;
}

// 고른 문제들로 퀴즈 화면이 받는 덱 항목 모양을 만든다.
export function makeReviewEntry(items, { source, title, subject }) {
  const questions = items.map(({ qid, q, entry }) => ({
    ...q,
    id: qid,
    qid,
    sourceTitle: entry.deck.title,
    ...(entry.deck.fixedOrder === true ? { fixedOrder: true } : {}),
  }));
  return {
    deck: { deckId: source, subject: subject ?? "전체 과목", title, questions },
    validQuestions: questions,
    questionErrors: [],
  };
}
