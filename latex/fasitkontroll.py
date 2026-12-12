"""Fasitkontroll for de fem prøveeksamenene (varianter av eksamen 2024, eksamen 2025 og ukeoppgavene).

Regner ut alle tallsvarene på nytt, slik at løsningsforslagene kan sjekkes.
Bruk: python3 fasitkontroll.py
"""
from math import *

g = 9.81
KN = 0.514                 # 1 knop i m/s, slik eksamen 2025 oppgir det
rho_s, rho_f, rho_l, p0 = 1030.0, 1000.0, 1.24, 101.3e3
rho_st, rho_d = 7800.0, 850.0
rpm = lambda n: n * 2 * pi / 60


def p(label, val, unit=""):
    print(f"  {label:<44s} = {val:.6g} {unit}")


def head(t):
    print("\n" + "=" * 72 + "\n" + t + "\n" + "=" * 72)


def rot_pos(a, b, c):
    """positiv rot av a t^2 + b t + c = 0"""
    d = sqrt(b * b - 4 * a * c)
    return max((-b - d) / (2 * a), (-b + d) / (2 * a))


# =====================================================================
head("EKSAMEN 1")
print("1 Ovingstorpedo")
m, H, L, D = 320.0, 6.0, 2.6, 0.38
v = sqrt(2*g*H); p("v", v); p("t", sqrt(2*H/g)); p("Ek", 0.5*m*v**2); p("mgH", m*g*H)
V = pi*(D/2)**2*L; p("V", V); p("rho", m/V)
G = m*g; B = rho_s*V*g; p("G", G); p("B", B); p("Fres", G-B); p("a", (G-B)/m)

print("2 Flytebrygga")
L, Bb, Hh, d0 = 6.0, 2.5, 0.50, 0.20
A = L*Bb; m = rho_s*A*d0; V = A*Hh
p("m", m); p("rho", m/V); ek = rho_s*A*(0.40-d0); p("ekstra 0.40", ek); p("pers", ek/80)
B = rho_s*V*g; p("B helt under", B); p("G", m*g); p("S per tau", (B-m*g)/4)

print("3 Kabeltrommel pa arm")
m, R, d, r = 120.0, 0.20, 1.2, 0.10
tau = d*m*g; F = tau/r; p("tau", tau); p("F syl", F); p("G", m*g); p("FA", F-m*g)
I0 = 0.5*m*R**2; I = I0 + m*d**2; p("I0", I0); p("md2", m*d**2); p("I", I)
al = tau/I; t = sqrt(2*(pi/2)/al); w = al*t; p("alpha", al); p("t", t); p("omega", w); p("v sentrum", w*d)

print("4 Livbat opp slippen")
m, th, ms, mk, h, t = 2800.0, radians(25), 0.45, 0.30, 6.0, 30.0
G = m * g; Gx = G * sin(th); Gy = G * cos(th)
p("G", G); p("Gx", Gx); p("Gy", Gy); p("F start", Gx + ms * Gy)
s = h / sin(th); a = 2 * s / t**2
p("s", s); p("a", a); p("Rk", mk * Gy); p("Rk+Gx", mk * Gy + Gx); p("ma", m * a); p("F", Gx + mk * Gy + m * a)
p("dEp", G * h); p("W friksjon", mk * Gy * s)
p("tan25", tan(th)); p("a ned", g * (sin(th) - mk * cos(th)))

print("5 Kraft pa roret")
v = 12 * KN; Ar = 2.5
dp = 0.5 * rho_s * ((1.4 * v)**2 - v**2)
p("v", v); p("1.4 v", 1.4 * v); p("dp", dp); p("F", dp * Ar)
p("v for 2F", v * sqrt(2)); p("knop", 12 * sqrt(2))

print("6 Bjelke i lasterommet")
B = (12 * 2 + (8 + 3) * 4 + 5 * 8) / 6; A = 12 + 8 + 3 + 5 - B
p("B", B, "kN"); p("A", A, "kN")
F = (12 * 4 + 11 * 2) / 2; p("F maks ytterst", F, "kN")
Fl = 3000 * g / 1000; B = (24 + 44 + Fl * 8) / 6; A = 23 + Fl - B
p("3.0 t", Fl, "kN"); p("B", B); p("A", A)

