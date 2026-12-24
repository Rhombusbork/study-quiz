// 주관식 렌더러. mcq.js와 같은 모양(render(question, container, onAnswer))을 따른다.

import { registerRenderer } from "./registry.js";
import { renderRichText } from "../ui/richtext.js";
import { SYNONYM_GROUPS } from "./synonyms.js";

// 그리스 문자 → 알파벳 (Gsα = gsa, β-제거 = b-제거). 아래 isCorrect에서 모양이 닮은 알파벳(LOOK)도 인정.
const GREEK = {
  α: "a", β: "b", γ: "g", δ: "d", ε: "e", ϵ: "e", ζ: "z", η: "h", θ: "th", ι: "i", κ: "k",
  λ: "l", μ: "u", ν: "n", ξ: "x", ο: "o", π: "p", ρ: "r", σ: "s", ς: "s", τ: "t", υ: "u",
  φ: "ph", ϕ: "ph", χ: "ch", ψ: "ps", ω: "w",
};

// 비교 전 정규화: 공백 제거 → NFKC(위·아래 첨자 ⁺ ₂ → + 2, µ → μ) → 소문자 → 그리스 문자 → 알파벳 → 빼기·대시 기호 통일 → 프라임(′)·둥근 따옴표를 ' 로
// 모양이 닮은 알파벳(γ → y, ν → v, ρ → p, μ → m …). 키보드로 그리스 문자를 못 칠 때 이것도 인정한다 (2026-12-13, "GBy").
const LOOK = { μ: "m", γ: "y", ν: "v", ρ: "p", ω: "w", η: "n", χ: "x", τ: "t", ι: "i", κ: "k", ο: "o", υ: "u" };
function normalize(s, look = false) {
  return s.trim().replace(/\s+/g, "").normalize("NFKC").toLowerCase()
    .replace(/[α-ωϵϕ]/g, (c) => (look && LOOK[c]) || GREEK[c] || c)
    .replace(/<?-+>|=>|[⟶➝➔]/g, "→") // 화살표: 3'->5' = 3′→5′ (2026-12-14)
    .replace(/[−–—‐]/g, "-")
    .replace(/-/g, "") // 하이픈·빼기 무시: caspase-3 = caspase3, Bcl-2 = Bcl2, Cl⁻이 = Cl-이 (전하 −도 같이 무시)
    .replace(/[′’‘`´]/g, "'")
    .replace(/°c/g, "도"); // 95 °C = 95도 = 95℃ (2026-12-14)
}

// 키워드 끝의 어미·조사를 떼어 "줄기"만 남긴다(커진다 → 커, 높고 → 높, 단량체를 → 단량체).
// 어미(다·고·며 꼴)는 한 글자까지 남기고, 조사(이·가·를 …)는 명사가 잘리지 않게 두 글자 이상 남을 때만 뗀다.
const VERB_END = ["되어야", "해야", "아야", "어야", "된다", "한다", "진다", "는다", "하다", "되다", "이다", "하고", "되고", "하며", "해서", "이며", "이고", "다", "고", "며", "함", "됨", "짐"];
const PARTICLE = ["으로", "에서", "까지", "부터", "에게", "은", "는", "이", "가", "을", "를", "에", "의", "로", "도", "와", "과"];
function stem(k) {
  for (const e of VERB_END) if (k.length - e.length >= 1 && k.endsWith(e)) return k.slice(0, -e.length);
  for (const e of PARTICLE) if (k.length - e.length >= 2 && k.endsWith(e)) return k.slice(0, -e.length);
  return k;
}

// 같은 뜻 다른 표기(synonyms.js): 핵심어(괄호 부분을 뺀 것도)가 묶음에 있으면 묶음의 다른 이름도 인정.
const SYN = new Map();
for (const g of SYNONYM_GROUPS) for (const n of g) {
  const key = normalize(n);
  SYN.set(key, [...new Set([...(SYN.get(key) || []), ...g])]);
}
function variants(k) {
  const out = [k, k.replace(/\s*\([^()]*\)/g, "")]; // 괄호 부분은 안 써도 됨: 내인성(안) = 내인성
  for (const t of [k, k.replace(/\s*\([^()]*\)/g, "")]) for (const n of SYN.get(normalize(t)) || []) out.push(n);
  return [...new Set(out)];
}

// 키워드 하나가 답 안에 들어 있나 (μ는 u·m 둘 다, 같은 뜻 다른 표기도)
function hasKeyword(normInput, k) {
  // "A + B"(띄어 쓴 +)는 A와 B 둘 다 있어야 한다. (n+1, Na⁺처럼 붙은 +는 그대로)
  // "A, B, C"(쉼표 목록 하나가 굵은 핵심어)는 쉼표 덩어리마다 따로 본다(모두 필요, 덩어리 안은 낱말 절반 규칙).
  const parts = k.split(/\s+\+\s+|,\s+/);
  if (parts.length > 1) return parts.every((p) => hasKeyword(normInput, p));
  return variants(k).some((v) => hasOne(normInput, v));
}

// 여러 낱말 키워드("GTPase 활성이 멈춰")는 낱말별로 본다: 한 글자 낱말(B 소단위의 B)과 영문·숫자 낱말은 꼭 있어야 하고,
// 두 글자 이상 낱말은 절반(올림) 이상 있으면 된다. 붙여 쓴 그대로 있어도 맞다.
function hasOne(normInput, k) {
  return [false, true].some((mu) => {
    const nk = normalize(k, mu);
    if (nk === "" || normInput.includes(stem(nk))) return true;
    // 낱말은 공백·/·로 나눈다(Bax/Bak = Bax Bak). 낱말마다 같은 뜻 다른 표기도 인정(미토콘드리아 = mitochondria).
    // +·→ 같은 기호만 있는 낱말은 뺀다(세라마이드 + 포스포콜린 = 세라마이드와 포스포콜린).
    const raw = k.trim().split(/[\s/·]+/).filter((w) => /[\p{L}\p{N}]/u.test(w))
      // "2개와"·"1분자" 같은 개수 낱말은 숫자만 보면 된다 (2026-12-13, "Na+ 2 glu 1 분자"가 오답 처리됨).
      .map((w) => w.replace(/^(\d+)(개|분자)[가-힣]*$/, "$1"));
    if (raw.length < 2) return false;
    // 이온 전하(²⁺·⁺)는 안 써도 된다: Ca²⁺ = Ca (2026-12-13, "장내 Ca 흡수"가 오답 처리됨)
    const has = (w) => [w, ...(SYN.get(normalize(w)) || [])].some((v) => {
      const n = stem(normalize(v, mu));
      return normInput.includes(n) || (/^[a-z]{1,2}\d?\+$/.test(n) && normInput.includes(n.replace(/\d?\+$/, "")));
    });
    // 영문·숫자가 든 낱말(G1, CDK4)은 용어라 꼭 있어야 한다 (2026-12-13, "G1에서 멈춘다"에 "성장을 멈춘다"가 정답 처리됨).
    const must = (w) => (stem(normalize(w, mu)).length === 1 && !/^[가-힣]$/.test(w)) || /[A-Za-z0-9]/.test(w);
    const one = raw.filter(must), long = raw.filter((w) => !must(w) && stem(normalize(w, mu)).length > 1); // 한글 한 글자(든·및)는 세지 않는다
    return one.every(has) && long.filter(has).length >= Math.ceil(long.length / 2);
  });
}

// 핵심어가 "이름+번호"(caspase-8, M3, CDK4)인데 답에 같은 이름+다른 번호만 있으면 true.
function wrongNumber(spacedInput, k) {
  const m = normalize(k).match(/^(.*[a-z가-힣])-?(\d+)$/);
  if (!m || m[1].length < 1) return false;
  const re = new RegExp("(?<![a-z])" + m[1].replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[-\\s]?(\\d+)", "g");
  return [...spacedInput.matchAll(re)].some((x) => x[1] !== m[2]);
}

// 정답 문자열이 "핵심어 · 핵심어 · …" 꼴의 긴 답(족보 서술형)이면 "·"로 나눈 덩어리를 자동 키워드로 쓴다.
// 덩어리 하나는 그 안 낱말(두 글자 이상, 기호 제외)의 절반 이상이 답에 있으면 맞은 것으로 본다.
const STOP = new Set(["vs", "및", "또는", "등"]);
function autoChunks(answer) {
  const a = String(answer);
  if (!a.includes("·") && a.replace(/\s/g, "").length <= 25) return null;
  return a.split("·").map((c) => c.trim()).filter(Boolean).map((text) => {
    const words = text.split(/[\s,/()[\]\-]+/).map((w) => w.replace(/[^0-9A-Za-z가-힣α-ωΑ-Ω'′+]/g, ""));
    return { text, words: [...new Set(words.filter((w) => w.length >= 2 && !STOP.has(w.toLowerCase())))] };
  }).filter((c) => c.words.length);
}

// 엄격 채점("strict": true, 윤리학 응용 포함관계 덱). 기본 채점은 정답 글자가 답 안에 들어 있기만 하면 맞고
// 여러 낱말 정답은 낱말 절반만 있어도 맞아서, 다른 개념("적극적 선행")을 써도 "선행"이 정답 처리됐다. (2026-12-16)
// - 정답 하나: 띄어쓰기·하이픈·대소문자·괄호 부분·끝의 조사/"이다"만 빼고 정답(또는 인정 답·같은 뜻 표기)과 똑같아야 한다.
//   끝에 "원칙"/"의 원칙"을 붙인 것은 인정(해악금지의 원칙 = 해악금지).
// - 묶음(keywords): 핵심어가 하나도 빠짐없이 통째로 들어 있어야 하고, 구성 요소에 없는 말(두 글자 이상)이 더 있으면 오답.
const STRICT_FILL = ["이다", "입니다", "임", "원칙", "조건", "단계", "그리고", "및", "등", "대"];
function strictForms(k) {
  const out = new Set();
  for (const v of variants(k)) {
    const n = normalize(v).replace(/[()]/g, "");
    if (n) out.add(n);
  }
  return [...out];
}
function strictCore(normInput) {
  let t = normInput.replace(/^[\s"'“”‘’(]+|[\s"'“”‘’).!?。]+$/g, "");
  for (const e of ["입니다", "이다", "임", "다"]) if (t.length - e.length >= 2 && t.endsWith(e)) { t = t.slice(0, -e.length); break; }
  return t;
}
function gradeStrict(input, question) {
  const normInput = normalize(input);
  if (normInput === "") return { correct: false, missing: [] };
  const answers = Array.isArray(question.answer) ? question.answer : [question.answer];
  const kws = Array.isArray(question.keywords) && question.keywords.length ? question.keywords : null;
  if (!kws) {
    const core = strictCore(normInput);
    const cands = new Set([core, stem(core)]);
    for (const c of [...cands]) for (const suf of ["의원칙", "원칙"]) if (c.endsWith(suf) && c.length > suf.length + 1) cands.add(c.slice(0, -suf.length));
    const ok = answers.some((a) => strictForms(String(a)).some((f) => cands.has(f) || cands.has(stem(f))));
    return { correct: ok, missing: [] };
  }
  const missing = kws.filter((k) => !strictForms(k).some((f) => normInput.includes(f)));
  // 구성 요소(정답 "A · B · C")·핵심어와 그 낱말들을 지우고 남는 말이 있으면 쓸데없는(틀린) 항목을 더 쓴 것
  const members = String(answers[0]).split(/\s*·\s*/);
  const pieces = new Set();
  for (const m of [...members, ...kws]) {
    for (const f of strictForms(m)) pieces.add(f);
    for (const w of m.split(/[\s·/]+/)) for (const f of strictForms(w)) if (f.length >= 2) pieces.add(f);
  }
  let rest = normInput;
  for (const f of [...pieces].sort((a, b) => b.length - a.length)) rest = rest.split(f).join("|");
  const fill = new Set(STRICT_FILL.map((w) => normalize(w)));
  const extra = rest.split(/[|,.·/\\→>:;()\[\]0-9~-]+/).map((w) => w.trim())
    .map((w) => (w.length >= 2 ? stem(w) : w)).filter((w) => w.length >= 2 && /[\p{L}]/u.test(w) && !fill.has(w));
  return { correct: !missing.length && !extra.length, missing, wrong: [], extra };
}

// 채점: 순서·조사·동사 꼴은 보지 않고 핵심어만 본다. { correct, missing } 를 돌려준다.
// - keywords가 있으면: minKeywords개(없으면 전부) 이상 들어 있으면 정답. (정련 덱 순수 질문은 4개 이상이면 60%)
// - 없고 정답이 긴 핵심어 목록이면: "·" 덩어리의 절반(내림) 이상이 들어 있으면 정답.
// - 그 밖에는: 정답(배열이면 그중 하나)의 줄기가 답에 들어 있으면 정답.
function grade(input, question) {
  if (question.strict) return gradeStrict(input, question);
  const normInput = normalize(input);
  if (normInput === "") return { correct: false, missing: [] };
  const answers = Array.isArray(question.answer) ? question.answer : [question.answer];
  const kws = Array.isArray(question.keywords) && question.keywords.length ? question.keywords : null;
  if (kws) {
    const need = question.minKeywords ?? kws.length;
    const missing = kws.filter((k) => !hasKeyword(normInput, k));
    // 번호만 다른 틀린 답(caspase-8 자리에 caspase-9, M3 자리에 M2)을 쓰면 핵심어 수가 넘어도 오답.
    const wrong = missing.filter((k) => wrongNumber(input.normalize("NFKC").toLowerCase(), k));
    return { correct: !wrong.length && kws.length - missing.length >= need, missing, wrong };
  }
  const chunks = autoChunks(answers[0]);
  if (chunks && chunks.length) {
    const missing = chunks.filter((c) => c.words.filter((w) => hasKeyword(normInput, w)).length < Math.ceil(c.words.length / 2)).map((c) => c.text);
    return { correct: chunks.length - missing.length >= Math.max(1, Math.floor(chunks.length / 2)), missing };
  }
  return { correct: answers.some((a) => hasKeyword(normInput, String(a))), missing: [] };
}

// question: 문제 객체(전역 ID qid 포함), container: 그릴 DOM 요소
// onAnswer: 사용자가 답을 확정하면 호출 → { correct, response }. "맞은 걸로 처리"를 누르면 다시 호출된다.
export function render(question, container, onAnswer) {
  container.innerHTML = "";

  const qText = document.createElement("p");
  qText.className = "question-text";
  renderRichText(qText, question.question);
  container.appendChild(qText);

  // hint(선택): [💡 힌트]를 눌러야 보인다. 서술형의 지정 용어 등 (2026-12-14)
  if (question.hint) {
    const hintBtn = document.createElement("button");
    hintBtn.type = "button";
    hintBtn.className = "hint-btn";
    hintBtn.textContent = "💡 힌트";
    const hintBox = document.createElement("p");
    hintBox.className = "hint-text";
    hintBox.hidden = true;
    renderRichText(hintBox, question.hint);
    hintBtn.addEventListener("click", () => {
      hintBox.hidden = !hintBox.hidden;
      hintBtn.blur();
    });
    container.appendChild(hintBtn);
    container.appendChild(hintBox);
  }

  const form = document.createElement("form");
  form.className = "short-form";

  // 한 줄로 시작해 글이 길어지면 줄바꿈되며 칸이 늘어난다(긴 서술도 전체가 보임). Enter = 제출 그대로. (2026-12-14)
  const input = document.createElement("textarea");
  input.rows = 1;
  input.className = "short-input";
  input.autocomplete = "off";
  input.spellcheck = false;
  const fit = () => { input.style.height = "auto"; input.style.height = `${input.scrollHeight + 2}px`; };
  input.addEventListener("input", fit);
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      e.stopPropagation(); // 제출 직후 quiz.js가 같은 Enter로 '다음'까지 누르지 않게
      form.requestSubmit();
    }
  });
  // 폰 키보드는 Enter keydown을 안 보내고 줄바꿈만 넣는 경우가 있어, 그 줄바꿈도 제출로 바꾼다 (2026-12-14)
  let shiftHeld = false;
  input.addEventListener("keydown", (e) => { shiftHeld = e.shiftKey; });
  input.addEventListener("beforeinput", (e) => {
    if (e.inputType === "insertLineBreak" && !shiftHeld) {
      e.preventDefault();
      form.requestSubmit();
    }
  });
  form.appendChild(input);

  const submitBtn = document.createElement("button");
  submitBtn.type = "submit";
  submitBtn.textContent = "제출 (Enter)";
  form.appendChild(submitBtn);

  container.appendChild(form);
  input.focus();

  let answered = false;

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (answered) return;
    answered = true;

    const response = input.value;
    const { correct, missing, wrong = [], extra = [] } = grade(response, question);

    input.disabled = true;
    submitBtn.disabled = true;

    const resultLine = document.createElement("p");
    resultLine.className = correct ? "short-result correct" : "short-result wrong";
    resultLine.textContent = correct ? "정답입니다." : "오답입니다.";
    container.appendChild(resultLine);

    // 핵심어 채점이면 빠진 핵심어를 보여 준다(정답이어도 일부가 빠졌으면 알려 줌)
    if (wrong.length) {
      const wLine = document.createElement("p");
      wLine.className = "short-answer";
      wLine.textContent = `번호가 틀림: ${wrong.join(", ")} 자리에 다른 번호를 씀`;
      container.appendChild(wLine);
    }
    if (extra && extra.length) {
      const exLine = document.createElement("p");
      exLine.className = "short-answer";
      exLine.textContent = `구성 요소가 아닌 말: ${extra.join(", ")}`;
      container.appendChild(exLine);
    }
    if (missing.length) {
      const missLine = document.createElement("p");
      missLine.className = "short-answer";
      missLine.textContent = `빠진 핵심어: ${missing.join(", ")}`;
      container.appendChild(missLine);
    }

    if (!correct) {
      const answers = Array.isArray(question.answer) ? question.answer : [question.answer];
      const ansLine = document.createElement("p");
      ansLine.className = "short-answer";
      renderRichText(ansLine, `정답: ${answers[0]}`); // 첫 번째가 대표 정답(나머지는 표기만 다른 인정 답)
      container.appendChild(ansLine);

      const fixBtn = document.createElement("button");
      fixBtn.type = "button";
      fixBtn.className = "fix-correct-btn";
      fixBtn.textContent = "맞은 걸로 처리 (Shift+Enter)";
      fixBtn.addEventListener("click", () => {
        fixBtn.disabled = true;
        resultLine.textContent = "정답으로 정정됨";
        resultLine.className = "short-result correct";
        onAnswer({ correct: true, response });
      });
      container.appendChild(fixBtn);
    }

    if (question.explanation) {
      const exp = document.createElement("p");
      exp.className = "explanation";
      renderRichText(exp, question.explanation);
      container.appendChild(exp);
    }

    onAnswer({ correct, response });
  });
}

registerRenderer("short", render);
