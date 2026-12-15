// 서술형 쓰기 렌더러 ("type": "write"). 빈칸(입력칸)에 답을 직접 써서 제출하면 모범답안과 해설을 보여 준다.
// 맞고 틀림은 판별하지 않는다(서술형은 스스로 비교). 기록에는 "작성함"으로 남는다. (2026-12-16)
// Enter = 줄바꿈, Ctrl+Enter(⌘+Enter) 또는 [제출] 버튼 = 제출.

import { registerRenderer } from "./registry.js";
import { renderRichText } from "../ui/richtext.js";

export function render(question, container, onAnswer) {
  container.innerHTML = "";

  const qText = document.createElement("div");
  qText.className = "question-text";
  renderRichText(qText, question.question);
  container.appendChild(qText);

  const input = document.createElement("textarea");
  input.className = "short-input write-input";
  input.rows = 6;
  input.spellcheck = false;
  input.placeholder = "여기에 답을 써 보세요 (Enter: 줄바꿈, Ctrl+Enter: 제출)";
  const fit = () => { input.style.height = "auto"; input.style.height = `${Math.max(input.scrollHeight + 2, 140)}px`; };
  input.addEventListener("input", fit);
  container.appendChild(input);

  const submitBtn = document.createElement("button");
  submitBtn.type = "button";
  submitBtn.className = "selfcheck-reveal";
  submitBtn.textContent = "제출하고 모범답안 보기 (Ctrl+Enter)";
  container.appendChild(submitBtn);

  const answerBox = document.createElement("div");
  answerBox.className = "selfcheck-answer";
  answerBox.hidden = true;
  container.appendChild(answerBox);

  let done = false;
  function submit() {
    if (done) return;
    done = true;
    const response = input.value;
    input.disabled = true;
    submitBtn.hidden = true;
    const note = document.createElement("p");
    note.className = "short-answer";
    note.textContent = "채점 없이 기록돼요. 내 답과 모범답안을 비교해 보세요. (Enter: 다음)";
    answerBox.appendChild(note);
    const ans = document.createElement("div");
    renderRichText(ans, question.answer);
    answerBox.appendChild(ans);
    if (question.explanation) {
      const exp = document.createElement("p");
      exp.className = "explanation";
      renderRichText(exp, question.explanation);
      answerBox.appendChild(exp);
    }
    answerBox.hidden = false;
    onAnswer({ correct: true, response: response || "(빈 답)" });
  }

  submitBtn.addEventListener("click", submit);
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      e.stopPropagation();
      submit();
    }
  });
  fit();
  input.focus();
}

registerRenderer("write", render);