print("7 Dieseltanken")
q = 60e-3 / 3600; A = pi * 0.006**2
p("q", q); p("A", A); p("v cm/s", q / A * 100)
V = 0.060 * 72; h = V / 2.0
p("V", V); p("h", h); p("p bunn", p0 + rho_d * g * h); p("overtrykk", rho_d * g * h)
p("F luke 30x30", rho_d * g * h * 0.09); p("dp 4 m", rho_d * g * 4.0)
p("rho flottor", 0.75*rho_d)

print("8 Ankerspillet")
M, r, ma = 250.0, 0.40, 400.0
I = 0.5 * M * r**2; Va = ma / rho_st; B = rho_s * Va * g; Ga = ma * g; S0 = Ga - B
p("I", I); p("V anker", Va); p("B", B); p("G", Ga); p("S i ro", S0)
a = S0 / (ma + I / r**2); S = I / r**2 * a
p("I/r^2", I / r**2); p("a", a); p("S", S); p("sjekk (G-B)-S", S0 - S, f"= m a = {ma * a:.6g}")
w = a * 2.0 / r; p("v etter 2 s", a * 2.0); p("omega 2 s", w); p("E rot", 0.5 * I * w**2)
p("E k anker", 0.5 * ma * (a * 2)**2); p("s 2 s", 0.5 * a * 4); p("(G-B) s", S0 * 0.5 * a * 4)

# =====================================================================
head("EKSAMEN 2")
print("1 Redningsboye over bord")
v0, H, m, V = 5.0, 12.0, 2.5, 0.018
t1 = v0 / g; h1 = v0**2 / (2 * g)
p("t topp", t1, "s"); p("h over brovinge", h1, "m"); p("h over vann", H + h1, "m")
t = rot_pos(g / 2, -v0, -H); v = v0 - g * t
p("t til vann", t, "s"); p("v vann", v, "m/s"); p("v fra toppen sqrt(2g(H+h1))", sqrt(2 * g * (H + h1)))
Ek = 0.5 * m * v**2
p("Ek treff", Ek, "J"); p("Ek0 + mgH", 0.5 * m * v0**2 + m * g * H, "J")
p("andel under vann", m / (rho_s * V)); p("maks ekstra last", rho_s * V - m, "kg")
v0, H = 5.0, 12.0
p("t topp", v0/g); p("h", v0**2/(2*g)); p("t tilbake", 2*v0/g)
t = rot_pos(g/2, -v0, -H); p("t vann", t); p("v", v0-g*t)
t8 = rot_pos(g/2, -v0, -(H-4.0)); p("t til 4 m over vann", t8); p("siste 4 m", t-t8)
p("disk", 25+4*4.905*12); p("sqrt", sqrt(25+4*4.905*12)); p("disk8", 25+4*4.905*8); p("sqrt8", sqrt(25+4*4.905*8))

print("2 Ballastvann")
A1 = 0.12**2; v1 = 1.8; q = A1 * v1; A2 = pi * 0.05**2
p("A1", A1); p("q", q); p("L/s", q * 1000); p("m3/h", q * 3600); p("A2", A2); v2 = q / A2; p("v2", v2)
p("t 45 m3", 45 / q); p("min", 45 / q / 60); p("dp", 0.5 * rho_s * (v2**2 - v1**2))

print("3 Hydrofon")
r, L, m, dyp = 0.15, 0.80, 90.0, 40.0
V = pi * r**2 * L
p("p 40 m", p0 + rho_s * g * dyp); p("atm", (p0 + rho_s * g * dyp) / p0)
p("V", V); p("B", rho_s * V * g); p("G", m * g); S = m * g - rho_s * V * g; p("S", S)
Vb = S/((rho_s-rho_l)*g); p("V ballong", Vb); p("R", (3*Vb/(4*pi))**(1/3))
Rb = 0.25; Vb2 = 4/3*pi*Rb**3; FA = (rho_s-rho_l)*Vb2*g; p("V R25", Vb2); p("Bb", rho_s*Vb2*g); p("Gb", rho_l*Vb2*g); p("tau A", FA); p("tau B", FA-S)

print("4 Bil pa ferjerampa")
m, th, v0, ms, mk = 1400.0, radians(8), 6.0, 0.7, 0.10
h = v0**2 / (2 * g); s = h / sin(th)
p("h", h); p("s langs rampa", s)
G = m * g; Gx = G * sin(th); Gy = G * cos(th)
p("G", G); p("Gx", Gx); p("Gy=N", Gy); p("Rs max", ms * Gy); p("tan 8", tan(th))
a = g * (sin(th) - mk * cos(th)); p("a glir", a)
v = sqrt(2 * a * 5.0); p("v etter 5 m", v); p("W friksjon", mk * Gy * 5.0); p("Ep tap", G * 5.0 * sin(th)); p("Ek", 0.5 * m * v**2)

