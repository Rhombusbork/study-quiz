// 결과 화면: 점수, 문제별 정답 여부와 누적 정답률을 보여준다.

import { getQuestionStats } from "../storage.js";

// data: { deck, results, playedTotal }
// data.nextLabel(선택): 다음 버튼 글자를 바꿀 때(최근 오답의 "다음 오답 20문제").
// callbacks: { onHome, onNext|null, onRetry|null, onRetryWrong|null }
// 단축키: N = 다음 덱, R = 이 덱 다시, W = 틀린 것만 다시, H/Esc = 홈 (한글 자판이어도 e.code로 동작)
export function renderResult(container, data, callbacks) {
  const { deck, results } = data;
  container.innerHTML = "";

  const title = document.createElement("h1");
  title.textContent = "결과";
  container.appendChild(title);

  const total = results.length;
  const correct = results.filter((r) => r.correct).length;

  const summary = document.createElement("p");
  summary.className = "result-summary";
  summary.textContent =
    total > 0 ? `${deck.title}: ${total}문제 중 ${correct}개 정답` : `${deck.title}: 풀 수 있는 문제가 없었습니다.`;
  container.appendChild(summary);

  if (total > 0) {
    const heading = document.createElement("h2");
    heading.textContent = "문제별 결과";
    container.appendChild(heading);

    const list = document.createElement("ul");
    list.className = "result-list";
    results.forEach((r) => {
      const stat = getQuestionStats(r.qid);
      const rate = stat.attempts > 0 ? Math.round((stat.correct / stat.attempts) * 100) : 0;

      const li = document.createElement("li");
      li.className = r.correct ? "result-item correct" : "result-item wrong";

      const qidEl = document.createElement("span");
      qidEl.className = "result-qid";
      qidEl.textContent = `${r.qid} — ${r.correct ? "정답" : "오답"}`;

      const rateEl = document.createElement("span");
      rateEl.className = "result-rate";
      rateEl.textContent = `누적 정답률 ${rate}% (${stat.attempts}회 중 ${stat.correct}회)`;

      li.appendChild(qidEl);
      li.appendChild(rateEl);
      list.appendChild(li);
    });
    container.appendChild(list);
  }

  const actions = document.createElement("div");
  actions.className = "result-actions";
  const buttons = [];
  const addBtn = (label, code, onClick, primary) => {
    if (!onClick) return;
    const b = document.createElement("button");
    b.type = "button";
    if (primary) b.className = "next-btn";
    b.textContent = label;
    b.addEventListener("click", () => {
      document.removeEventListener("keydown", onKeydown);
      onClick();
    });
    actions.appendChild(b);
    buttons.push({ codes: code, b });
  };
  addBtn(data.nextLabel ?? `다음 챕터 ▶ ${data.nextTitle ?? ""} (Enter / N)`, ["KeyN", "Enter", "NumpadEnter"], callbacks.onNext, true);
  // 이번에 틀린 문제만 바로 다시 풀기 (2026-12-19). 여기서 푼 답도 원래 문제 기록으로 쌓인다.
  const wrongCount = results.filter((r) => !r.correct).length;
  addBtn(`✘ 틀린 것만 다시 ${wrongCount}문제 (W)`, ["KeyW"], wrongCount > 0 ? callbacks.onRetryWrong : null);
  addBtn("↻ 이 덱 다시 (R)", ["KeyR"], callbacks.onRetry);
  addBtn("홈으로 (H / Esc)", ["KeyH", "Escape"], callbacks.onHome);
  container.appendChild(actions);

  // 마지막 문제를 Enter로 넘긴 그 키가 바로 다음 챕터로 새지 않게 잠깐 막는다 (2026-12-13)
  const shownAt = Date.now();
  function onKeydown(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === "Enter" && (e.repeat || Date.now() - shownAt < 500)) return;
    const hit = buttons.find((x) => x.codes.includes(e.code));
    if (hit) {
      e.preventDefault();
      hit.b.click();
    }
  }
  document.addEventListener("keydown", onKeydown);
}
