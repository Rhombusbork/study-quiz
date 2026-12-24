// 홈 화면은 두 가지 모양이 있다.
//   - 과목 선택 화면(subject 없음): 과목 목록 + 기록 백업 버튼 + 형식 오류 경고
//   - 과목 페이지(subject 있음): 그 과목의 덱 목록. 덱을 클릭하면 퀴즈 시작
// 어느 과목을 보여줄지는 main.js가 주소의 #과목명 을 읽어서 정해준다.

import { getDeckSummary, exportAll, importAll, getSetting, setSetting } from "../storage.js";

// entries: main.js의 buildDeckEntries()가 만든 배열.
//   - { path, fatal }                                  → 덱 전체 제외, 경고로만 표시
//   - { path, deck, questionErrors, validQuestions }    → 정상 표시 대상 (문제별 오류는 있을 수 있음)
// subject: 보여줄 과목명. 없거나 존재하지 않는 과목이면 과목 선택 화면을 그린다.
// callbacks: { onSelectSubject(subject|null), onSelectDeck(entry), onImported(),
//              getRecentWrong() → 최근 오답 목록, onRecentWrong(subject|null) → 최근 오답 풀기 시작 }
export function renderHome(container, entries, subject, callbacks) {
  container.innerHTML = "";
  const bySubject = groupBySubject(entries);

  // 주소가 "과목/묶음"이면 그 묶음의 덱만 보여준다 (덱 머리말의 선택 항목 group, 2026-12-24).
  if (subject && !bySubject.has(subject) && subject.includes("/")) {
    const cut = subject.indexOf("/");
    const subj = subject.slice(0, cut);
    const group = subject.slice(cut + 1);
    const decks = (bySubject.get(subj) ?? []).filter((e) => e.deck.group === group);
    if (decks.length > 0) {
      renderSubjectPage(container, subj, decks, callbacks, group);
      return;
    }
  }
  if (subject && bySubject.has(subject)) {
    renderSubjectPage(container, subject, bySubject.get(subject), callbacks);
    return;
  }

  const title = document.createElement("h1");
  title.textContent = "퀴즈 학습";
  container.appendChild(title);

  renderBackupControls(container, callbacks);
  renderSettings(container);
  renderRecentWrongAll(container, bySubject, callbacks);
  renderErrorBox(container, entries);
  renderSubjectList(container, bySubject, callbacks);
}

// 정상인 덱들을 과목별로 묶는다. (오류가 있어도 정상 문제가 하나라도 있으면 포함)
// Map은 넣은 순서를 지키므로 과목 순서는 index.json에 처음 나온 순서가 된다.
function groupBySubject(entries) {
  const bySubject = new Map();
  for (const e of entries.filter((e) => !e.fatal)) {
    const subject = e.deck.subject;
    if (!bySubject.has(subject)) bySubject.set(subject, []);
    bySubject.get(subject).push(e);
  }
  return bySubject;
}

// 과목 선택 화면의 과목 목록. 과목마다 덱 수와 문제 수를 보여준다.
function renderSubjectList(container, bySubject, callbacks) {
  const list = document.createElement("ul");
  list.className = "deck-list subject-list";

  for (const [subject, decks] of bySubject) {
    const item = document.createElement("li");
    item.className = "deck-item";

    const titleEl = document.createElement("div");
    titleEl.className = "deck-title";
    titleEl.textContent = subject;

    const countEl = document.createElement("div");
    countEl.className = "deck-count";
    const questionCount = decks.reduce((n, e) => n + e.validQuestions.length, 0);
    countEl.textContent = `덱 ${decks.length}개 · ${questionCount}문제`;

    item.appendChild(titleEl);
    item.appendChild(countEl);
    item.addEventListener("click", () => callbacks.onSelectSubject(subject));
    list.appendChild(item);
  }
  container.appendChild(list);
}

// 과목 페이지: 위쪽에 "← 과목 목록" 버튼, 그 아래 과목 이름과 덱 목록.
// group이 있으면 그 묶음 페이지(뒤로 = 과목 페이지). 과목 페이지에서는 group이 붙은 덱을 묶음 단추로 모아 보여준다.
function renderSubjectPage(container, subject, decks, callbacks, group = null) {
  const backBtn = document.createElement("button");
  backBtn.type = "button";
  backBtn.className = "back-button";
  backBtn.textContent = group ? `← ${subject}` : "← 과목 목록";
  backBtn.addEventListener("click", () => callbacks.onSelectSubject(group ? subject : null));
  container.appendChild(backBtn);

  const heading = document.createElement("h1");
  heading.textContent = group ? `${subject} · ${group}` : subject;
  container.appendChild(heading);
  renderSettings(container);
  renderRecentWrongSubject(container, subject, callbacks);

  const list = document.createElement("ul");
  list.className = "deck-list";
  const groups = new Map(); // 묶음 이름 → 덱들 (index.json 순서 유지)
  for (const e of decks) {
    const g = group ? null : e.deck.group;
    if (g) {
      if (!groups.has(g)) {
        groups.set(g, []);
        list.appendChild(renderGroupItem(subject, g, groups.get(g), callbacks));
      }
      groups.get(g).push(e);
    } else {
      list.appendChild(renderDeckItem(e, callbacks));
    }
  }
  container.appendChild(list);
}

