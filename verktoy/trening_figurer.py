"""SVG-figurer til treningsoppgavene. Brukes av lag_trening.py.

Figurene er enkle strektegninger i samme stil som oppgavesettene: geometri og gitte
laster er tegnet, mens kreftene du skal finne, tegner du selv.
"""
from math import cos, radians, sin, tan, pi, atan2, degrees

INK = "#0F2742"
LAST = "#B45309"     # gitte krefter og laster
KRAFT = "#0E7490"    # krefter i løsningsfigurer
GRA = "#64748B"
FLATE = "#E2E8F0"
VANN = "#BAE6FD"


class Svg:
    def __init__(self, w, h, tittel):
        self.w, self.h, self.tittel, self.deler = w, h, tittel, []

    def add(self, s):
        self.deler.append(s)

    def linje(self, x1, y1, x2, y2, farge=INK, b=2, strek=None):
        d = f' stroke-dasharray="{strek}"' if strek else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{farge}" stroke-width="{b}"{d}/>')

    def pil(self, x1, y1, x2, y2, farge=LAST, b=2.6, tekst=None, tx=None, ty=None, anker="middle", stor=15):
        """Pil fra (x1,y1) til spissen (x2,y2)."""
        v = atan2(y2 - y1, x2 - x1)
        L = 12
        ax, ay = x2 - L * cos(v), y2 - L * sin(v)
        self.linje(x1, y1, ax, ay, farge, b)
        p1 = (x2, y2)
        p2 = (ax + 5.5 * cos(v + pi / 2), ay + 5.5 * sin(v + pi / 2))
        p3 = (ax - 5.5 * cos(v + pi / 2), ay - 5.5 * sin(v + pi / 2))
        self.add(f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{farge}"/>')
        if tekst:
            self.tekst(tx, ty, tekst, farge=farge, anker=anker, stor=stor, fet=True)

    def tekst(self, x, y, t, farge=INK, anker="middle", stor=15, fet=False, kursiv=False):
        w = ' font-weight="700"' if fet else ""
        k = ' font-style="italic"' if kursiv else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{farge}" font-size="{stor}" text-anchor="{anker}"{w}{k}>{t}</text>')

    def poly(self, pkt, fyll="none", farge=INK, b=2):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pkt)
        self.add(f'<polygon points="{p}" fill="{fyll}" stroke="{farge}" stroke-width="{b}" stroke-linejoin="round"/>')

    def rekt(self, x, y, w, h, fyll="none", farge=INK, b=2, r=0):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fyll}" stroke="{farge}" stroke-width="{b}"/>')

    def sirkel(self, x, y, r, fyll="none", farge=INK, b=2):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fyll}" stroke="{farge}" stroke-width="{b}"/>')

    def bue(self, cx, cy, r, fra, til, farge=INK, b=1.6):
        """Bue med vinkler i grader målt mot klokka fra positiv x-akse (skjermens y peker ned)."""
        if til < fra:
            fra, til = til, fra
        x1, y1 = cx + r * cos(radians(fra)), cy - r * sin(radians(fra))
        x2, y2 = cx + r * cos(radians(til)), cy - r * sin(radians(til))
        stor = 1 if abs(til - fra) > 180 else 0
        self.add(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {stor} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{farge}" stroke-width="{b}"/>')

    def skravur(self, x1, y, x2, ned=True, farge=INK):
        self.linje(x1, y, x2, y, farge, 2)
        x = x1
        while x < x2:
            self.linje(x, y, x - 8, y + (10 if ned else -10), farge, 1.2)
            x += 10

    def vegg(self, x, y1, y2, venstre=True):
        self.linje(x, y1, x, y2, INK, 2.4)
        y = y1
        while y < y2:
            self.linje(x, y, x - 10 if venstre else x + 10, y + 8, INK, 1.2)
            y += 10

    def maal(self, x1, x2, y, t):
        """Horisontal målelinje med tekst over."""
        self.linje(x1, y, x2, y, GRA, 1.2)
        for x in (x1, x2):
            self.linje(x, y - 6, x, y + 6, GRA, 1.2)
        self.tekst((x1 + x2) / 2, y - 6, t, farge=GRA, stor=13)

    def maal_v(self, x, y1, y2, t, side=1):
        self.linje(x, y1, x, y2, GRA, 1.2)
        for y in (y1, y2):
            self.linje(x - 6, y, x + 6, y, GRA, 1.2)
        self.tekst(x + 8 * side, (y1 + y2) / 2 + 5, t, farge=GRA, stor=13, anker="start" if side > 0 else "end")

    def fastlager(self, x, y):
        self.poly([(x, y), (x - 13, y + 20), (x + 13, y + 20)], fyll="#FFFFFF")
        self.sirkel(x, y, 3.5, fyll=INK)
        self.skravur(x - 20, y + 20, x + 20)

    def rullelager(self, x, y):
        self.poly([(x, y), (x - 13, y + 16), (x + 13, y + 16)], fyll="#FFFFFF")
        for dx in (-7, 7):
            self.sirkel(x + dx, y + 20, 4)
        self.skravur(x - 20, y + 24, x + 20)

    def svg(self):
        hode = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{self.tittel}" '
                f'font-family="system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif">')
        return hode + f"<title>{self.tittel}</title>" + "".join(self.deler) + "</svg>\n"


