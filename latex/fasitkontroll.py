"""Fasitkontroll for de fem prøveeksamenene.

Regner ut alle tallsvarene på nytt, slik at løsningsforslagene kan sjekkes.
Bruk: python3 fasitkontroll.py
"""
from math import *

g = 9.81
KN = 1852 / 3600          # 1 knop i m/s
rho_s, rho_f, p0 = 1025.0, 1000.0, 101.3e3
rpm = lambda n: n * 2 * pi / 60


def p(label, val, unit=""):
    print(f"  {label:<40s} = {val:.6g} {unit}")


def head(t):
    print("\n" + "=" * 72 + "\n" + t + "\n" + "=" * 72)


def quad_small(a, b, c):
    """minste positive rot av a t^2 + b t + c = 0"""
    d = sqrt(b * b - 4 * a * c)
    r = sorted([(-b - d) / (2 * a), (-b + d) / (2 * a)])
    return [x for x in r if x > 0][0]


# =====================================================================
head("EKSAMEN 1")
print("1 RIB")
v1, v3 = 18 * KN, 6 * KN
p("18 kn", v1, "m/s"); p("6 kn", v3, "m/s")
a1 = v1 / 12; s1 = v1 / 2 * 12
p("a1", a1); p("s1", s1)
a3 = (v3**2 - v1**2) / (2 * 90); t3 = (v3 - v1) / a3
p("a3", a3); p("t3", t3)
s2 = v1 * 120; stot = s1 + s2 + 90; ttot = 12 + 120 + t3
p("s2", s2); p("s tot", stot); p("t tot", ttot); p("vbar", stot / ttot); p("vbar kn", stot / ttot / KN)

print("2 Slepebater")
FA, FB, ang, M = 450e3, 300e3, radians(50), 8.0e7
R = sqrt(FA**2 + FB**2 + 2 * FA * FB * cos(ang))
p("R", R); p("vinkel fra A", degrees(asin(FB * sin(ang) / R)))
p("Rx", FA + FB * cos(ang)); p("Ry", FB * sin(ang))
a = R / M; v = 2 * KN
p("a", a); p("v 2 kn", v); p("t", v / a)
p("P", R * v)
p("F hver (20 grader)", R / (2 * cos(radians(10))))

print("3 Proviantkasse")
m, F, th = 60.0, 180.0, radians(30)
Fx, Fy = F * cos(th), F * sin(th); N = m * g - Fy; mu = Fx / N
p("Fx", Fx); p("Fy", Fy); p("G", m * g); p("N", N); p("mu", mu)
F = 240.0; Fx, Fy = F * cos(th), F * sin(th); N2 = m * g - Fy; R2 = mu * N2
p("Fx2", Fx); p("Fy2", Fy); p("N2", N2); p("R2", R2); p("a", (Fx - R2) / m); p("a (mu=0.31)", (Fx - 0.31 * N2) / m)
p("krengevinkel", degrees(atan(0.45)))

print("4 Fritt-fall livbat")
m, L, th, mu, H, sb = 6500.0, 5.0, radians(35), 0.10, 18.0, 4.0
h1 = L * sin(th); Ep = m * g * h1; N = m * g * cos(th); Rf = mu * N; WR = Rf * L
Ek1 = Ep - WR; vs = sqrt(2 * Ek1 / m)
p("h1", h1); p("Ep", Ep); p("N", N); p("R", Rf); p("WR", WR); p("Ek1", Ek1); p("v skinne", vs)
p("a skinne", g * sin(th) - mu * g * cos(th)); p("v^2 via a", 2 * (g * sin(th) - mu * g * cos(th)) * L)
vw = sqrt(vs**2 + 2 * g * H)
p("v vann", vw); p("Ek vann", 0.5 * m * vw**2)
Fres = 0.5 * m * vw**2 / sb
p("F res", Fres); p("a", Fres / m); p("a/g", Fres / m / g)
vy0 = vs * sin(th)
p("vy0", vy0); p("t fall", quad_small(g / 2, vy0, -H)); p("tid pa skinne", vs / (g * sin(th) - mu * g * cos(th)))