// 묶음 단추: 묶음 이름 + 덱 수·문제 수. 누르면 "과목/묶음" 페이지로.
// decks 배열은 만든 뒤에도 채워지므로 글자는 그릴 때(다음 틱) 센다.
function renderGroupItem(subject, group, decks, callbacks) {
  const item = document.createElement("li");
  item.className = "deck-item group-item";
  const titleEl = document.createElement("div");
  titleEl.className = "deck-title";
  titleEl.textContent = `📂 ${group}`;
  const countEl = document.createElement("div");
  countEl.className = "deck-count";
  queueMicrotask(() => {
    const n = decks.reduce((k, e) => k + e.validQuestions.length, 0);
    countEl.textContent = `덱 ${decks.length}개 · ${n}문제`;
  });
  item.appendChild(titleEl);
  item.appendChild(countEl);
  item.addEventListener("click", () => callbacks.onSelectSubject(`${subject}/${group}`));
  return item;
}

// ── 최근 오답 (2026-12-19) ──
// 문제마다 가장 최근 답이 틀린 것만, 가장 최근에 틀린 것부터 20문제씩 낸다. 다시 풀어 맞히면 빠진다.

// 과목 목록 화면: "전체" + 과목별 선택 버튼(오답이 있는 과목만).
function renderRecentWrongAll(container, bySubject, callbacks) {
  if (!callbacks.getRecentWrong) return;
  const list = callbacks.getRecentWrong();
  const box = document.createElement("div");
  box.className = "recent-wrong";

  const head = document.createElement("div");
  head.className = "recent-wrong-head";
  head.textContent = list.length > 0 ? `📝 최근 오답 ${list.length}문제 · 20문제씩 · 과목 고르기` : "📝 최근 오답 없음";
  box.appendChild(head);

  if (list.length > 0) {
    const counts = new Map();
    for (const item of list) {
      const subj = item.entry.deck.subject;
      counts.set(subj, (counts.get(subj) ?? 0) + 1);
    }
    const row = document.createElement("div");
    row.className = "recent-wrong-buttons";
    const add = (label, subject) => {
      const b = document.createElement("button");
      b.type = "button";
      b.textContent = label;
      b.addEventListener("click", () => callbacks.onRecentWrong(subject));
      row.appendChild(b);
    };
    add(`전체 ${list.length}`, null);
    // 과목 순서는 홈의 과목 목록 순서를 따른다.
    for (const subj of bySubject.keys()) {
      if (counts.has(subj)) add(`${subj} ${counts.get(subj)}`, subj);
    }
    box.appendChild(row);
  } else {
    const note = document.createElement("div");
    note.className = "recent-wrong-note";
    note.textContent = "틀린 문제가 생기면 여기서 과목별로 다시 풀 수 있어요.";
    box.appendChild(note);
  }
  container.appendChild(box);
}

// 과목 페이지 맨 위: 이 과목의 최근 오답 버튼.
function renderRecentWrongSubject(container, subject, callbacks) {
  if (!callbacks.getRecentWrong) return;
  const n = callbacks.getRecentWrong().filter((item) => item.entry.deck.subject === subject).length;
  const box = document.createElement("div");
  box.className = "recent-wrong";
  if (n > 0) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "recent-wrong-main";
    b.textContent = `📝 최근 오답 ${n}문제 풀기 (20문제씩, 최근 틀린 것부터)`;
    b.addEventListener("click", () => callbacks.onRecentWrong(subject));
    box.appendChild(b);
  } else {
    const note = document.createElement("div");
    note.className = "recent-wrong-note";
    note.textContent = "📝 이 과목은 최근 오답이 없어요.";
    box.appendChild(note);
  }
  container.appendChild(box);
}

// 전체 설정: 🔀 랜덤 섞기 켬/끔. 모든 덱의 문제 순서와 객관식 선지 순서에 적용된다.
// 끔(기본)이면 덱에 적힌 순서 = 배우는 순서 그대로 나온다.
function renderSettings(container) {
  const box = document.createElement("div");
  box.className = "backup-controls settings-controls";
  const btn = document.createElement("button");
  btn.type = "button";
  const label = () => {
    const on = getSetting("shuffle");
    btn.textContent = on ? "🔀 랜덤 섞기: 켬" : "🔀 랜덤 섞기: 끔 (순서대로)";
    btn.title = "모든 퀴즈의 문제·선지 순서를 섞을지 정합니다";
    btn.setAttribute("aria-pressed", on ? "true" : "false");
  };
  label();
  btn.addEventListener("click", () => {
    setSetting("shuffle", !getSetting("shuffle"));
    label();
  });
  box.appendChild(btn);
  container.appendChild(box);
}

