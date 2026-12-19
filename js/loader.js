// decks/index.json 과 그 안에 나열된 덱 파일들을 읽어오는 역할만 한다.
// (형식이 맞는지 검사하는 것은 3단계의 validator.js가 담당한다.)

const DECKS_BASE = "decks/";

// 덱을 고쳐 배포해도 브라우저 캐시 때문에 옛 문제가 보이지 않도록, 매번 서버에 새 버전이 있는지 확인한다.
const NO_CACHE = { cache: "no-cache" };

// decks/index.json 을 읽어 { paths, error } 를 돌려준다.
// 파일이 없거나 형식이 깨졌으면 paths는 빈 배열, error에 이유를 담는다(홈 화면에 표시, 앱은 멈추지 않음).
async function loadDeckPaths() {
  try {
    const res = await fetchRetry(`${DECKS_BASE}index.json`);
    if (!res.ok) throw new Error(`파일을 찾지 못함 (응답 ${res.status})`);
    let data;
    try {
      data = await res.json();
    } catch {
      throw new Error("JSON 문법 오류 (쉼표·따옴표·괄호 확인)");
    }
    if (!Array.isArray(data?.decks)) throw new Error('"decks" 배열이 없음');
    const valid = data.decks.filter((p) => typeof p === "string" && p.trim() !== "");
    const skipped = data.decks.length - valid.length;
    // 링크로 덱 묶음을 나눈다: index.json의 "hidden"에 적힌 폴더는 기본 주소에서 빼고, ?v=a 에서는 그 폴더만 보인다.
    const hidden = new Set(Array.isArray(data.hidden) ? data.hidden : []);
    const showHidden = new URLSearchParams(location.search).get("v") === "a";
    // "pinned"에 적힌 폴더는 그 순서대로 맨 위에 둔다(홈의 과목 순서 = 덱이 처음 나온 순서). 나머지는 index.json 순서 그대로.
    const pinned = Array.isArray(data.pinned) ? data.pinned : [];
    const rank = (p) => { const i = pinned.indexOf(p.split("/")[0]); return i < 0 ? pinned.length : i; };
    const paths = valid
      .filter((p) => hidden.has(p.split("/")[0]) === showHidden)
      .map((p, i) => [rank(p), i, p])
      .sort((a, b) => a[0] - b[0] || a[1] - b[1])
      .map(([, , p]) => p);
    return { paths, error: skipped > 0 ? `문자열이 아니거나 빈 경로 ${skipped}개를 건너뜀` : null };
  } catch (err) {
    console.error("[loader] 덱 목록을 읽지 못했습니다:", err);
    // fetch 자체가 실패하는 대표적인 경우: index.html을 더블클릭해서 file:// 로 연 경우
    const hint = location.protocol === "file:" ? " — 파일을 더블클릭하지 말고 Live Server로 여세요" : "";
    return { paths: [], error: `${err.message}${hint}` };
  }
}

// 덱 파일 하나를 읽는다. 성공하면 { ok: true, path, deck }, 실패하면 { ok: false, path, error } 를 돌려준다.
// GitHub Pages는 덱 100여 개를 한꺼번에 받으면 가끔 503 같은 일시 오류를 낸다 → 5xx·네트워크 오류면 잠깐 쉬고 최대 3번 다시 받는다.
async function fetchRetry(url, tries = 4) {
  for (let i = 1; ; i++) {
    try {
      const res = await fetch(url, NO_CACHE);
      if (res.status < 500 || i >= tries) return res;
    } catch (err) {
      if (i >= tries) throw err;
    }
    await new Promise((r) => setTimeout(r, 400 * i));
  }
}

async function loadDeck(path) {
  try {
    const res = await fetchRetry(`${DECKS_BASE}${path}`);
    if (!res.ok) throw new Error(`파일을 찾지 못함 (응답 ${res.status})`);
    let deck;
    try {
      deck = await res.json();
    } catch {
      throw new Error("JSON 문법 오류 (쉼표·따옴표·괄호 확인)");
    }
    return { ok: true, path, deck };
  } catch (err) {
    console.error(`[loader] 덱을 읽지 못했습니다 (${path}):`, err);
    return { ok: false, path, error: err.message };
  }
}

// index.json에 등록된 모든 덱을 읽어서 { indexError, results } 로 돌려준다.
// 하나가 실패해도 나머지는 계속 읽는다.
export async function loadAllDecks() {
  const { paths, error } = await loadDeckPaths();
  const results = await Promise.all(paths.map(loadDeck));
  return { indexError: error, results };
}

// 그림 경로(decks/ 기준) 목록 중 실제로 읽을 수 없는 것들을 Set으로 돌려준다.
// 파일 내용은 받지 않고 있는지만 확인한다(HEAD 요청).
export async function findMissingFiles(paths) {
  const missing = new Set();
  await Promise.all(
    [...new Set(paths)].map(async (path) => {
      try {
        const res = await fetch(`${DECKS_BASE}${path}`, { method: "HEAD" });
        if (!res.ok) missing.add(path);
      } catch {
        missing.add(path);
      }
    })
  );
  return missing;
}