print("5 Ubat")
d = 180.0
pd = p0 + rho_s * g * d
p("p", pd); p("p atm", pd / p0); p("dp", rho_s * g * d)
A = pi * 0.30**2
p("A luke", A); p("F luke", rho_s * g * d * A); p("dmax 800 kN", 800e3 / (A * rho_s * g))
V, m0 = 1800.0, 1.78e6
p("m noytral", rho_s * V); p("ballast", rho_s * V - m0); p("V ballast", (rho_s * V - m0) / rho_s)
p("F ekstra", 2000 * g); p("a", 2000 * g / (rho_s * V + 2000))

print("6 Brannslange")
q = 12e-3; A1 = pi * 0.0325**2; A2 = pi * 0.011**2
va, vb = q / A1, q / A2
p("A1", A1); p("A2", A2); p("v1", va); p("v2", vb)
p1 = p0 + 0.5 * rho_s * (vb**2 - va**2)
p("p1", p1); p("overtrykk", p1 - p0); p("h", vb**2 / (2 * g)); p("p pumpe", p1 + rho_s * g * 6.0)

print("7 Vanntett dor")
M, b = 160.0, 0.80
I = M * b**2 / 12 + M * (b / 2) ** 2
p("Icm", M * b**2 / 12); p("Steiner", M * (b / 2) ** 2); p("I", I)
w0 = 0.40 / b
p("w0", w0); p("t uten fr", (pi / 2) / w0)
E0 = 0.5 * I * w0**2; Wf = 1.5 * pi / 2
p("Erot", E0); p("W fr", Wf)
al = 1.5 / I
t = quad_small(al / 2, -w0, pi / 2)
p("alpha fr", al); p("t m/fr", t); p("w slutt", w0 - al * t); p("v kant slutt", (w0 - al * t) * b)
p("w slutt via energi", sqrt(2 * (E0 - Wf) / I))
alc = 2 * (pi / 2) / 2.5**2; tau = I * alc
p("alpha lukker", alc); p("tau", tau); p("F lukker", tau / (0.20 * sin(radians(60))))

print("8 Lastebom")
L, mb, ml = 6.0, 150.0, 800.0
sT, cT = 4.5 / 7.5, 6.0 / 7.5
taus = mb * g * L / 2 + ml * g * L; T = taus / (sT * L)
Ax, Ay = T * cT, (mb + ml) * g - T * sT
p("tau", taus); p("T", T); p("Ax", Ax); p("Ay", Ay); p("|A|", hypot(Ax, Ay)); p("vinkel", degrees(atan(Ay / Ax)))
p("mmax", (20e3 * sT * L - mb * g * L / 2) / (g * L))
IA = mb * L**2 / 3
p("IA", IA); p("alpha", mb * g * L / 2 / IA); p("a tupp", mb * g * L / 2 / IA * L)

# =====================================================================
head("EKSAMEN 2")
print("1 Torpedo")
s = lambda t: 1.8 * t**2 - 0.060 * t**3
v = lambda t: 3.6 * t - 0.18 * t**2
a = lambda t: 3.6 - 0.36 * t
p("s5", s(5)); p("v5", v(5)); p("a5", a(5)); p("t a=0", 10); p("vmax", v(10)); p("s10", s(10))
p("t rest", (1500 - s(10)) / v(10)); p("t tot", 10 + (1500 - s(10)) / v(10))

print("2 Containerloft")
m = 12000.0
p("S1", m * (g + 0.40)); p("S2", m * g); p("S3", m * (g - 0.60))
vmax = 0.40 * 3.0; s1 = 0.5 * 0.40 * 9; t3 = vmax / 0.60; s3 = vmax**2 / (2 * 0.60)
s2 = 15.0 - s1 - s3; t2 = s2 / vmax
p("vmax", vmax); p("s1", s1); p("s3", s3); p("t3", t3); p("s2", s2); p("t2", t2); p("t tot", 3 + t2 + t3)
Smax = 150e3 / 1.2
p("Smax", Smax); p("amax", Smax / m - g)
p("stropp", m * g / (2 * sin(radians(60))))

print("3 Kasse pa rampe")
m, th, ms, mk = 50.0, radians(15), 0.40, 0.30
Gp, Gn = m * g * sin(th), m * g * cos(th)
p("G", m * g); p("Gpar", Gp); p("Gnorm", Gn); p("Rsmax", ms * Gn); p("Fmin", Gp + ms * Gn); p("Rk", mk * Gn)
acc = (300 - Gp - mk * Gn) / m
p("a", acc)
W, dEp, WR = 300 * 8, m * g * 8 * sin(th), mk * Gn * 8
p("W", W); p("dEp", dEp); p("WR", WR); p("Ek", W - dEp - WR); p("v", sqrt(2 * (W - dEp - WR) / m)); p("v kontroll", sqrt(2 * acc * 8))