# ---------------------------------------------------------------- krefter
def skraplan(vinkel, tekst_vinkel, tittel, w=520, h=260, kasse="m", tau=None, trinse=None, krefter=None, dekk=False):
    """Skråplan som stiger mot høyre. tau = vinkel (grader) mellom tau og planet.
    trinse = tekst på loddet som henger over en trinse på toppen. krefter = løsningsfigur."""
    s = Svg(w, h, tittel)
    a = radians(vinkel)
    topp = 70 if trinse else 40
    x0, y0 = 50, h - 40
    bredde = min(w - (180 if trinse else 130), (y0 - topp) / tan(a))
    lengde = bredde / cos(a)
    x1, y1 = x0 + bredde, y0 - lengde * sin(a)
    if dekk:
        s.add(f'<polygon points="{x0},{y0} {x1:.1f},{y1:.1f} {x1:.1f},{y1 + 14:.1f} {x0},{y0 + 14}" fill="{FLATE}" stroke="{INK}" stroke-width="2"/>')
        s.linje(x0, y0, x0 + 170, y0, GRA, 1.2, "5 4")
        s.tekst(x0 + 174, y0 + 4, "horisontalt", farge=GRA, anker="start", stor=12)
        s.tekst(x1 + 8, y1 + 26, "dekk", farge=GRA, anker="start", stor=13)
    else:
        s.poly([(x0, y0), (x1, y1), (x1, y0)], fyll=FLATE)
    s.bue(x0, y0, 62, 0, vinkel)
    s.tekst(x0 + 72 * cos(a / 2) + 6, y0 - 72 * sin(a / 2) + 6, tekst_vinkel, anker="start")
    t = 0.42 if trinse is None else 0.5
    cx, cy = x0 + t * lengde * cos(a), y0 - t * lengde * sin(a)
    bw, bh = (96, 62) if krefter else (74, 48)
    ux, uy = cos(a), -sin(a)            # langs planet, oppover
    nx, ny = -sin(a), -cos(a)           # normalt ut fra planet
    p = [(cx - bw / 2 * ux, cy - bw / 2 * uy), (cx + bw / 2 * ux, cy + bw / 2 * uy)]
    p += [(p[1][0] + bh * nx, p[1][1] + bh * ny), (p[0][0] + bh * nx, p[0][1] + bh * ny)]
    s.poly(p, fyll="#FFFFFF")
    mx, my = cx + bh / 2 * nx, cy + bh / 2 * ny
    if kasse:
        s.tekst(mx, my + 5, kasse, fet=True, kursiv=True)
    if tau is not None:
        b = a + radians(tau)
        ex, ey = cx + bw / 2 * ux + bh / 2 * nx, cy + bw / 2 * uy + bh / 2 * ny
        s.pil(ex, ey, ex + 120 * cos(b), ey - 120 * sin(b), LAST, tekst="S", tx=ex + 132 * cos(b), ty=ey - 132 * sin(b))
        s.linje(ex, ey, ex + 110 * ux, ey + 110 * uy, GRA, 1.2, "5 4")
        s.bue(ex, ey, 58, vinkel, vinkel + tau, LAST)
        s.tekst(ex + 66 * cos(a + radians(tau / 2)) + 4, ey - 66 * sin(a + radians(tau / 2)) + 5, f"{tau}°", farge=LAST, anker="start", stor=14)
    if trinse is not None:
        r = 16
        px, py = x1 + r * sin(a) + 2, y1 - r * cos(a) - 2
        s.linje(x1, y1, px, py, INK, 3)
        ex, ey = cx + bw / 2 * ux + bh / 2 * nx, cy + bw / 2 * uy + bh / 2 * ny
        tx, ty = px + r * nx, py + r * ny
        s.linje(ex, ey, tx, ty, INK, 1.8)
        s.sirkel(px, py, r, fyll="#FFFFFF")
        s.sirkel(px, py, 3, fyll=INK)
        s.linje(px + r, py, px + r, py + 110, INK, 1.8)
        s.rekt(px + r - 26, py + 110, 52, 40, fyll="#FFFFFF")
        s.tekst(px + r, py + 136, trinse, fet=True, kursiv=True, stor=14)
    if krefter:
        LG = krefter["G"]
        gx, gy = LG * sin(a), LG * cos(a)
        sub = lambda b: f"<tspan baseline-shift='sub' font-size='11'>{b}</tspan>"

        def kraft(dx, dy, navn, b=2.6, farge=KRAFT, avst=16):
            ln = (dx * dx + dy * dy) ** 0.5
            s.pil(mx, my, mx + dx, my + dy, farge, b=b, tekst=navn,
                  tx=mx + dx * (1 + avst / ln), ty=my + dy * (1 + avst / ln) + 5)

        # komponentene stiplet, så G, N og R
        s.linje(mx + gx * ux * -1, my - gx * uy, mx, my + LG, GRA, 1, "4 4")
        s.linje(mx - gy * nx, my - gy * ny, mx, my + LG, GRA, 1, "4 4")
        kraft(-gx * ux, -gx * uy, "G" + sub("x"), b=1.8)
        kraft(-gy * nx, -gy * ny, "G" + sub("y"), b=1.8)
        kraft(0, LG, "G")
        kraft(gy * nx, gy * ny, "N")
        kraft(gx * ux, gx * uy, "R" + sub("s"))
        s.sirkel(mx, my, 3, fyll=INK)
    return s.svg()


