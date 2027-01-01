#!/usr/bin/env python3
"""G4 화면 검사: 만든 덱을 앱의 그리기 코드로 폰 너비(390px)에서 그려 본다.

~/study/.tools/venv/bin/python tools/synth/appcheck.py T02 [--out 폴더]   → 덱마다 모아 보기 그림, 틀리면 종료 코드 1
- 구조식 오류·그림 없음, 화면 밖으로 넘침
- 글자가 너무 작은 구조(축소율 MIN 아래), 그림 가장자리에서 잘린 글자
- 그려진 쐐기를 좌표에서 다시 읽은 배열 = SMILES의 배열 (데이터가 맞아도 그리기 라이브러리가 틀릴 수 있다)
- 고리 다리(bicyclic) 입체: 평면 그림으로는 endo/exo를 읽을 수 없으니 글로 묻는다
"""
import argparse, functools, http.server, json, os, sys, threading
from pathlib import Path

from PIL import Image
from rdkit import Chem
from rdkit.Geometry import Point3D

ROOT = Path(__file__).resolve().parents[2]
W, MIN = 390, 0.66
PAGE = '''<!doctype html><meta charset=utf-8><link rel=stylesheet href=/css/style.css><body><div id=app></div>
<script src=/js/vendor/smiles-drawer.min.js></script><script type=module>
import {render} from "/js/renderers/mcq.js"; import {renderRichText} from "/js/ui/richtext.js";
const d=await (await fetch("/decks/drugsynth/"+location.hash.slice(1)+".json")).json(), app=document.getElementById("app");
for(const q of d.questions){const b=document.createElement("div");b.className="Q";b.dataset.id=q.id;app.append(b);render(q,b,()=>{});
 const e=document.createElement("div");e.className="E";renderRichText(e,q.explanation);b.append(e)}
window.graphs=list=>list.map(s=>{const L=window.SmilesDrawer,w=new L.SvgDrawer({width:240,height:180,bondThickness:1.2,compactDrawing:false});
 w.draw(L.Parser.parse(s),document.createElementNS("http://www.w3.org/2000/svg","svg"),"light");const g=w.preprocessor.graph;
 return {v:g.vertices.map(v=>[v.value.element,v.position.x,v.position.y,!!v.value.isStereoCenter]),e:g.edges.map(e=>[e.sourceId,e.targetId,e.wedge])}});
window.done=1</script>'''
LOOK = '''()=>({sw:document.documentElement.scrollWidth,
 bad:document.body.innerText.match(/\\[(구조식 오류|그림 없음)[^\\]]*/g)||[],
 small:[...document.querySelectorAll(".Q > :not(.E) .structure:not(.reaction) svg")].map(e=>[+e.closest(".Q").dataset.id,e.getBoundingClientRect().width/e.viewBox.baseVal.width]),
 cut:[...document.querySelectorAll(".Q .structure svg :is(text,tspan)")].filter(e=>{if(e.children.length)return 0;const t=e.getBoundingClientRect(),s=e.ownerSVGElement.getBoundingClientRect(),h=t.height*.17;
  return t.width&&(t.left<s.left-2||t.right>s.right+2||t.top+h<s.top-1||t.bottom-h>s.bottom+1)}).map(e=>[+e.closest(".Q").dataset.id,e.textContent])})'''


def drawn(smi, g):
    """그려진 좌표와 쐐기 → RDKit 이 다시 읽은 표준 SMILES."""
    m = Chem.MolFromSmiles(smi)
    heavy = [i for i, v in enumerate(g["v"]) if v[0] != "H"]
    if [g["v"][i][0].upper() for i in heavy] != [a.GetSymbol().upper() for a in m.GetAtoms()]:
        return "원자 순서를 맞추지 못함"
    at = {v: k for k, v in enumerate(heavy)}
    rw = Chem.RWMol(m)
    for s, t, _ in g["e"]:                       # 그림에 적힌 H 도 원자로
        for a, b in ((s, t), (t, s)):
            if b not in at:
                at[b] = rw.AddAtom(Chem.Atom("H"))
                rw.AddBond(at[a], at[b], Chem.BondType.SINGLE)
                x = rw.GetAtomWithIdx(at[a])
                x.SetNumExplicitHs(max(0, x.GetNumExplicitHs() - 1))
    conf = Chem.Conformer(rw.GetNumAtoms())
    conf.Set3D(False)
    for i, k in at.items():
        conf.SetAtomPosition(k, Point3D(g["v"][i][1] / 20, -g["v"][i][2] / 20, 0))
    rw.AddConformer(conf)
    for a in rw.GetAtoms():
        a.SetChiralTag(Chem.ChiralType.CHI_UNSPECIFIED)
    wedges = []
    for s, t, w in g["e"]:
        if w:
            if g["v"][s][3] == g["v"][t][3]:
                return "쐐기의 좁은 끝을 알 수 없음"
            wedges.append((at[s], at[t], w) if g["v"][s][3] else (at[t], at[s], w))
    for a, b, w in wedges:                       # 좁은 끝 = 입체중심이 시작 원자여야 한다
        kind = rw.GetBondBetweenAtoms(a, b).GetBondType()
        rw.RemoveBond(a, b)
        rw.AddBond(a, b, kind)
        rw.GetBondBetweenAtoms(a, b).SetBondDir(Chem.BondDir.BEGINWEDGE if w == "up" else Chem.BondDir.BEGINDASH)
    n = rw.GetMol()
    Chem.SanitizeMol(n)
    Chem.AssignChiralTypesFromBondDirs(n)
    n = Chem.RemoveHs(n)
    Chem.AssignStereochemistry(n, cleanIt=True, force=True)
    return Chem.MolToSmiles(n)