print("4 Linekaster")
k, x, m = 2400.0, 0.25, 0.50
E = 0.5 * k * x**2
p("E", E); p("v", sqrt(2 * E / m)); p("h", E / (m * g)); p("tap", E - m * g * 12); p("Fluft", (E - m * g * 12) / 12)
p("x 20 m", sqrt(2 * m * g * 20 / k))

print("5 Hydrofon")
m, r, rl = 60.0, 0.20, 1.24
V = 4 / 3 * pi * r**3; B = rho_s * g * V; S = m * g - B
p("V", V); p("B", B); p("G", m * g); p("S", S)
Vb = S / ((rho_s - rl) * g)
p("Vb", Vb); p("rb", (3 * Vb / (4 * pi)) ** (1 / 3))
Vb2 = 4 / 3 * pi * 0.30**3; TA = (rho_s - rl) * g * Vb2
p("Vb2", Vb2); p("B ballong", rho_s * g * Vb2); p("G luft", rl * g * Vb2); p("TA", TA); p("TB", TA - S)
p("p 75 m", p0 + rho_s * g * 75)

print("6 Hull i skrog")
d, h = 0.050, 3.0
vv = sqrt(2 * g * h); A = pi * (d / 2) ** 2; q = A * vv
p("v", vv); p("A", A); p("q L/s", q * 1e3); p("q m3/h", q * 3600)
p("netto", q * 3600 - 40); p("tid 25 m3 h", 25 / (q * 3600 - 40)); p("tid min", 25 / (q * 3600 - 40) * 60)
p("dp", rho_s * g * h); p("F plate", rho_s * g * h * A)
p("q 6 m L/s", A * sqrt(2 * g * 6) * 1e3)

print("7 Propell")
Ih = 0.5 * 4.0 * 0.080**2; Ibcm = 1.5 * 0.50**2 / 12; St = 1.5 * 0.33**2
I = Ih + 3 * (Ibcm + St)
p("Inav", Ih); p("Iblad cm", Ibcm); p("Steiner", St); p("I", I)
al = 12 / I; w = rpm(180)
p("alpha", al); p("w", w); p("t", w / al)
p("E", 0.5 * I * w**2); p("omdr", w**2 / (2 * al) / (2 * pi)); p("v tupp", w * 0.58)
al2 = 1.5 / I
p("alpha brems", al2); p("t stopp", w / al2); p("omdr stopp", w**2 / (2 * al2) / (2 * pi))

print("8 Landgang")
FB = (80 * g * 3 + 100 * g * 5) / 4.5; FA = 180 * g - FB
p("FB", FB); p("FA", FA); p("x forbi B", 80 * 1.5 / 100)
Fbak = 90 * g * 0.9 / 2.4
p("F bak", Fbak); p("F fram", 90 * g - Fbak)
FB2 = (80 * g * 3 + 100 * g * 6) / 4.5
p("FB bolt", FB2); p("FA bolt", 180 * g - FB2)

# =====================================================================
head("EKSAMEN 3")
print("1 Signalrakett")
vb, hb = 75.0, 112.5
p("hmax", hb + vb**2 / (2 * g)); p("t topp", 3 + vb / g)
vned = sqrt(vb**2 + 2 * g * hb)
p("v ned", vned); p("t tot", 3 + (vb + vned) / g)

print("2 Kurs og strom")
vn, ve = 12.0, 3.0
vg = hypot(vn, ve)
p("v over grunn kn", vg); p("m/s", vg * KN); p("kurs", degrees(atan2(ve, vn)))
p("N 2.5h", vn * 2.5); p("E", ve * 2.5); p("avstand", vg * 2.5)
th = degrees(asin(3 / 12))
p("styr vinkel", th); p("kurs", 360 - th); p("v grunn", sqrt(144 - 9))
AB, BC = (18, 24), (12, -16)
nAB, nBC = hypot(*AB), hypot(*BC)
p("|AB|", nAB); p("|BC|", nBC); p("sum", nAB + nBC)
p("kurs AB", degrees(atan2(AB[0], AB[1]))); p("kurs BC", degrees(atan2(BC[0], BC[1])) % 360)
dot = AB[0] * BC[0] + AB[1] * BC[1]
p("kursendring", degrees(acos(dot / (nAB * nBC))))
dotB = (-AB[0]) * BC[0] + (-AB[1]) * BC[1]
p("vinkel ABC", degrees(acos(dotB / (nAB * nBC))))