print("5 Lekkasje og luke")
h, dh = 2.5, 0.05
v = sqrt(2*g*h); A = pi*(dh/2)**2; q = A*v; p("v", v); p("A", A); p("q", q); p("L/s", q*1000); p("m3/h", q*3600)
Dl, tl = 0.80, 0.025; Rl = Dl/2
M = rho_st*pi*Rl**2*tl; I0 = 0.25*M*Rl**2; I = I0 + M*Rl**2
p("Vlokk", pi*Rl**2*tl); p("M", M); p("I0", I0); p("MR2", M*Rl**2); p("I", I)
al = 2*(pi/2)/2.0**2; p("alpha", al); tau = I*al; p("tau", tau); p("omega slutt", al*2.0); p("F kant", tau/Dl)

print("6 Bare (akselerasjon)")
m = 80.0; G = m*g; L = 2.4; dA = 1.0; h = 0.90; mu = 0.50; a = 0.60/1.5
sb = h/L; cb = sqrt(1-sb**2); Lh = L*cb; xG = dA*cb
p("beta", degrees(asin(sb))); p("Lh", Lh); p("xG", xG); p("kort", dA*cb); p("lang", (L-dA)*cb)
N = G*xG/(Lh+mu*h); R = mu*N; p("a", a); p("ma", m*a); p("N", N); p("R", R); p("Fy", G-N); p("Fx", m*a+R)
p("Lh+mu h", Lh+mu*h); p("G xG", G*xG)
Nex = (G*xG - dA*sb*m*a)/(Lh+mu*h); p("N eksakt (moment om TP)", Nex); p("rel", (N-Nex)/N)
p("F hender", sqrt((m*a+R)**2+(G-N)**2))

print("7 Brannovelse")
q = 600e-3 / 60; D1, D2 = 0.05, 0.02
A1 = pi * D1**2 / 4; A2 = pi * D2**2 / 4; v1 = q / A1; v2 = q / A2
p("q", q); p("A1", A1); p("A2", A2); p("v1", v1); p("v2", v2)
dp = 0.5 * rho_s * (v2**2 - v1**2); p("dp", dp)
p("h", v2**2 / (2 * g)); p("t", v2 / g)
p("p pumpe", dp + rho_s * g * 8.0)

print("8 Gangvei over lasteluka")
B = (400 * 2.5 + 750 * 1.5) / 4; A = 1150 - B
p("B", B); p("A", A)
B = (400 * 2.5 + 750 * 5) / 4; A = 1150 - B
p("B ytterst", B); p("A ytterst", A)
p("x grense", 4 + 400 * 1.5 / 750)

# =====================================================================
head("EKSAMEN 3")
print("1 Verktoy fra masta")
H, m = 18.0, 0.80
t = sqrt(2 * H / g); v = g * t
p("t", t); p("v", v); p("Ek", m * g * H); p("Ek fra v", 0.5 * m * v**2)
p("hmax kast 15 m/s fra 1.5", 1.5 + 15**2 / (2 * g)); p("v0 nodvendig", sqrt(2 * g * 16.5))
tm = H / 12; p("t mote", tm); p("hoyde", 12 * tm - 0.5 * g * tm**2); p("v ball", 12 - g * tm)
p("nokkel hoyde", H - 0.5 * g * tm**2)
H = 18.0; t = sqrt(2*H/g); p("t", t); p("fall forste t-1", 0.5*g*(t-1)**2); p("siste sekund", H-0.5*g*(t-1)**2)

print("2 Boye med instrument")
Rb, ri = 0.25, 0.12
Vb = 4/3*pi*Rb**3; mb = rho_l*Vb; mv = rho_s*Vb/2
p("Vb", Vb); p("m luft", mb); p("m fortrengt", mv)
Bb = mv*g; Gb = mb*g; S = Bb - Gb; p("Bb", Bb); p("Gb", Gb); p("S", S)
Vi = 4/3*pi*ri**3; Bi = rho_s*Vi*g; Gi = S + Bi; mi = Gi/g
p("Vi", Vi); p("Bi", Bi); p("Gi", Gi); p("mi", mi); p("rho i", mi/Vi)
p("F ballong ute, instr under", Gi - Bi + Gb); p("F alt ute", Gi + Gb)

