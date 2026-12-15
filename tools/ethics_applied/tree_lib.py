import re
NB = "　"

def parse(path):
    nodes = []
    stack = []
    for ln in open(path, encoding="utf-8"):
        if not ln.strip():
            continue
        ind = (len(ln) - len(ln.lstrip(" "))) // 2
        parts = [p.strip() for p in ln.strip().split("|")]
        while len(parts) < 4:
            parts.append("")
        name, al, phrase, note = parts[:4]
        container = name.startswith("~")
        name = name.lstrip("~")
        key = name
        m = re.match(r"(.*)\{(.*)\}$", name)
        if m:
            name, key = m.group(1), m.group(2)
        n = dict(name=name, key=key, aliases=[a.strip() for a in al.split(",") if a.strip()],
                 phrase=phrase, note=note, container=container, children=[], depth=ind)
        stack = stack[:ind]
        n["parent"] = stack[-1] if stack else None
        if stack:
            stack[-1]["children"].append(n)
        stack.append(n)
        nodes.append(n)
    return nodes

def ancestors(n):
    out = []
    p = n["parent"]
    while p:
        out.append(p)
        p = p["parent"]
    return out[::-1]

def particle(phrase):
    for ch in reversed(phrase):
        if "가" <= ch <= "힣":
            return "은" if (ord(ch) - 0xAC00) % 28 else "는"
        if ch.isalnum():
            return "은"
    return "은"

def inline_children(n, limit=6):
    names = [c["name"] for c in n["children"]]
    if not names:
        return ""
    s = " · ".join(names[:limit]) + (" …" if len(names) > limit else "")
    return " ─ " + s

def flow(target, top):
    """text tree from `top` down to target; siblings inline; target's children shown."""
    path = ancestors(target) + [target]
    path = path[path.index(top):]
    lines = [top["name"] + ("  ← 여기" if top is target else "")]
    def draw(node, prefix, level):
        kids = node["children"]
        for i, c in enumerate(kids):
            last = i == len(kids) - 1
            conn = "└ " if last else "├ "
            onpath = level + 1 < len(path) and c is path[level + 1]
            if c is target:
                lines.append(prefix + conn + c["name"] + "  ← 여기")
                sub = prefix + (NB + NB if last else "│" + NB)
                for j, g in enumerate(c["children"]):
                    gl = j == len(c["children"]) - 1
                    lines.append(sub + ("└ " if gl else "├ ") + g["name"] + inline_children(g))
            elif onpath:
                lines.append(prefix + conn + c["name"])
                draw(c, prefix + (NB + NB if last else "│" + NB), level + 1)
            else:
                lines.append(prefix + conn + c["name"] + inline_children(c))
    if top is target:
        for j, g in enumerate(target["children"]):
            gl = j == len(target["children"]) - 1
            lines.append(("└ " if gl else "├ ") + g["name"] + inline_children(g))
    else:
        draw(top, "", 0)
    return "\n".join(lines)