print("3 Helikopter")
m = 160.0
p("T konst", m * g); p("T aks", m * (g + 0.80))
T = m * g / cos(radians(15))
p("T 15", T); p("Tx", T * sin(radians(15))); p("L", T * sin(radians(15)) - m * 1.5); p("vinkel", degrees(atan(1.5 / g)))

print("4 Skip med motstand")
M, v = 4.5e6, 14 * KN
F = 3.2e6 / v; Ek = 0.5 * M * v**2
p("v", v); p("F", F); p("Ek", Ek); p("s", Ek / F); p("t", M * v / F)
p("P slep", (230e3 + 120e3) * 10 * KN)

print("5 Lekter")
m = rho_s * 10 * 4 * 0.40
p("m", m); p("rho", m / (10 * 4 * 1.5))
mt = rho_s * 40 * 1.2
p("m tot", mt); p("last", mt - m)
p("dp", rho_s * g * 1.2); p("F", rho_s * g * 1.2 * 40); p("G", mt * g)
p("d ferskvann", m / (rho_f * 40))

print("6 Venturi")
dp = 12e3; ratio = 4
v1 = sqrt(2 * dp / (rho_s * (ratio**2 - 1))); v2 = ratio * v1
A1 = pi * 0.05**2; A2 = pi * 0.025**2
p("v1", v1); p("v2", v2); p("q L/s", A1 * v1 * 1e3); p("q m3/h", A1 * v1 * 3600)
rA = A2 / A1
p("q formel L/s", A2 * sqrt(2 * dp / ((1 - rA**2) * rho_s)) * 1e3); p("dh", dp / (rho_s * g))

print("7 Radarantenne")
I = 18 * 2.4**2 / 12 + 2 * 1.5 * 1.2**2
w = rpm(24)
p("I", I); p("w", w); p("v", w * 1.2); p("E", 0.5 * I * w**2)
al = w**2 / (2 * 3 * pi)
p("alpha", al); p("t", w / al); p("tau", I * al); p("tau m/fr", I * al + 0.8)
al2 = 0.8 / I
p("t stopp", w / al2); p("omdr", 0.5 * I * w**2 / 0.8 / (2 * pi))

print("8 Utliggerbjelke")
L, mb, ml = 4.0, 12.0, 8.0
sT, cT = 0.6, 0.8
T = (mb * g * 2 + ml * g * 4) / (sT * L)
H, Vv = T * cT, (mb + ml) * g - T * sT
p("T", T); p("H", H); p("V", Vv); p("|F|", hypot(H, Vv)); p("vinkel", degrees(atan(Vv / H)))
p("mmax 600 N", (600 * sT * L - mb * g * 2) / (g * 4))
s2 = 3 / sqrt(13)
p("sin midt", s2); p("arm", 2 * s2); p("T midt", (mb * g * 2 + ml * g * 4) / (2 * s2))

# =====================================================================
head("EKSAMEN 4")
print("1 Ubat i 3D")
A, B, C = (2.0, 6.0, -0.050), (14.0, 1.0, -0.35), (8.0, -7.0, -0.15)
AB = [B[i] - A[i] for i in range(3)]; BC = [C[i] - B[i] for i in range(3)]
n = lambda u: sqrt(sum(x * x for x in u))
p("AB", 0); print("   ", AB, BC)
p("|AB|", n(AB)); p("|BC|", n(BC)); p("sum", n(AB) + n(BC))
tAB = n(AB) / 5.0
p("tAB", tAB); p("rest", 6 - 1 - tAB); p("v BC", n(BC) / (6 - 1 - tAB))
print("   midtpunkt", [(B[i] + C[i]) / 2 for i in range(3)])
BA = [-x for x in AB]
dot = sum(BA[i] * BC[i] for i in range(3))
p("BA.BC", dot); p("cos", dot / (n(AB) * n(BC))); p("vinkel", degrees(acos(dot / (n(AB) * n(BC)))))

print("2 Ovingsmine")
m, r = 300.0, 0.40
v = sqrt(2 * g * 3.5)
p("v", v); p("t", v / g)
V = 4 / 3 * pi * r**3; B = rho_s * g * V
p("V", V); p("rho", m / V); p("G", m * g); p("B", B); p("Fres", m * g - B); p("a", (m * g - B) / m)
p("p 40", p0 + rho_s * g * 40)

