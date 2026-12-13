// 풀이 화면: 진행도 표시, 문제를 해당 유형 렌더러에 넘기기, 다음 버튼/Enter 처리.

import { createQuizSession } from "../engine.js";
import { getSetting } from "../storage.js";
import { getRenderer, detectType, hasRenderer } from "../renderers/registry.js";

// entry: { deck, validQuestions } (home.js가 다루는 것과 같은 모양)
// onFinish(results, deck, playedTotal): 세션이 끝나면 결과 화면으로 넘어가기 위해 호출
export function renderQuiz(container, entry, onFinish) {
  const { deck, validQuestions } = entry;

  // 아직 렌더러가 없는 유형(지금 단계에서는 주관식)은 자동으로 제외한다.
  // 나중에 renderers/short.js가 등록되면 이 필터를 거치지 않고 그대로 섞여 들어간다.
  const playable = validQuestions.filter((q) => hasRenderer(detectType(q)));

  container.innerHTML = "";

  if (playable.length === 0) {
    const msg = document.createElement("p");
    msg.textContent = "이 덱은 지금 풀 수 있는 문제가 없습니다.";
    container.appendChild(msg);

    const backBtn = document.createElement("button");
    backBtn.textContent = "홈으로";
    backBtn.addEventListener("click", () => onFinish([], deck, 0));
    container.appendChild(backBtn);
    return;
  }

  // 모든 덱은 전체 설정(홈의 "🔀 랜덤 섞기")을 따른다. 기본은 덱에 적힌 순서(배우는 순서) 그대로.
  // 풀이 중에도 🔀 버튼으로 남은 문제만 섞거나 되돌릴 수 있다. (2026-12-11)
  const session = createQuizSession(playable, deck.deckId, { shuffle: getSetting("shuffle") });

  const topBar = document.createElement("div");
  topBar.className = "quiz-topbar";

  const progress = document.createElement("div");
  progress.className = "quiz-progress";
  topBar.appendChild(progress);

  {
    const shuffleBtn = document.createElement("button");
    shuffleBtn.type = "button";
    shuffleBtn.className = "shuffle-btn";
    const label = () => {
      shuffleBtn.textContent = session.shuffled ? "↩ 순서대로 (S)" : "🔀 섞기 (S)";
      shuffleBtn.title = session.shuffled ? "남은 문제를 덱 순서로 되돌립니다" : "남은 문제를 섞습니다";
    };
    label();
    shuffleBtn.addEventListener("click", () => {
      session.setShuffled(!session.shuffled);
      label();
      shuffleBtn.blur(); // Enter 키가 이 버튼을 다시 누르지 않게
    });
    topBar.appendChild(shuffleBtn);
  }

  const qBox = document.createElement("div");
  qBox.className = "quiz-question";

  const nextBtn = document.createElement("button");
  nextBtn.className = "next-btn";
  nextBtn.textContent = "다음 (Enter)";
  nextBtn.hidden = true;

  // 답하면(맞든 틀리든) 그 자리에서 같은 문제를 다시 풀 수 있다. 기록은 첫 답만 남는다(다시 푼 답은 연습). (2026-12-13)
  const retryBtn = document.createElement("button");
  retryBtn.type = "button";
  retryBtn.className = "retry-btn";
  retryBtn.textContent = "↻ 다시 풀기 (R)";
  retryBtn.hidden = true;

  container.appendChild(topBar);
  container.appendChild(qBox);
  container.appendChild(retryBtn);
  container.appendChild(nextBtn);

  // 렌더러가 onAnswer로 넘긴 채점 결과를 잠시 들고 있다가, "다음"으로 넘어갈 때 엔진에 확정해서 넘긴다.
  // 이렇게 미뤄 둬야 short.js의 "맞은 걸로 처리" 버튼이 엔진 코드를 건드리지 않고도
  // 넘어가기 전에 결과를 정정할 수 있다(onAnswer를 다시 호출해서 pendingAnswer를 덮어씀).
  let pendingAnswer = null;

  function onKeydown(e) {
    // R(한글 자판이면 ㄱ) = 다시 풀기. 입력칸에 글자를 치는 중에는 무시한다. (2026-12-13)
    const typing = e.target.matches?.("input:not(:disabled), textarea");
    if (e.code === "KeyR" && !e.ctrlKey && !e.metaKey && !e.altKey && !retryBtn.hidden && !typing) {
      e.preventDefault();
      retryBtn.click();
      return;
    }
    // S(ㄴ) = 섞기/순서대로 토글 (2026-12-13)
    if (e.code === "KeyS" && !e.ctrlKey && !e.metaKey && !e.altKey && !typing) {
      e.preventDefault();
      container.querySelector(".shuffle-btn")?.click();
      return;
    }
    if (e.key === "Enter" && !nextBtn.hidden) {
      e.preventDefault();
      // Shift+Enter = "맞은 걸로 처리" 누르고 바로 다음 문제로
      if (e.shiftKey) container.querySelector(".fix-correct-btn:not(:disabled)")?.click();
      goNext();
    }
  }
  document.addEventListener("keydown", onKeydown);

  function goNext() {
    if (pendingAnswer) {
      session.submitAnswer(pendingAnswer);
    }
    showCurrent();
  }

  function showCurrent() {
    if (session.isFinished()) {
      document.removeEventListener("keydown", onKeydown);
      onFinish(session.getResults(), deck, playable.length);
      return;
    }

    const q = session.current();
    progress.textContent = `${session.currentIndex + 1} / ${session.total}`;
    pendingAnswer = null;
    renderAttempt(q, (answer) => {
      pendingAnswer = answer;
      return answer.correct;
    });
  }

  // 한 번 풀어 보게 그린다. record(answer)는 그 답을 어떻게 다룰지 정하고, 맞았는지를 돌려준다.
  function renderAttempt(q, record) {
    nextBtn.hidden = true;
    retryBtn.hidden = true;
    qBox.innerHTML = "";
    const renderFn = getRenderer(detectType(q));
    renderFn(q, qBox, (answer) => {
      const ok = record(answer);
      nextBtn.hidden = false;
      retryBtn.hidden = false; // 맞아도 다시 풀 수 있다 (2026-12-13)
    });
  }

  retryBtn.addEventListener("click", () => {
    retryBtn.blur();
    // 다시 푼 답은 기록에 넣지 않는다. 첫 답(pendingAnswer)이 그대로 엔진에 넘어간다.
    renderAttempt(session.current(), (answer) => answer.correct);
  });

  nextBtn.addEventListener("click", goNext);
  showCurrent();
}