print("3 Ballasttanken")
V = 4 * 3 * 2.5; m = rho_s * V
p("V", V); p("m", m); p("p bunn", p0 + rho_s * g * 2.5); p("overtrykk", rho_s * g * 2.5)
p("F bunn", rho_s * g * 2.5 * 12); Ak = pi * 0.25**2; p("A kum", Ak); p("F kum", rho_s * g * 2.5 * Ak)
v = sqrt(2 * g * 2.5); Av = pi * 0.04**2; q = Av * v
p("v", v); p("A ventil", Av); p("q", q); p("t", V / q); p("min", V / q / 60)

print("4 Kasse pa krengende dekk")
m, ms, mk = 250.0, 0.35, 0.25
p("theta max", degrees(atan(ms)))
th = radians(25); G = m * g
p("G", G); p("Gx", G * sin(th)); p("Gy", G * cos(th)); p("Rs max", ms * G * cos(th))
F = G * (sin(th) - ms * cos(th)); p("F surring", F)
a = g * (sin(th) - mk * cos(th)); v = sqrt(2 * a * 3.5)
p("a", a); p("v 3.5 m", v); p("Ep tap", G * 3.5 * sin(th)); p("W f", mk * G * cos(th) * 3.5); p("Ek", 0.5 * m * v**2)

print("5 Propell")
In = 0.5 * 60 * 0.25**2; Ib = 20 * 0.70**2 / 12 + 20 * 0.60**2
I = In + 4 * Ib
p("I nav", In); p("I blad cm", 20 * 0.7**2 / 12); p("I blad", Ib); p("I", I)
w = rpm(300); al = w / 20
p("omega", w); p("alpha", al); p("tau", I * al); p("E", 0.5 * I * w**2)
alf = w / 150; p("alpha f", alf); p("tau f", I * alf); phi = 0.5 * w * 150; p("phi", phi); p("omdr", phi / (2 * pi))
p("phi omdr oppspinn", 0.5 * w * 20 / (2 * pi))

print("6 Lastebommen")
Lb, mb, ml, vv = 4.0, 150.0, 500.0, radians(30)
tq = mb * g * Lb / 2 + ml * g * Lb
S = tq / (Lb * sin(vv)); p("moment", tq); p("S", S)
Ax = S * cos(vv); Ay = (mb + ml) * g - S * sin(vv)
p("Ax", Ax); p("Ay", Ay); p("|A|", sqrt(Ax**2 + Ay**2))
mmax = (15000 * Lb * sin(vv) - mb * g * Lb / 2) / (g * Lb); p("m maks 15 kN", mmax)

print("7 Venturi")
D1, D2, q = 0.10, 0.05, 0.018
A1 = pi * D1**2 / 4; A2 = pi * D2**2 / 4
v1 = q / A1; v2 = q / A2
p("A1", A1); p("A2", A2); p("v1", v1); p("v2", v2)
dp = 0.5 * rho_s * (v2**2 - v1**2); p("dp", dp)
rA = A2 / A1; dp2 = 25e3
q2 = A2 * sqrt(2 * dp2 / ((1 - rA**2) * rho_s))
p("rA", rA); p("rot", sqrt(2 * dp2 / ((1 - rA**2) * rho_s))); p("q 25 kPa", q2); p("L/s", q2 * 1000)

print("8 Helikopter")
mk, mp = 60.0, 80.0; m = mk+mp
a = 0.80; S = m*(g+a); p("S", S); p("N person", mp*(g+a)); p("G person", mp*g)
a2, th = 1.5, radians(12)
S2 = m*g/cos(th); p("S2", S2); p("Sx", S2*sin(th)); p("ma", m*a2); p("F luft", S2*sin(th)-m*a2)
p("a max 2.5 kN", 2500/m - g)

# =====================================================================
head("EKSAMEN 4")
print("1 Sonarboye")
m, H, L, D = 14.0, 30.0, 0.90, 0.12
v = sqrt(2 * g * H); p("v", v); p("t", v / g); p("Ek", m * g * H)
V = pi * (D / 2)**2 * L; rho = m / V
p("V", V); p("rho", rho)
Fres = (rho - rho_s) * V * g; p("Fres", Fres); p("a", Fres / m)
Vf = Fres / ((rho_s - rho_l) * g); p("V flottor", Vf); p("L", Vf * 1000)