# ---------------------------------------------------------------- statikk
def bjelke(lengde_m, laster, lagre, tittel, egenvekt=None, maal=None, w=600, h=240, skala=None):
    """Horisontal bjelke. laster: [(x_m, tekst, vinkel_grader_fra_horisontal_eller_None)] (None = loddrett ned).
    lagre: [(x_m, 'fast'|'rull'|'kloss', navn)]. maal: liste av x-posisjoner for målelinjen."""
    s = Svg(w, h, tittel)
    k = skala or (w - 120) / lengde_m
    x0, yb = 60, 120
    X = lambda xm: x0 + xm * k
    s.rekt(x0, yb - 8, lengde_m * k, 16, fyll="#FFFFFF")
    for xm, typ, navn in lagre:
        if typ == "fast":
            s.fastlager(X(xm), yb + 8)
        elif typ == "rull":
            s.rullelager(X(xm), yb + 8)
        else:
            s.rekt(X(xm) - 14, yb + 8, 28, 26, fyll=FLATE)
            s.skravur(X(xm) - 24, yb + 34, X(xm) + 24)
        s.tekst(X(xm) - 20, yb + 30, navn, fet=True, anker="end")
    for xm, t, vinkel in laster:
        if vinkel is None:
            s.pil(X(xm), yb - 78, X(xm), yb - 9, LAST, tekst=t, tx=X(xm), ty=yb - 84)
        else:
            v = radians(vinkel)
            L = 74
            sx, sy = X(xm) - L * cos(v), yb - 9 - L * sin(v)
            s.pil(sx, sy, X(xm), yb - 9, LAST, tekst=t, tx=sx - 6, ty=sy - 6, anker="end")
            s.linje(X(xm), yb - 9, X(xm) - 60, yb - 9, GRA, 1.1, "4 4")
            s.bue(X(xm), yb - 9, 34, 180, 180 - vinkel, LAST)
            s.tekst(X(xm) - 40, yb - 18, f"{vinkel}°", farge=LAST, anker="end", stor=13)
    if egenvekt:
        xm, t = egenvekt
        s.pil(X(xm), yb + 8, X(xm), yb + 52, GRA, b=2, tekst=t, tx=X(xm) - 8, ty=yb + 50, anker="end", stor=13)
    if maal:
        pos = sorted(set(maal))
        for a, b in zip(pos, pos[1:]):
            s.maal(X(a), X(b), h - 22, f"{fmt_m(b - a)} m")
        for xm in pos:
            s.linje(X(xm), yb + 58, X(xm), h - 16, GRA, 0.8, "3 4")
    return s.svg()


