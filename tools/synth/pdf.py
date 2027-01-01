"""메커니즘 문제지·정답지 PDF (A4). build.py 가 부른다: 문제지 = 문제판 + 그릴 빈자리, 정답지 = 해설 그림."""
import io

import pymupdf

from mech import F_MID, FONT, GRAY, TOP, _runs

W, H = pymupdf.paper_size("a4")
M, SCALE = 36, 0.42                            # 여백 pt, 그림 1px = 0.42pt (그림 글자 25px → 10.5pt)


class Sheet:
    def __init__(self, head):
        self.doc, self.head, self.y = pymupdf.open(), head, H
        self.font = pymupdf.Font(fontfile=FONT)

    def write(self, x, y, s, size, color=(0, 0, 0)):
        tw = pymupdf.TextWriter(self.page.rect)
        for ch, f, dy in _runs(s, F_MID):          # 위·아래 첨자를 그림과 같은 크기로 (글꼴의 첨자 글자는 점처럼 작다)
            k = size / F_MID.size
            small = f is not F_MID
            tw.append((x, y + (size * 0.15 if dy > 0 else -size * 0.35 if small else 0)), ch, font=self.font, fontsize=f.size * k)
            x += self.font.text_length(ch, f.size * k)
        tw.write_text(self.page, color=color)

    def new(self):
        self.page = self.doc.new_page(width=W, height=H)
        g = [c / 255 for c in GRAY]
        self.write(M, 30, self.head, 10, g)
        n = str(len(self.doc))
        self.write(W - M - self.font.text_length(n, 10), 30, n, 10, g)
        self.page.draw_line((M, 36), (W - M, 36), color=(.8, .8, .8))
        self.y = 50

    def size(self, im, limit=H - 110):
        k = min(SCALE, (W - 2 * M) / im.width, limit / im.height)
        return im.width * k, im.height * k

    def need(self, h):
        if self.y + h > H - M:
            self.new()

    def title(self, s, keep=0):
        """keep = 제목과 같은 쪽에 있어야 하는 높이."""
        self.need(24 + keep)
        self.write(M, self.y + 13, s, 13)
        self.y += 24

    def image(self, im):
        w, h = self.size(im)
        self.need(h)
        b = io.BytesIO()
        im.save(b, "PNG")
        self.page.insert_image((M, self.y, M + w, self.y + h), stream=b.getvalue())
        self.y += h + 10

    def save(self, path):
        self.doc.subset_fonts()
        self.doc.save(path, garbage=4, deflate=True)


def make(themes, out_q, out_a, name):
    """themes = [(테마, {메커니즘 id: pictures() 결과})]. 합본(Z3)도 여러 테마를 넘기면 된다."""
    q, a = Sheet(f"{name}  메커니즘 문제지"), Sheet(f"{name}  메커니즘 정답지")
    n = 0
    for t, pics in themes:
        for m in t["mechanisms"]:
            n += 1
            p, k = dict(pics[m["id"]]), len(m["steps"])
            p["q"] = p["q"].crop((0, TOP - 8, *p["q"].size))       # 제목은 글로 적으므로 그림의 제목 띠는 뺀다
            head = f"{n}. {m['title']}"
            space = min(150 * k, H - 130 - q.size(p["q"])[1])      # 한 단계에 약 5 cm
            q.title(head, q.size(p["q"])[1] + space)
            q.image(p["q"])
            q.y += space
            a.title(head, a.size(p["s1"])[1])
            for i in range(1, k + 1):
                a.image(p[f"s{i}"])
            a.y += 8
    q.save(out_q)
    a.save(out_a)