print("2 Merkeboye")
d, hb, m = 1.2, 2.0, 600.0
A = pi * (d / 2)**2; dyp = m / (rho_s * A)
p("A", A, "m2"); p("V under", m / rho_s, "m3"); p("dypgang", dyp, "m")
p("p bunn abs", p0 + rho_s * g * dyp, "Pa"); p("overtrykk", rho_s * g * dyp, "Pa")
B2 = rho_s * g * A * 1.10; S = B2 - m * g
p("B ved 1.10", B2, "N"); p("G", m * g, "N"); p("S kjetting", S, "N")
p("a ved brudd", S / m, "m/s2")

print("3 Kranarm med sylinder")
F = (200 * g * 1.5 + 600 * g * 3.0) / 0.5
p("tau G", 200 * g * 1.5 + 600 * g * 3.0); p("F sylinder", F); p("A (ned)", F - 800 * g)
I = 200 * 3.0**2 / 3 + 600 * 3.0**2
p("I", I); al = (200 * g * 1.5 + 600 * g * 3.0) / I; p("alpha", al); p("a tupp", al * 3.0)
dEp = 200 * g * 1.5 * sin(radians(30)) + 600 * g * 3.0 * sin(radians(30))
p("dEp 30 grader", dEp); p("omega 30 (energi)", sqrt(2 * dEp / I)); p("v tupp", 3.0 * sqrt(2 * dEp / I))

print("4 Container pa slipp")
m, th, ms, mk, h, t = 800.0, radians(18), 0.90, 0.60, 8.0, 30.0
G = m * g; Gx = G * sin(th); Gy = G * cos(th)
p("G", G); p("Gx", Gx); p("Gy", Gy); p("F start", Gx + ms * Gy)
s = h / sin(th); a = 2 * s / t**2
p("s", s); p("a", a); p("Rk", mk * Gy); p("Rk+Gx", mk * Gy + Gx); p("ma", m * a); p("F", Gx + mk * Gy + m * a)
p("dEp", G * h); p("W f", mk * Gy * s)
amax = (7000 - Gx - mk * Gy) / m; p("a max", amax); p("t min", sqrt(2 * s / amax))
m, th, mk, h, t = 800.0, radians(18), 0.60, 8.0, 30.0
s = h/sin(th); v = s/t; r = 0.15; w = v/r
p("s", s); p("v", v); p("omega", w); p("rpm", w*60/(2*pi))
G = m*g; S = mk*G*cos(th) + G*sin(th); p("S konst fart", S); p("tau", S*r)

print("5 Fartoyet snur")
I, t, d = 1.5e8, 15.0, 55.0
al = 2*(pi/2)/t**2; tau = I*al; F = tau/d; p("alpha", al); p("tau", tau); p("F", F)
p("dp 40 kN / 4 m2", 40e3/4.0)
v = 12*KN; k2 = 1 + 2*10e3/(rho_s*v**2); p("v", v); p("k", sqrt(k2)); p("v2", sqrt(k2)*v)
p("v rask", sqrt(9.0**2 + 2*80e3/rho_s))

print("6 Bjelke med utkraging")
B = (-4 * 1 + 10 * 2 + 6 * 5) / 4; A = 20 - B; p("B", B); p("A", A)
B = (46 + 3 * 2) / 4; A = 23 - B; p("B m/egenvekt", B); p("A", A)
p("F hoyre ende A=0", (4 * 5 + 10 * 2 + 3 * 2) / 1)

print("7 Bunkring")
q = 60 / 3600; A = pi * 0.05**2
p("q", q); p("A", A); p("v", q / A)
p("t 42 m3 min", 42 / 60 * 60); p("h", 42 / 15); p("p bunn", p0 + rho_d * g * 42 / 15); p("overtrykk", rho_d * g * 42 / 15)
v1 = q / A; v3 = q / (pi * 0.03**2); p("v munnstykke 6 cm", v3); p("dp", 0.5 * rho_d * (v3**2 - v1**2))

print("8 Svingbar davit")
I = 300 * 3.5**2 / 3 + 2000 * 3.5**2
p("I arm", 300 * 3.5**2 / 3); p("I bat", 2000 * 3.5**2); p("I", I)
al = 2 * (pi / 4) / 6**2; p("alpha", al); p("tau", I * al)
w = al * 6; p("omega max", w); p("v tupp", w * 3.5); p("E rot", 0.5 * I * w**2)
alb = w**2 / (2 * radians(3)); p("alpha brems", alb); p("tau brems", I * alb)