print("3 Bil pa ferjerampe")
m, th = 1100.0, radians(10)
h = 6.0**2 / (2 * g)
p("h", h); p("s", h / sin(th))
Gp, N = m * g * sin(th), m * g * cos(th)
p("Gpar", Gp); p("N", N); p("Rsmax", 0.60 * N)
a = g * sin(th) - 0.20 * g * cos(th)
p("g sin", g * sin(th)); p("mu g cos", 0.20 * g * cos(th)); p("a", a)
p("s stopp", 1.5**2 / (2 * -a)); p("t stopp", 1.5 / -a); p("tan10", tan(th))

print("4 Fender")
m, v, k = 2500.0, 0.60, 90e3
E = 0.5 * m * v**2; x = sqrt(2 * E / k)
p("E", E); p("x", x); p("F", k * x); p("a", k * x / m); p("k test", 50 * g / 5.45e-3)

print("5 Diesel")
q = 0.650 / 3600; A = pi * 0.0125**2
p("v cm/s", q / A * 100)
V = 0.650 * 36; h = V / 6.0
p("V", V); p("h", h); p("p", p0 + 850 * g * h); p("rho flottor", 0.70 * 850); p("v Torricelli", sqrt(2 * g * h))

print("6 Kran")
xD, hC, L, mb, Tm = 2.5, 2.0, 4.0, 30.0, 2500.0
lr = hypot(xD, hC); sT, cT = hC / lr, xD / lr
p("taulengde", lr); p("vinkel", degrees(atan(hC / xD))); p("arm", xD * sT)
mmax = (Tm * xD * sT - mb * g * L / 2) / (g * L)
p("mmax", mmax)
Ax, Ay = Tm * cT, (mb + mmax) * g - Tm * sT
p("Ax", Ax); p("Ay", Ay); p("|A|", hypot(Ax, Ay)); p("vinkel", degrees(atan(Ay / Ax)))
armB = L * hC / hypot(L, hC)
p("arm B", armB); p("vinkel B", degrees(atan(hC / L))); p("mmax B", (Tm * armB - mb * g * L / 2) / (g * L))

print("7 Vinsj og container")
m, th, ms, mk = 500.0, radians(20), 0.50, 0.35
Gp, Gn = m * g * sin(th), m * g * cos(th)
p("G", m * g); p("Gpar", Gp); p("Gnorm", Gn); p("F start", Gp + ms * Gn)
T = Gp + mk * Gn
p("Rk", mk * Gn); p("T", T); p("P", T * 0.50)
r = 0.15; w = 0.50 / r
p("w", w); p("rpm", w * 60 / (2 * pi)); p("tau tau", T * r)
I = 0.5 * 40 * r**2; al = w / 0.25; acc = 0.50 / 0.25
T2 = T + m * acc
p("I", I); p("alpha", al); p("a", acc); p("T2", T2); p("T2 r", T2 * r); p("I alpha", I * al); p("tau motor", T2 * r + I * al)

print("8 Fartoy snur")
I, t, r = 2.4e8, 15.0, 55.0
al = 2 * (pi / 2) / t**2; tau = I * al; F = tau / r
p("alpha", al); p("tau", tau); p("F", F); p("dp", F / 6.0)
vlow = sqrt(9.0**2 - 2 * (F / 6.0) / rho_s)
p("v andre side", vlow)
w = al * t
p("w", w); p("E", 0.5 * I * w**2); p("tau*phi", tau * pi / 2)

# =====================================================================
head("EKSAMEN 5")
print("1 Fartsgraf")
pts = [(0, 0), (8, 12), (20, 12), (26, 3), (30, 3), (34, -3), (40, -3)]
x = 0
for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
    ar = (v0 + v1) / 2 * (t1 - t0); x += ar
    print(f"    {t0:>2}-{t1:<2}: a = {(v1 - v0) / (t1 - t0):6.3f}, areal = {ar:7.2f}, x = {x:7.2f}")