def fmt_m(x):
    t = f"{x:.2f}"
    if t.endswith("0"):
        t = t[:-1]
    return t.replace(".", ",")


def lastebom(tittel):
    s = Svg(520, 380, tittel)
    xa, ya = 90, 270
    L = 320
    s.vegg(xa, 20, 320)
    s.rekt(xa, ya - 7, L, 14, fyll="#FFFFFF")
    s.sirkel(xa + 4, ya, 6, fyll="#FFFFFF")
    s.sirkel(xa + 4, ya, 2.5, fyll=INK)
    s.tekst(xa - 16, ya + 30, "A", fet=True, anker="end")
    yw = ya - L * 0.75
    s.sirkel(xa + 3, yw, 4, fyll=INK)
    s.linje(xa + 3, yw, xa + L - 4, ya - 7, INK, 1.8)
    s.tekst(xa + L * 0.55, (yw + ya) / 2 - 18, "wire", farge=INK, stor=14, kursiv=True)
    s.pil(xa + L / 2, ya + 7, xa + L / 2, ya + 50, GRA, b=2, tekst="500 N", tx=xa + L / 2 - 8, ty=ya + 48, anker="end", stor=13)
    s.linje(xa + L - 8, ya + 7, xa + L - 8, ya + 26, INK, 1.6)
    s.rekt(xa + L - 36, ya + 26, 56, 34, fyll=FLATE)
    s.tekst(xa + L - 8, ya + 48, "2,0 kN", stor=13, fet=True)
    s.maal(xa, xa + L, 358, "4,0 m")
    s.maal_v(xa + 26, yw, ya - 10, "3,0 m")
    return s.svg()


def stige(tittel):
    s = Svg(440, 330, tittel)
    xg, yg = 300, 290
    s.skravur(40, yg, 380)
    s.vegg(380, 20, yg)
    L = 290
    a = radians(65)
    xt = 380 - 4
    xb = xt - L * cos(a)
    yt = yg - L * sin(a)
    s.linje(xb, yg - 2, xt, yt, INK, 5)
    s.bue(xb, yg - 2, 46, 0, 65)
    s.tekst(xb + 52, yg - 22, "65°", anker="start")
    # person ved 3,0 m av 5,0 m
    f = 3.0 / 5.0
    px, py = xb + f * L * cos(a), yg - 2 - f * L * sin(a)
    s.sirkel(px, py, 6, fyll=LAST, farge=LAST)
    s.tekst(px - 12, py + 4, "person", farge=LAST, anker="end", stor=13, fet=True)
    s.tekst(xb - 8, yg + 24, "fot", farge=GRA, stor=13)
    s.tekst(xt - 10, yt - 6, "skott", farge=GRA, anker="end", stor=13)
    return s.svg()