# =====================================================================
head("EKSAMEN 5")
print("1 Signalpistolen")
v0, H = 40.0, 15.0
t1 = v0/g; h1 = v0**2/(2*g); p("t topp", t1); p("h", h1); p("over havet", h1+H)
p("t tilbake", 2*t1); tv = rot_pos(g/2, -v0, -H); p("t vann", tv); p("siste 15 m", tv-2*t1)
p("v vann", v0-g*tv)
T = 11.0; p("v0 for 11 s", (0.5*g*T**2 - H)/T)

print("2 Kjolevann opp til dekk")
q, D1, D2, h, p1 = 0.030, 0.12, 0.08, 5.0, 150e3
A1 = pi * D1**2 / 4; A2 = pi * D2**2 / 4; v1 = q / A1; v2 = q / A2
p("A1", A1); p("A2", A2); p("v1", v1); p("v2", v2)
dk = 0.5 * rho_s * (v2**2 - v1**2); dh = rho_s * g * h
p("rho g h", dh); p("1/2 rho dv2", dk); p("p2 overtrykk", p1 - dh - dk)
p("h maks", (p1 - dk) / (rho_s * g))

print("3 Loftesekk for anker")
m, dyp = 300.0, 25.0
pd = p0 + rho_s * g * dyp; p("p", pd); p("ganger", pd / p0)
V = m / rho_st; B = rho_s * V * g; S = m * g - B
p("V", V); p("B", B); p("G", m * g); p("tilsynelatende", S)
Vs = S / (rho_s * g); p("V sekk", Vs)
F = rho_s * 0.35 * g - S; p("F netto 0.35", F); p("a", F / m)

print("4 Kasse med tau i vinkel")
m, th, mk, b = 200.0, radians(15), 0.40, radians(25)
G = m * g; Gx = G * sin(th); Gy = G * cos(th)
p("G", G); p("Gx", Gx); p("Gy", Gy); p("sin25", sin(b)); p("cos25", cos(b))
S = (Gx + mk * Gy) / (cos(b) + mk * sin(b)); N = Gy - S * sin(b)
p("teller", Gx + mk * Gy); p("nevner", cos(b) + mk * sin(b)); p("S", S); p("N", N); p("R", mk * N)
p("W S 5 m", S * cos(b) * 5); p("dEp 5 m", Gx * 5); p("W f 5 m", mk * N * 5); p("sum", Gx * 5 + mk * N * 5)
a = (S - Gx - mk * Gy) / m; p("a parallell", a)

print("5 Vanntett dor")
mass = rho_st * 1.0 * 0.80 * 0.015; I = mass * 0.80**2 / 3
p("m", mass); p("I", I)
phi = pi / 2; t = 2.0; al = 2 * phi / t**2; w = al * t
p("alpha", al); p("omega", w); p("tau", I * al); p("F kant", I * al / 0.80)
p("E rot", 0.5 * I * w**2)
phib = radians(10); alb = w**2 / (2 * phib); p("alpha brems", alb); p("tau brems", I * alb)

print("6 Jolle")
m = 90.0; G = m*g; L = 3.6; dA = 1.4; h = 1.0; mu = 0.45
FB = G*dA/L; FA = G - FB; p("G", G); p("FA", FA); p("FB", FB)
sb = h/L; cb = sqrt(1-sb**2); Lh = L*cb; xG = dA*cb
p("beta", degrees(asin(sb))); p("cos", cb); p("Lh", Lh); p("xG", xG); p("lang", (L-dA)*cb)
N = G*xG/(Lh+mu*h); R = mu*N; p("N", N); p("R=Fx", R); p("Fy", G-N); p("Lh+mu h", Lh+mu*h); p("G xG", G*xG)
p("F hender", sqrt(R**2+(G-N)**2))

print("7 Livbatovelse")
m, H, sb = 4500.0, 20.0, 3.0
v = sqrt(2 * g * H); p("v", v); p("t", v / g); p("Ek", m * g * H)
F = m * g * H / sb; p("F netto", F); p("a", F / m); p("antall g", F / m / g); p("F vann", m * (F / m + g))

print("8 Bjelke ved kaikanten")
B = (30 * 3 - 10 * 7 + 8 * 8) / 5; A = 30 - 10 + 8 - B; p("B", B); p("A", A)
B = (30 * 3 + 8 * 8) / 5; A = 38 - B; p("B uten kran", B); p("A", A)
F = (30 * 3 + 8 * 8) / 7; p("F kran for B=0", F); p("A da", 38 - F)