// "기록 내보내기(JSON 다운로드)" / "기록 불러오기" 버튼.
// localStorage 접근은 하지 않고 storage.js의 exportAll/importAll만 호출한다.
function renderBackupControls(container, callbacks) {
  const box = document.createElement("div");
  box.className = "backup-controls";

  const exportBtn = document.createElement("button");
  exportBtn.type = "button";
  exportBtn.textContent = "기록 내보내기";
  exportBtn.addEventListener("click", () => {
    const data = exportAll();
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const today = new Date().toISOString().slice(0, 10);

    const link = document.createElement("a");
    link.href = url;
    link.download = `quizapp-backup-${today}.json`;
    link.click();
    URL.revokeObjectURL(url);
  });

  const importLabel = document.createElement("label");
  importLabel.className = "import-label";
  importLabel.textContent = "기록 불러오기";

  const importInput = document.createElement("input");
  importInput.type = "file";
  importInput.accept = "application/json";
  importInput.hidden = true;
  importInput.addEventListener("change", async () => {
    const file = importInput.files[0];
    importInput.value = ""; // 같은 파일을 다시 골라도 change가 발생하게 초기화
    if (!file) return;

    try {
      const data = JSON.parse(await file.text());
      const ok = window.confirm("지금 가지고 있는 기록을 불러온 파일 내용으로 덮어씁니다. 계속할까요?");
      if (!ok) return;
      if (!importAll(data)) {
        window.alert("이 파일은 퀴즈 기록 백업 파일이 아닙니다. 기존 기록은 그대로 두었습니다.");
        return;
      }
      window.alert("기록을 불러왔습니다.");
      callbacks.onImported();
    } catch (err) {
      console.error("[home] 기록 불러오기 실패:", err);
      window.alert("불러오기에 실패했습니다. 올바른 백업 파일(JSON)인지 확인해주세요.");
    }
  });

  importLabel.appendChild(importInput);
  box.appendChild(exportBtn);
  box.appendChild(importLabel);
  container.appendChild(box);
}

// 덱 전체 오류(fatal)와 문제별 오류를 "파일명 (+ id) : 이유" 형태로 모아 보여준다.
function renderErrorBox(container, entries) {
  const lines = [];

  for (const e of entries) {
    if (e.fatal) {
      lines.push(`⚠️ ${e.path}: ${e.fatal}`);
    } else if (e.questionErrors && e.questionErrors.length > 0) {
      for (const qe of e.questionErrors) {
        lines.push(`⚠️ ${e.path} (id ${qe.id}): ${qe.reasons.join(", ")}`);
      }
    }
  }

  if (lines.length === 0) return;

  const box = document.createElement("div");
  for (const text of lines) {
    const line = document.createElement("div");
    line.className = "deck-error";
    line.textContent = text;
    box.appendChild(line);
  }
  container.appendChild(box);
}

function renderDeckItem(entry, callbacks) {
  const { deck, validQuestions, questionErrors } = entry;

  const item = document.createElement("li");
  item.className = "deck-item";

  const titleEl = document.createElement("div");
  titleEl.className = "deck-title";
  titleEl.textContent = deck.title ?? "(제목 없음)";

  const countEl = document.createElement("div");
  countEl.className = "deck-count";
  const total = deck.questions.length;
  countEl.textContent =
    questionErrors.length > 0
      ? `${validQuestions.length}문제 (전체 ${total}개 중 형식 오류 ${questionErrors.length}개 제외)`
      : `${total}문제`;

  item.appendChild(titleEl);
  item.appendChild(countEl);
  item.appendChild(renderScoreLine(deck.deckId));

  item.addEventListener("click", () => callbacks.onSelectDeck(entry));

  return item;
}

// 덱의 최근/최고 점수를 한 줄로 보여준다. 아직 한 번도 안 풀었으면 안내 문구만 표시.
function renderScoreLine(deckId) {
  const { recent, best } = getDeckSummary(deckId);
  const line = document.createElement("div");
  line.className = "deck-score";

  if (!recent) {
    line.textContent = "아직 풀지 않음";
    return line;
  }

  const pct = (s) => (s.total > 0 ? Math.round((s.correct / s.total) * 100) : 0);
  const fmt = (s) => `${s.correct}/${s.total} (${pct(s)}%)`;
  line.textContent = `최근 ${fmt(recent)} · 최고 ${fmt(best)}`;
  return line;
}