print("2 Helikopter og forsyningsslipp")
p("vx", 45 * cos(radians(8))); p("vy", 45 * sin(radians(8))); p("t 100 m", 100 / (45 * sin(radians(8))))
t = sqrt(2 * 125 / g); vy = g * t
p("t fall", t); p("x", 40 * t); p("vy", vy); p("|v|", hypot(40, vy)); p("vinkel", degrees(atan(vy / 40)))
p("v energi", sqrt(40**2 + 2 * g * 125)); p("Ek", 0.5 * 20 * (40**2 + 2 * g * 125))

print("3 Hurtigbat i sving")
v = 30 * KN; ac = v**2 / 180
p("v", v); p("a", ac); p("F 80 kg", 80 * ac); p("mu min", ac / g)
vm = sqrt(0.10 * g * 180)
p("v maks", vm); p("kn", vm / KN); p("lampe", degrees(atan(ac / g)))

print("4 Slepebat og lekter")
v = 6 * KN
p("v", v); p("P", 85e3 * v); p("W 1 nm", 85e3 * 1852)
Ek = 0.5 * 1.2e6 * v**2
p("Ek", Ek); p("s", Ek / 85e3); p("t", 1.2e6 * v / 85e3)

print("5 Roret")
vb = 8 * KN; vs = 1.4 * vb
dp = 0.5 * rho_s * (vs**2 - vb**2); F = dp * 2.0
p("vb", vb); p("vs", vs); p("dp", dp); p("F", F)
p("F brems", F * sin(radians(15))); p("F styr", F * cos(radians(15)))
tau = F * 0.30; I = 120 * 1.2**2 / 12 + 120 * 0.30**2
p("tau ror", tau); p("I ror", I); p("alpha ror", tau / I)
Is = 2.0e6 * (80**2 + 12**2) / 12; ts = F * cos(radians(15)) * 38
p("I skip", Is); p("tau skip", ts); p("alpha", ts / Is); p("t 90", sqrt(2 * (pi / 2) / (ts / Is)))

print("6 Belastet tau")
C, D = (2.4, 1.8), (0.0, 4.2)
u = (D[0] - C[0], D[1] - C[1]); lu = hypot(*u); u = (u[0] / lu, u[1] / lu)
arm = C[0] * u[1] - C[1] * u[0]
tl, tb = 8000 * 4.0, 200 * g * 2.0
T = (tl + tb) / arm
p("CD", lu); p("arm", arm); p("tau last", tl); p("tau bom", tb); p("T", T)
Ax, Ay = -T * u[0], 8000 + 200 * g - T * u[1]
p("Tx", T * u[0]); p("Ty", T * u[1]); p("Ax", Ax); p("Ay", Ay); p("|A|", hypot(Ax, Ay)); p("vinkel", degrees(atan2(Ay, Ax)))
ml = 8000 / g; IA = 200 * 25 / 3 + ml * 25
p("m last", ml); p("IA", IA); p("alpha", (tl + tb) / IA)

print("7 Oppdrift og mer")
Vb = 4 / 3 * pi * 0.40**3; Bb = rho_f * g * Vb / 2; Gb = 15 * g; T = Bb - Gb
p("Vb", Vb); p("Bb", Bb); p("Gb", Gb); p("T", T)
Vs = 4 / 3 * pi * 0.20**3; Bs = rho_f * g * Vs; ms_ = (T + Bs) / g
p("Vs", Vs); p("Bs", Bs); p("Gs", ms_ * g); p("ms", ms_); p("rho", ms_ / Vs); p("F opp", Gb + ms_ * g - Bs)
A_ = 9 - 27 / 6; My = 2 * 27 / 3 - 81 / 8; Mx = 0.5 * (4 * 27 / 3 - 2 * 81 / 4 + 243 / 20)
p("A", A_); p("My", My); p("Mx", Mx); p("xbar", My / A_); p("ybar", Mx / A_)
import numpy as np
xs = np.linspace(0, 3, 300001); f = 2 * xs - xs**2 / 2
An = np.trapezoid(f, xs)
p("A num", An); p("xbar num", np.trapezoid(xs * f, xs) / An); p("ybar num", 0.5 * np.trapezoid(f**2, xs) / An)

print("8 Spjeld")
I = 1.2 * 0.15**2 / 4
al = 2 * (pi / 2) / 0.50**2
p("I", I); p("alpha", al); p("tau", I * al)
for deg in (30, 60):
    fr = 1 - sin(radians(deg))
    p(f"apen andel {deg}", fr); p(f"v {deg}", 3.0 / fr)
p("dp 30", 0.5 * rho_f * (6.0**2 - 3.0**2))
