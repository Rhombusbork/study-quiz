// 단축키 안내: 오른쪽 아래 ⌨ 버튼 또는 ? 키로 목록을 열고 닫는다. 모든 화면 공통. (2026-12-13)

const LIST = [
  ["풀이", [
    ["1 ~ 9", "객관식 선지 고르기"],
    ["Enter", "주관식 제출 / 다음 문제"],
    ["Shift + Enter", "주관식: 맞은 걸로 처리하고 다음"],
    ["Space", "그리기 문제: 정답 보기"],
    ["1 / 2", "그리기 문제: 맞음 / 틀림"],
    ["R", "같은 문제 다시 풀기"],
    ["←", "이전 문제 보기 (기록 안 됨)"],
    ["S", "남은 문제 섞기 / 순서대로"],
  ]],
  ["결과", [
    ["Enter / N", "다음 챕터(같은 과목 다음 덱) / 다음 오답 20문제"],
    ["W", "이번에 틀린 것만 다시"],
    ["R", "이 덱 다시"],
    ["H / Esc", "홈으로"],
  ]],
  ["공통", [["?", "이 안내 열기 / 닫기"]]],
];

export function installShortcutHelp() {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "kbd-help-btn";
  btn.textContent = "⌨ ?";
  btn.title = "단축키 보기 (?)";

  const panel = document.createElement("div");
  panel.className = "kbd-help";
  panel.hidden = true;
  for (const [group, rows] of LIST) {
    const h = document.createElement("h3");
    h.textContent = group;
    panel.appendChild(h);
    const t = document.createElement("table");
    for (const [k, v] of rows) {
      const tr = t.insertRow();
      const kc = tr.insertCell();
      kc.innerHTML = k.split(" ").map((x) => (/^[\/+~]$/.test(x) ? x : `<kbd>${x}</kbd>`)).join(" ");
      tr.insertCell().textContent = v;
    }
    panel.appendChild(t);
  }

  const toggle = () => { panel.hidden = !panel.hidden; btn.blur(); };
  btn.addEventListener("click", toggle);
  document.addEventListener("keydown", (e) => {
    if (e.target.matches?.("input:not(:disabled), textarea")) return;
    if (e.key === "?") { e.preventDefault(); toggle(); }
    else if (e.key === "Escape" && !panel.hidden) { e.stopImmediatePropagation(); panel.hidden = true; }
  }, true);

  document.body.append(panel, btn);
}