def container_vind(tittel):
    s = Svg(440, 300, tittel)
    x0, y0 = 150, 250
    bw, bh = 150, 162
    s.skravur(40, y0, 400)
    s.rekt(x0, y0 - bh, bw, bh, fyll=FLATE)
    for i in range(1, 6):
        s.linje(x0 + i * bw / 6, y0 - bh + 6, x0 + i * bw / 6, y0 - 6, GRA, 1)
    s.pil(x0 - 100, y0 - bh / 2, x0 - 2, y0 - bh / 2, LAST, tekst="F (vind)", tx=x0 - 104, ty=y0 - bh / 2 - 10, anker="start")
    s.sirkel(x0 + bw / 2, y0 - bh / 2, 3, fyll=INK)
    s.maal(x0, x0 + bw, y0 + 32, "2,4 m")
    s.maal_v(x0 + bw + 24, y0 - bh, y0, "2,6 m")
    s.sirkel(x0 + bw, y0, 4, fyll=INK)
    s.tekst(x0 + bw + 10, y0 - 8, "K", fet=True, anker="start")
    return s.svg()


# ---------------------------------------------------------------- hydro
def venturi(tittel):
    s = Svg(560, 240, tittel)
    y = 120
    top = [(30, y - 50), (180, y - 50), (250, y - 25), (310, y - 25), (380, y - 50), (530, y - 50)]
    bunn = [(x, 2 * y - yy) for x, yy in top]
    s.add(f'<polygon points="{" ".join(f"{x},{yy}" for x, yy in top + bunn[::-1])}" fill="{VANN}" stroke="none"/>')
    for pts in (top, bunn):
        s.add(f'<polyline points="{" ".join(f"{x},{yy}" for x, yy in pts)}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    s.pil(50, y, 140, y, KRAFT, b=2, tekst="strøm", tx=95, ty=y - 10, stor=13)
    s.tekst(105, y + 36, "D₁ = 150 mm", stor=13)
    s.tekst(280, y + 52, "D₂ = 75 mm", stor=13)
    # trykkuttak
    s.linje(110, y - 50, 110, y - 92, INK, 1.6)
    s.linje(280, y - 25, 280, y - 92, INK, 1.6)
    s.tekst(110, y - 98, "p₁", stor=14, fet=True)
    s.tekst(280, y - 98, "p₂", stor=14, fet=True)
    s.tekst(430, y - 76, "Δp = p₁ − p₂", stor=14, anker="middle")
    return s.svg()


def lensepumpe(tittel):
    s = Svg(460, 300, tittel)
    s.rekt(40, 230, 180, 50, fyll=VANN, farge="none")
    s.linje(40, 230, 220, 230, KRAFT, 1.4)
    s.tekst(60, 270, "bilge", farge=INK, stor=13, anker="start")
    s.rekt(150, 210, 60, 40, fyll="#FFFFFF")
    s.tekst(180, 236, "pumpe", stor=12)
    s.linje(180, 250, 180, 268, INK, 2)
    s.linje(210, 222, 300, 222, INK, 2)
    s.linje(210, 238, 316, 238, INK, 2)
    s.linje(300, 222, 300, 70, INK, 2)
    s.linje(316, 238, 316, 86, INK, 2)
    s.linje(300, 70, 380, 70, INK, 2)
    s.linje(316, 86, 380, 86, INK, 2)
    s.vegg(380, 30, 290, venstre=False)
    s.pil(384, 78, 440, 78, KRAFT, b=2)
    s.tekst(246, 214, "1", fet=True)
    s.tekst(360, 62, "2", fet=True)
    s.maal_v(272, 78, 230, "4,0 m", side=-1)
    s.tekst(420, 60, "ut", farge=GRA, stor=13)
    return s.svg()


# ---------------------------------------------------------------- rotasjon
def trommel_lodd(tittel):
    s = Svg(380, 320, tittel)
    cx, cy, r = 170, 90, 54
    s.linje(60, 20, 300, 20, INK, 2.4)
    s.linje(cx, 20, cx, cy, INK, 3)
    s.sirkel(cx, cy, r, fyll=FLATE)
    s.sirkel(cx, cy, 4, fyll=INK)
    s.linje(cx, cy, cx - r * 0.7, cy - r * 0.7, GRA, 1.2)
    s.tekst(cx - 32, cy - 18, "r", farge=GRA, kursiv=True, stor=14)
    s.linje(cx + r, cy, cx + r, 238, INK, 2)
    s.rekt(cx + r - 28, 238, 56, 44, fyll="#FFFFFF")
    s.tekst(cx + r, 266, "60 kg", fet=True, stor=14)
    s.tekst(cx - 72, cy + 70, "trommel, I", stor=13, anker="middle")
    s.pil(cx + r + 30, 250, cx + r + 30, 300, KRAFT, b=2, tekst="a", tx=cx + r + 42, ty=292, anker="start")
    return s.svg()


def dor_ovenfra(tittel):
    s = Svg(520, 280, tittel)
    xh, yh = 70, 110
    L = 280
    s.vegg(xh - 6, 40, 200)
    s.rekt(xh, yh - 7, L, 14, fyll=FLATE)
    s.sirkel(xh, yh, 7, fyll="#FFFFFF")
    s.sirkel(xh, yh, 2.5, fyll=INK)
    s.tekst(xh + 8, yh - 18, "hengsel", farge=GRA, stor=13, anker="start")
    ex, ey = xh + L, yh
    v = radians(60)
    s.pil(ex, ey, ex + 100 * cos(v), ey + 100 * sin(v), LAST, tekst="F = 60 N",
          tx=ex + 100 * cos(v) + 8, ty=ey + 100 * sin(v) + 4, anker="start")
    s.linje(ex, ey, ex + 80, ey, GRA, 1.1, "4 4")
    s.bue(ex, ey, 40, -60, 0, LAST)
    s.tekst(ex + 46, ey + 30, "60°", farge=LAST, anker="start", stor=13)
    s.tekst(ex + 26, ey + 78, "tau", farge=GRA, stor=12, anker="end")
    s.maal(xh, xh + L, 240, "0,90 m")
    s.tekst(200, 26, "sett ovenfra", farge=GRA, stor=13)
    return s.svg()


def fat_rampe(tittel):
    s = Svg(500, 250, tittel)
    x0, y0 = 90, 210
    x1, y1 = 470, 210
    xt, yt = 90, 70
    s.poly([(x0, y0), (xt, yt), (x1, y1)], fyll=FLATE)
    r = 30
    a = atan2(y0 - yt, x1 - xt)
    t = 0.18
    px, py = xt + t * (x1 - xt), yt + t * (y1 - yt)
    nx, ny = -sin(a) * -1, -cos(a)
    cx, cy = px - r * sin(a), py - r * cos(a)
    s.sirkel(cx, cy, r, fyll="#FFFFFF")
    s.sirkel(cx, cy, 3, fyll=INK)
    s.tekst(cx, cy - 8, "fat", stor=12)
    s.bue(cx, cy, r + 10, 150, 40, KRAFT, 1.8)
    s.maal_v(70, yt, y0, "1,2 m", side=-1)
    s.tekst(330, 112, "ruller uten å gli", farge=GRA, stor=13)
    return s.svg()