def no_ez(s):
    return Chem.CanonSmiles(s.replace("/", "").replace("\\", ""))


def stereo_errors(where, graphs):
    out = []
    for smi, g in graphs.items():
        got = drawn(smi, g)
        if not got.isascii() or Chem.CanonSmiles(got) != no_ez(smi):
            out.append(f"{where[smi]}: 그려진 입체가 데이터와 다르다 {smi} → {got}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("theme")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    from build import TAG
    decks = sorted(p.stem for p in (ROOT / "decks/drugsynth").glob(f"{a.theme}-r*.json"))
    os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "study/.tools/pw"))
    from playwright.sync_api import sync_playwright

    class Quiet(http.server.SimpleHTTPRequestHandler):
        log_message = lambda *_: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    errs, count = [], 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(viewport=dict(width=W, height=800), device_scale_factor=1.5)
        c.route("**/_t.html", lambda r: r.fulfill(body=PAGE, content_type="text/html"))
        for deck in decks:
            g = c.new_page()
            g.on("pageerror", lambda m, d=deck: errs.append(f"{d}: {m}"))
            g.goto(f"http://127.0.0.1:{srv.server_port}/_t.html#{deck}")
            g.wait_for_function("window.done", timeout=30000)
            info = g.evaluate(LOOK)
            errs += [f"{deck}: {x}" for x in info["bad"]] + ([f"{deck}: 화면 너비를 넘침 {info['sw']}px"] if info["sw"] > W else [])
            errs += sorted({f"{deck} {i}번: 구조 글자가 너무 작다 (축소율 {s:.2f})" for i, s in info["small"] if s < MIN})
            errs += sorted({f"{deck} {i}번: 그림 가장자리에서 글자가 잘린다 ({x})" for i, x in info["cut"]})
            where = {}
            for q in json.loads((ROOT / f"decks/drugsynth/{deck}.json").read_text(encoding="utf-8"))["questions"]:
                for kind, v in TAG.findall("\n".join([q["question"], *q.get("choices", []), q["explanation"]])):
                    for s in [v] if kind == "smi" else v.split("|")[0].replace(">>", ".").split("."):
                        if "@" in s:
                            where.setdefault(s, f"{deck} {q['id']}번")
                            m = Chem.MolFromSmiles(s)
                            rings = [set(x) for x in m.GetRingInfo().AtomRings()]
                            if any(len(x & y) > 2 for x in rings for y in rings if x is not y):
                                errs.append(f"{deck} {q['id']}번: 다리 고리의 입체를 평면 그림으로 물었다 {s}")
            count += len(where)
            errs += stereo_errors(where, dict(zip(where, g.evaluate("l=>graphs(l)", list(where)))))
            if a.out:
                a.out.mkdir(parents=True, exist_ok=True)
                g.add_style_tag(content=".E{display:none}#app{max-width:none;padding:4px}.Q{break-inside:avoid;border-bottom:4px solid #888;width:382px}")
                g.set_viewport_size(dict(width=W * 5, height=800))
                g.add_style_tag(content="body,#app{width:1940px;max-width:none}#app{columns:5;column-gap:6px}")
                g.screenshot(path=a.out / f"{deck}.png", full_page=True)
            g.close()
        b.close()
    srv.shutdown()
    print("\n".join("❌ " + e for e in dict.fromkeys(errs)) or f"✅ 화면 검사 통과: 덱 {len(decks)}개, 입체 구조 {count}개")
    sys.exit(bool(errs))


if __name__ == "__main__":
    main()
