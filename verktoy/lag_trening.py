#!/usr/bin/env python3
"""Lager treningsoppgavene (krefter på skråplan, statikk, hydrodynamikk, rotasjonsdynamikk).

Bruk (fra roten av repoet):
    python3 verktoy/lag_trening.py

Skriver:
    docs/data/trening.json og docs/data/trening.js   data til nettappen
    docs/trening/fig/*.svg                           figurene
    oppgaver/trening-<tema>.md                       lesbare sider på GitHub

Alle tall i oppgavetekst, fasit og løsning regnes ut her, så de henger sammen.
"""
import json
import re
from math import asin, atan, atan2, cos, degrees, floor, log10, pi, radians, sin, sqrt, tan
from pathlib import Path

import trening_figurer as fig

ROT = Path(__file__).resolve().parent.parent
g = 9.81
RHO_S, RHO_F = 1025.0, 1000.0
KNOP = 1852 / 3600

SUP = str.maketrans("0123456789-−", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻")


# ------------------------------------------------------------------ tallformatering
def n(x, s=3):
    """Tall med s gjeldende siffer, desimalkomma og minus som −."""
    if x == 0:
        return "0"
    d = s - 1 - floor(log10(abs(x)))
    r = round(x, d)
    if r != 0 and floor(log10(abs(r))) > floor(log10(abs(x))):   # 9,996 → 10,0
        d -= 1
        r = round(x, d)
    txt = f"{int(round(r))}" if d <= 0 else f"{r:.{d}f}"
    neg = txt.startswith("-")
    txt = txt.lstrip("-")
    hel, _, des = txt.partition(".")
    if len(hel) > 4:
        grupper = []
        while hel:
            grupper.insert(0, hel[-3:])
            hel = hel[:-3]
        hel = " ".join(grupper)
    txt = hel + ("," + des if des else "")
    return ("−" if neg else "") + txt


def e(x, s=3):
    """Tall på formen 4,42·10⁻³."""
    eks = floor(log10(abs(x)))
    m = x / 10 ** eks
    if round(m, s - 1) >= 10:
        eks += 1
        m = x / 10 ** eks
    return f"{n(m, s)}·10{str(eks).translate(SUP)}"


def u(x, enhet, s=3):
    return f"{n(x, s)} {enhet}"


def ue(x, enhet, s=3):
    return f"{e(x, s)} {enhet}"


def h(t):
    """Liten markup: X_{ab} → X<sub>ab</sub>, X^{2} → <sup>2</sup>. Resten escapes."""
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"_\{([^}]*)\}", r"<sub>\1</sub>", t)
    t = re.sub(r"\^\{([^}]*)\}", r"<sup>\1</sup>", t)
    return t


def TX(t):
    return {"t": "tx", "h": h(t)}


def EQ(t):
    return {"t": "eq", "h": h(t)}


def DEL(b, q, svar, steg, hint="", stj=False, figur=None):
    return {"b": b, "s": stj, "q": h(q), "hint": h(hint), "steg": steg, "svar": h(svar), "figur": figur}


def OPPG(nr, tittel, niva, intro, deler, figur=None, alt=""):
    return {"nr": nr, "tittel": tittel, "niva": niva, "intro": h(intro), "figur": figur, "figurAlt": alt, "deler": deler}


FIGURER = {}


def lagre_fig(navn, svg):
    FIGURER[navn] = svg
    return f"trening/fig/{navn}.svg"


GRUNN, MIDDELS, STJ, EKS = "Grunnleggende", "Middels", "Stjernenivå (*)", "Som eksamen 2025"


# ================================================================== KREFTER PÅ SKRÅPLAN
def krefter():
    opp = []

    # K1 -----------------------------------------------------------
    m, th, ms, mk = 80.0, 25, 0.60, 0.45
    G = m * g; Gx = G * sin(radians(th)); Gy = G * cos(radians(th))
    N = Gy; Rmax = ms * N; Fstart = Gx + Rmax; Fkonst = Gx + mk * N
    f1 = lagre_fig("k1", fig.skraplan(th, "25°", "Kasse på en lasterampe som heller 25°", kasse="80 kg"))
    f1l = lagre_fig("k1-krefter", fig.skraplan(th, "25°", "Kreftene på kassen: G med komponentene Gx og Gy, normalkraften N og friksjonen Rs",
                                               w=560, h=330, kasse="", krefter={"G": 120}))
    opp.append(OPPG(1, "Kasse på lasterampe", GRUNN,
        f"En kasse med masse {u(m, 'kg', 2)} står på en lasterampe som heller {th}° med horisontalen. "
        f"Statisk friksjonskoeffisient er μ_{{s}} = {n(ms, 2)}, og kinetisk er μ_{{k}} = {n(mk, 2)}.",
        [
            DEL("a", "Tegn kreftene som virker på kassen når den står i ro. Regn ut tyngdekraften G, og dekomponer den i "
                   "G_{x} langs rampa og G_{y} normalt på rampa.",
              f"G = {u(G, 'N')}, G_{{x}} = {u(Gx, 'N')}, G_{{y}} = {u(Gy, 'N')}",
              [TX("Kreftene er tyngdekraften G (loddrett ned), normalkraften N (vinkelrett ut fra rampa) og den statiske "
                 "friksjonen R_{s} (opp langs rampa, fordi kassen vil gli nedover)."),
               TX("Legg x-aksen langs rampa og y-aksen normalt på den. Vinkelen mellom G og normalen er lik rampevinkelen."),
               EQ(f"G = m g = {u(m, 'kg', 2)} · 9,81 m/s² = {u(G, 'N')}"),
               EQ(f"G_{{x}} = G sin {th}° = {u(G, 'N')} · {n(sin(radians(th)))} = {u(Gx, 'N')}"),
               EQ(f"G_{{y}} = G cos {th}° = {u(G, 'N')} · {n(cos(radians(th)))} = {u(Gy, 'N')}")],
              hint="G_{x} = G sin θ og G_{y} = G cos θ, der θ er vinkelen til rampa.",
              figur=f1l),
            DEL("b", "Blir kassen liggende i ro? Hvor stor er friksjonskraften som faktisk virker?",
              f"Ja, den ligger i ro. R_{{s}} = {u(Gx, 'N')} (maks {u(Rmax, 'N')})",
              [EQ(f"ΣF_{{y}} = N − G_{{y}} = 0 ⇒ N = {u(N, 'N')}"),
               EQ(f"R_{{s,max}} = μ_{{s}} N = {n(ms, 2)} · {u(N, 'N')} = {u(Rmax, 'N')}"),
               TX(f"Det som drar kassen nedover, er G_{{x}} = {u(Gx, 'N')}. Det er mindre enn {u(Rmax, 'N')}, så kassen blir liggende."),
               TX("Statisk friksjon er bare så stor som den må være for å holde kassen i ro:"),
               EQ(f"ΣF_{{x}} = R_{{s}} − G_{{x}} = 0 ⇒ R_{{s}} = {u(Gx, 'N')} (opp langs rampa)")],
              hint="Sammenlign G_{x} med den største statiske friksjonen μ_{s} N."),
            DEL("c", "Hvor stor kraft F parallelt med rampa trengs for akkurat å sette kassen i bevegelse oppover?",
              f"F = {u(Fstart, 'N')}",
              [TX("Når kassen dras oppover, virker friksjonen nedover. Akkurat idet den begynner å gli, er friksjonen maksimal."),
               EQ(f"ΣF_{{x}} = F − G_{{x}} − μ_{{s}} N = 0"),
               EQ(f"F = G_{{x}} + μ_{{s}} N = {u(Gx, 'N')} + {u(Rmax, 'N')} = {u(Fstart, 'N')}")],
              hint="Friksjonen snur retning: nå virker den nedover rampa."),
            DEL("d", "Når kassen først er i bevegelse, hvor stor kraft trengs for å dra den oppover med konstant fart?",
              f"F = {u(Fkonst, 'N')}",
              [TX("Konstant fart betyr ΣF_{x} = 0 (Newtons 1. lov), og nå virker kinetisk friksjon."),
               EQ(f"F = G_{{x}} + μ_{{k}} N = {u(Gx, 'N')} + {n(mk, 2)} · {u(N, 'N')} = {u(Gx, 'N')} + {u(mk * N, 'N')} = {u(Fkonst, 'N')}"),
               TX("Det trengs mindre kraft for å holde kassen i gang enn for å få den i gang, fordi μ_{k} < μ_{s}.")]),
        ], figur=f1, alt="Kasse på en lasterampe som heller 25 grader"))

    # K2 (som eksamen 2025 oppgave 4) --------------------------------
    m, th, ms, mk, hh, t = 1200.0, 15, 0.50, 0.35, 6.0, 40.0
    G = m * g; Gx = G * sin(radians(th)); Gy = G * cos(radians(th)); N = Gy
    Fstart = Gx + ms * N
    s = hh / sin(radians(th)); a = 2 * s / t ** 2
    Rk = mk * N; F = Gx + Rk + m * a
    Ep = m * g * hh; Wf = Rk * s; v = a * t; Ek = 0.5 * m * v ** 2; W = F * s; P = W / t
    f2 = lagre_fig("k2", fig.skraplan(th, "15°", "Container på en slipp som heller 15°", kasse="1200 kg"))
    opp.append(OPPG(2, "Container opp en slipp", EKS,
        f"En container med masse {u(m, 'kg', 4)} står på en slipp som heller {th}°. Statisk friksjonskoeffisient er "
        f"μ_{{s}} = {n(ms, 2)} og kinetisk μ_{{k}} = {n(mk, 2)}. En vinsj trekker parallelt med slippen. "
        "Denne oppgaven er bygd opp på samme måte som oppgave 4 på eksamen høsten 2025.",
        [
            DEL("a", "Hvor stor er tyngdekraften og komponentene G_{x} og G_{y}? Hvor stor kraft må vinsjen gi for akkurat å sette containeren i bevegelse oppover?",
              f"G = {u(G / 1000, 'kN')}, G_{{x}} = {u(Gx / 1000, 'kN')}, G_{{y}} = {u(Gy / 1000, 'kN')}, F = {u(Fstart / 1000, 'kN')}",
              [EQ(f"G = m g = {u(m, 'kg', 4)} · 9,81 m/s² = {u(G / 1000, 'kN')}"),
               EQ(f"G_{{x}} = G sin {th}° = {u(Gx / 1000, 'kN')},   G_{{y}} = G cos {th}° = {u(Gy / 1000, 'kN')}"),
               EQ(f"ΣF_{{y}} = N − G_{{y}} = 0 ⇒ N = {u(N / 1000, 'kN')}"),
               TX("Akkurat idet containeren begynner å gli oppover, er friksjonen maksimal og peker nedover:"),
               EQ(f"ΣF_{{x}} = F − G_{{x}} − μ_{{s}} N = 0 ⇒ F = {u(Gx / 1000, 'kN')} + {n(ms, 2)} · {u(N / 1000, 'kN')} = {u(Fstart / 1000, 'kN')}")],
              hint="Samme fremgangsmåte som eksamen 2025 a)(iii): N fra ΣF_{y} = 0, deretter ΣF_{x} = 0 med R_{s} = μ_{s} N."),
            DEL("b", f"Containeren skal dras {n(hh, 2)} høydemeter opp slippen på {n(t, 2)} s. Vinsjen gir konstant kraft, og containeren starter i ro. "
                   "Hvor langt går containeren langs slippen, og hvilken akselerasjon trengs?",
              f"s = {u(s, 'm')}, a = {u(a, 'm/s²')}",
              [TX("Strekningen langs slippen er hypotenusen i en trekant med høyde h:"),
               EQ(f"s = h / sin {th}° = {u(hh, 'm', 2)} / {n(sin(radians(th)))} = {u(s, 'm')}"),
               TX("Start i ro og konstant akselerasjon:"),
               EQ(f"s = ½ a t² ⇒ a = 2 s / t² = 2 · {u(s, 'm')} / ({u(t, 's', 2)})² = {u(a, 'm/s²')}")],
              hint="Bruk s = v_{0} t + ½ a t² med v_{0} = 0."),
            DEL("c", "Hvor stor kraft må vinsjen levere under flyttingen?",
              f"F = {u(F / 1000, 'kN')}",
              [TX("Nå glir containeren, så friksjonen er kinetisk. Akselerasjonen peker oppover, samme vei som vinsjkraften:"),
               EQ(f"R_{{k}} = μ_{{k}} N = {n(mk, 2)} · {u(N / 1000, 'kN')} = {u(Rk / 1000, 'kN')}"),
               EQ(f"ΣF_{{x}} = F − G_{{x}} − R_{{k}} = m a"),
               EQ(f"F = G_{{x}} + R_{{k}} + m a = {u(Gx, 'N')} + {u(Rk, 'N')} + {u(m * a, 'N')} = {u(F / 1000, 'kN')}"),
               TX("Merk: I løsningsforslaget til eksamen 2025 står formelen som F_{motor} = R_{k} + G_{x} − m a, men tallet som er "
                 "regnet ut der, svarer til + m a. Det er + m a som er riktig.")],
              hint="ΣF_{x} = m a, der F peker opp langs slippen og både G_{x} og R_{k} peker ned."),
            DEL("d", "Hvor mye energi går med til å løfte containeren, og hvor stort er friksjonsarbeidet? Hva blir det totale arbeidet til vinsjen og gjennomsnittseffekten?",
              f"ΔE_{{p}} = {u(Ep / 1000, 'kJ')}, W_{{friksjon}} = {u(Wf / 1000, 'kJ')}, W_{{vinsj}} = {u(W / 1000, 'kJ')}, P = {u(P / 1000, 'kW')}",
              [EQ(f"ΔE_{{p}} = m g h = {u(m, 'kg', 4)} · 9,81 m/s² · {u(hh, 'm', 2)} = {u(Ep / 1000, 'kJ')}"),
               EQ(f"W_{{friksjon}} = R_{{k}} · s = {u(Rk, 'N')} · {u(s, 'm')} = {u(Wf / 1000, 'kJ')}"),
               TX(f"I tillegg har containeren fått kinetisk energi: v = a t = {u(v, 'm/s')}, så E_{{k}} = ½ m v² = {u(Ek, 'J')}."),
               EQ(f"W_{{vinsj}} = F · s = {u(F, 'N')} · {u(s, 'm')} = {u(W / 1000, 'kJ')}"),
               TX(f"Kontroll: {u(Ep / 1000, 'kJ')} + {u(Wf / 1000, 'kJ')} + {u(Ek / 1000, 'kJ')} = {u((Ep + Wf + Ek) / 1000, 'kJ')}."),
               EQ(f"P = W / t = {u(W, 'J')} / {u(t, 's', 2)} = {u(P / 1000, 'kW')}"),
               TX("Pass på prefiksene: i løsningsforslaget til eksamen 2025 står svarene i c) som 245 MJ og 537 MJ, "
                 "men med 500 kg og 50 m blir det 245 kJ og 537 kJ.")],
              hint="Arbeid = kraft · strekning. Friksjonen virker langs hele strekningen s, ikke bare høyden h."),
        ], figur=f2, alt="Container på en slipp som heller 15 grader"))

    # K3 -----------------------------------------------------------
    m, th, mk, b = 150.0, 12, 0.30, 20
    G = m * g; Gx = G * sin(radians(th)); Gy = G * cos(radians(th))
    S = (Gx + mk * Gy) / (cos(radians(b)) + mk * sin(radians(b)))
    N = Gy - S * sin(radians(b)); Spar = Gx + mk * Gy
    bopt = degrees(atan(mk)); Smin = (Gx + mk * Gy) / sqrt(1 + mk ** 2)
    f3 = lagre_fig("k3", fig.skraplan(th, "12°", "Jolle som dras opp en slipp med et tau som danner 20° med slippen", kasse="jolle", tau=b))
    opp.append(OPPG(3, "Tau i vinkel over slippen", MIDDELS,
        f"En jolle med masse {u(m, 'kg')} dras opp en slipp som heller {th}°. Den kinetiske friksjonskoeffisienten er "
        f"μ_{{k}} = {n(mk, 2)}. Tauet danner {b}° med slippen, og jolla dras med konstant fart.",
        [
            DEL("a", "Tegn kreftene på jolla. Dekomponer snorkraften S i en komponent langs slippen og en normalt på slippen.",
              f"S_{{x}} = S cos {b}° = {n(cos(radians(b)))} S, S_{{y}} = S sin {b}° = {n(sin(radians(b)))} S",
              [TX("Kreftene er G (loddrett ned), N (normalt ut fra slippen), friksjonen R_{k} (ned langs slippen) og snorkraften S."),
               EQ(f"S_{{x}} = S cos {b}° = {n(cos(radians(b)))} S   (langs slippen)"),
               EQ(f"S_{{y}} = S sin {b}° = {n(sin(radians(b)))} S   (normalt ut fra slippen)")],
              hint="Vinkelen mellom S og slippen er 20°, så komponenten langs slippen har cos."),
            DEL("b", "Skriv normalkraften N uttrykt ved S. Hvorfor blir N mindre enn G_{y}?",
              f"N = G_{{y}} − S sin {b}° = {u(Gy, 'N')} − {n(sin(radians(b)))} S",
              [EQ(f"G_{{y}} = m g cos {th}° = {u(m, 'kg')} · 9,81 m/s² · {n(cos(radians(th)))} = {u(Gy, 'N')}"),
               EQ(f"ΣF_{{y}} = N + S sin {b}° − G_{{y}} = 0 ⇒ N = G_{{y}} − S sin {b}°"),
               TX("Tauet løfter litt i jolla, så slippen trenger ikke bære hele G_{y}. Mindre N gir også mindre friksjon.")]),
            DEL("c", "Hvor stor må S være?",
              f"S = {u(S, 'N')}",
              [EQ(f"G_{{x}} = m g sin {th}° = {u(Gx, 'N')}"),
               EQ(f"ΣF_{{x}} = S cos {b}° − G_{{x}} − μ_{{k}} N = 0"),
               EQ(f"S cos {b}° − G_{{x}} − μ_{{k}}(G_{{y}} − S sin {b}°) = 0"),
               EQ(f"S = (G_{{x}} + μ_{{k}} G_{{y}}) / (cos {b}° + μ_{{k}} sin {b}°) = {u(Gx + mk * Gy, 'N')} / {n(cos(radians(b)) + mk * sin(radians(b)), 4)} = {u(S, 'N')}"),
               TX(f"Da er N = {u(N, 'N')} og friksjonen μ_{{k}} N = {u(mk * N, 'N')}.")],
              hint="Sett inn N fra b) i ΣF_{x} = 0, og samle alle ledd med S på én side."),
            DEL("d", "Hvor stor kraft trengs hvis tauet er parallelt med slippen? Ved hvilken vinkel med slippen blir snorkraften minst?",
              f"Parallelt: {u(Spar, 'N')}. Minst ved β = {u(bopt, '°').replace(chr(160), '')} med S = {u(Smin, 'N')}",
              [EQ(f"Parallelt tau: S = G_{{x}} + μ_{{k}} G_{{y}} = {u(Spar, 'N')}"),
               TX("Generelt er S(β) = (G_{x} + μ_{k} G_{y}) / (cos β + μ_{k} sin β). S er minst når nevneren er størst:"),
               EQ("d/dβ (cos β + μ_{k} sin β) = −sin β + μ_{k} cos β = 0 ⇒ tan β = μ_{k}"),
               EQ(f"β = arctan {n(mk, 2)} = {n(bopt)}°,   S_{{min}} = {u(Gx + mk * Gy, 'N')} / √(1 + μ_{{k}}²) = {u(Smin, 'N')}"),
               TX("Å trekke litt oppover lønner seg altså, men gevinsten er liten.")],
              hint="Skriv S som funksjon av vinkelen β og finn når nevneren er størst.", stj=True),
        ], figur=f3, alt="Jolle på en slipp med tau som trekker 20 grader over slippen"))

    # K4 -----------------------------------------------------------
    m, th, ms, mk, L = 400.0, 18, 0.30, 0.22, 9.0
    G = m * g; Gx = G * sin(radians(th)); Gy = G * cos(radians(th)); N = Gy
    a = (Gx - mk * N) / m; v = sqrt(2 * a * L); hh = L * sin(radians(th))
    Ep = m * g * hh; Ek = 0.5 * m * v ** 2; Wf = mk * N * L
    f4 = lagre_fig("k4", fig.skraplan(th, "18°", "Kasse på en ferjerampe som heller 18°", kasse="400 kg"))
    opp.append(OPPG(4, "Kasse som sklir ned ferjerampa", MIDDELS,
        f"En kasse med masse {u(m, 'kg')} blir satt fra seg på en ferjerampe som heller {th}°. Rampa er {u(L, 'm', 2)} lang. "
        f"Mellom kassen og rampa er μ_{{s}} = {n(ms, 2)} og μ_{{k}} = {n(mk, 2)}.",
        [
            DEL("a", "Vil kassen begynne å gli av seg selv når den slippes i ro øverst på rampa?",
              f"Ja: G_{{x}} = {u(Gx, 'N')} er større enn μ_{{s}} N = {u(ms * N, 'N')}",
              [EQ(f"G_{{x}} = m g sin {th}° = {u(Gx, 'N')}"),
               EQ(f"N = G_{{y}} = m g cos {th}° = {u(N, 'N')},   R_{{s,max}} = μ_{{s}} N = {u(ms * N, 'N')}"),
               TX("G_{x} er større enn den største friksjonen, så kassen glir."),
               TX(f"Raskere sjekk: kassen glir når tan θ > μ_{{s}}. Her er tan {th}° = {n(tan(radians(th)))} > {n(ms, 2)}.")],
              hint="Sammenlign G_{x} med μ_{s} N, eller tan θ med μ_{s}."),
            DEL("b", "Finn akselerasjonen nedover rampa.",
              f"a = {u(a, 'm/s²')}",
              [EQ(f"ΣF_{{x}} = G_{{x}} − μ_{{k}} N = m a"),
               EQ(f"a = (G_{{x}} − μ_{{k}} N) / m = ({u(Gx, 'N')} − {u(mk * N, 'N')}) / {u(m, 'kg')} = {u(a, 'm/s²')}"),
               TX("Det samme blir a = g(sin θ − μ_{k} cos θ), som viser at massen ikke spiller noen rolle.")]),
            DEL("c", "Hvor stor fart har kassen nederst på rampa?",
              f"v = {u(v, 'm/s')}",
              [EQ(f"v² = v_{{0}}² + 2 a s ⇒ v = √(2 · {u(a, 'm/s²')} · {u(L, 'm', 2)}) = {u(v, 'm/s')}")]),
            DEL("d", "Sett opp et energiregnskap: hvor mye potensiell energi tapes, hvor mye blir kinetisk energi, og hvor mye går til friksjonsarbeid?",
              f"ΔE_{{p}} = {u(Ep / 1000, 'kJ')}, E_{{k}} = {u(Ek / 1000, 'kJ')}, W_{{friksjon}} = {u(Wf / 1000, 'kJ')}",
              [EQ(f"h = L sin {th}° = {u(L, 'm', 2)} · {n(sin(radians(th)))} = {u(hh, 'm')}"),
               EQ(f"ΔE_{{p}} = m g h = {u(Ep / 1000, 'kJ')}"),
               EQ(f"E_{{k}} = ½ m v² = ½ · {u(m, 'kg')} · ({u(v, 'm/s')})² = {u(Ek / 1000, 'kJ')}"),
               EQ(f"W_{{friksjon}} = μ_{{k}} N L = {u(mk * N, 'N')} · {u(L, 'm', 2)} = {u(Wf / 1000, 'kJ')}"),
               TX(f"Kontroll: {u(Ek / 1000, 'kJ')} + {u(Wf / 1000, 'kJ')} = {u((Ek + Wf) / 1000, 'kJ')} = ΔE_{{p}}.")]),
        ], figur=f4, alt="Kasse på en ferjerampe som heller 18 grader"))

    # K5 -----------------------------------------------------------
    m, ms, mk, kr, L = 650.0, 0.40, 0.30, 30, 3.0
    thmax = degrees(atan(ms))
    F = m * g * (sin(radians(kr)) - ms * cos(radians(kr)))
    a = g * (sin(radians(kr)) - mk * cos(radians(kr))); v = sqrt(2 * a * L)
    f5 = lagre_fig("k5", fig.skraplan(kr, "30°", "Kasse på dekk når skipet krenger 30°", kasse="650 kg", dekk=True))
    opp.append(OPPG(5, "Last på dekk når skipet krenger", MIDDELS,
        f"En kasse med masse {u(m, 'kg')} står på dekk. Mellom kassen og dekket er μ_{{s}} = {n(ms, 2)} og μ_{{k}} = {n(mk, 2)}. "
        "Når skipet krenger, blir dekket et skråplan.",
        [
            DEL("a", "Ved hvilken krengningsvinkel begynner en usikret kasse å gli?",
              f"θ = {n(thmax)}°",
              [TX("Kassen begynner å gli når G_{x} blir like stor som den største statiske friksjonen:"),
               EQ("m g sin θ = μ_{s} m g cos θ ⇒ tan θ = μ_{s}"),
               EQ(f"θ = arctan {n(ms, 2)} = {n(thmax)}°"),
               TX("Massen faller bort: det gjelder både lette og tunge kasser.")],
              hint="Sett G_{x} = μ_{s} N og del på m g cos θ."),
            DEL("b", f"Skipet krenger {kr}°. Kassen er surret med en strapp parallelt med dekket. Hvor stor kraft må strappen minst holde?",
              f"F = {u(F, 'N')}",
              [TX("Strappen må ta det friksjonen ikke klarer. Den minste kraften får vi når den statiske friksjonen er maksimal:"),
               EQ(f"ΣF_{{x}} = F + μ_{{s}} N − G_{{x}} = 0 ⇒ F = m g (sin {kr}° − μ_{{s}} cos {kr}°)"),
               EQ(f"F = {u(m, 'kg')} · 9,81 m/s² · ({n(sin(radians(kr)))} − {n(ms * cos(radians(kr)))}) = {u(F, 'N')}")],
              hint="Strapp og friksjon virker begge oppover dekket."),
            DEL("c", f"Strappen ryker ved {kr}° krengning. Hvor stor fart har kassen etter å ha glidd {u(L, 'm', 2)} langs dekket?",
              f"a = {u(a, 'm/s²')}, v = {u(v, 'm/s')}",
              [EQ(f"a = g (sin {kr}° − μ_{{k}} cos {kr}°) = 9,81 · ({n(sin(radians(kr)))} − {n(mk * cos(radians(kr)))}) = {u(a, 'm/s²')}"),
               EQ(f"v = √(2 a s) = √(2 · {u(a, 'm/s²')} · {u(L, 'm', 2)}) = {u(v, 'm/s')}"),
               TX("I virkeligheten krenger skipet frem og tilbake, men dette gir et inntrykk av hvor fort usikret last kommer i fart.")],
              stj=True),
        ], figur=f5, alt="Kasse på et dekk som heller 30 grader"))

    # K6 -----------------------------------------------------------
    m1, m2, th, ms, mk = 60.0, 50.0, 30, 0.35, 0.25
    G1x = m1 * g * sin(radians(th)); N1 = m1 * g * cos(radians(th)); G2 = m2 * g
    a = (G2 - G1x - mk * N1) / (m1 + m2); S = m2 * (g - a)
    f6 = lagre_fig("k6", fig.skraplan(th, "30°", "Kasse på 60 kg på et skråplan, koblet med tau over en trinse til et lodd på 50 kg",
                                       h=320, kasse="60 kg", trinse="50 kg"))
    opp.append(OPPG(6, "Kasse og lodd over en trinse", STJ,
        f"En kasse på {u(m1, 'kg', 2)} står på et skråplan som heller {th}°. Et tau går fra kassen over en friksjonsfri trinse "
        f"øverst på planet til et lodd på {u(m2, 'kg', 2)} som henger fritt. Mellom kassen og planet er μ_{{s}} = {n(ms, 2)} "
        f"og μ_{{k}} = {n(mk, 2)}. Systemet holdes i ro og slippes.",
        [
            DEL("a", "Begynner systemet å bevege seg? Hvilken vei?",
              f"Ja, loddet går ned: {u(G2, 'N')} > {u(G1x + ms * N1, 'N')}",
              [TX("Loddet drar i kassen med sin tyngde, og kassen holdes igjen av G_{x} og friksjonen:"),
               EQ(f"m_{{2}} g = {u(G2, 'N')}"),
               EQ(f"G_{{1x}} + μ_{{s}} N_{{1}} = {u(G1x, 'N')} + {n(ms, 2)} · {u(N1, 'N')} = {u(G1x + ms * N1, 'N')}"),
               TX("Loddet trekker hardere enn det som holder igjen, så loddet går ned og kassen opp.")],
              hint="Sammenlign m_{2} g med G_{1x} + μ_{s} N_{1}."),
            DEL("b", "Finn akselerasjonen.",
              f"a = {u(a, 'm/s²')}",
              [TX("Newtons 2. lov for hvert legeme, med S som snordrag:"),
               EQ("Lodd: m_{2} g − S = m_{2} a"),
               EQ("Kasse: S − G_{1x} − μ_{k} N_{1} = m_{1} a"),
               TX("Legg sammen likningene, så forsvinner S:"),
               EQ(f"a = (m_{{2}} g − G_{{1x}} − μ_{{k}} N_{{1}}) / (m_{{1}} + m_{{2}}) = ({u(G2, 'N')} − {u(G1x, 'N')} − {u(mk * N1, 'N')}) / {u(m1 + m2, 'kg')} = {u(a, 'm/s²')}")],
              hint="Skriv én likning for loddet og én for kassen, og legg dem sammen."),
            DEL("c", "Hvor stort er snordraget?",
              f"S = {u(S, 'N')}",
              [EQ(f"S = m_{{2}}(g − a) = {u(m2, 'kg', 2)} · ({n(g)} − {n(a)}) m/s² = {u(S, 'N')}"),
               TX(f"Kontroll med kassen: S − G_{{1x}} − μ_{{k}} N_{{1}} = {u(S - G1x - mk * N1, 'N')} = m_{{1}} a = {u(m1 * a, 'N')}."),
               TX("Snordraget er mindre enn tyngden til loddet, ellers ville ikke loddet akselerert nedover.")]),
        ], figur=f6, alt="Kasse på skråplan koblet til et hengende lodd over en trinse"))

    return {
        "id": "krefter", "tittel": "Krefter på skråplan", "kort": "Som eksamen 2025, oppgave 4",
        "intro": "Skråplan med friksjon, slik som oppgave 4 på eksamen høsten 2025: dekomponer tyngdekraften, finn normalkraft "
                 "og friksjon, bruk Newtons lover langs planet og regn arbeid og energi.",
        "formler": [h(x) for x in [
            "G = m g,   G_{x} = G sin θ (langs planet),   G_{y} = G cos θ (normalt på planet)",
            "N = G_{y} når ingen andre krefter virker normalt på planet",
            "R_{s} ≤ μ_{s} N (statisk),   R_{k} = μ_{k} N (kinetisk)",
            "ΣF_{y} = 0 normalt på planet,   ΣF_{x} = m a langs planet",
            "s = v_{0} t + ½ a t²,   v = v_{0} + a t,   v² = v_{0}² + 2 a s",
            "W = F s,   E_{p} = m g h,   E_{k} = ½ m v²,   P = W / t",
            "En kasse glir av seg selv når tan θ > μ_{s}"]],
        "metode": [h(x) for x in [
            "Tegn alle kreftene: G, N, friksjonen (mot bevegelsen, eller mot det kassen vil gjøre) og trekk- eller skyvkrefter.",
            "Legg x-aksen langs planet og y-aksen normalt på det.",
            "Dekomponer G og eventuelle skrå krefter i x- og y-komponenter.",
            "Finn N fra ΣF_{y} = 0, og deretter friksjonen.",
            "Bruk ΣF_{x} = 0 (i ro eller konstant fart) eller ΣF_{x} = m a."]],
        "oppgaver": opp,
    }


# ================================================================== STATIKK
def statikk():
    opp = []

    # S1 -----------------------------------------------------------
    L, F1, x1, F2, x2, Gb = 6.0, 2.0, 1.5, 3.0, 4.5, 1.2
    B = (F1 * x1 + Gb * L / 2 + F2 * x2) / L
    A = F1 + F2 + Gb - B
    f = lagre_fig("s1", fig.bjelke(L, [(x1, "2,0 kN", None), (x2, "3,0 kN", None)], [(0, "fast", "A"), (L, "rull", "B")],
                                   "Landgang på 6,0 m med laster på 2,0 kN og 3,0 kN", egenvekt=(3.0, "1,2 kN (egenvekt)"),
                                   maal=[0, x1, 3.0, x2, L]))
    opp.append(OPPG(1, "Landgang på to opplegg", GRUNN,
        f"En landgang er {u(L, 'm', 2)} lang og hviler på et fast lager A i den ene enden og et rullelager B i den andre. "
        f"Den veier {u(Gb, 'kN', 2)} med tyngdepunktet på midten. To personer står {u(x1, 'm', 2)} og {u(x2, 'm', 2)} fra A "
        f"og belaster med {u(F1, 'kN', 2)} og {u(F2, 'kN', 2)}.",
        [
            DEL("a", "Tegn et fritt-legeme-diagram. Finn kraften fra lageret B ved å ta moment om A.",
              f"B = {u(B, 'kN')}",
              [TX("Kreftene er de to lastene, egenvekten i midten og lagerkreftene A og B (begge loddrett, fordi ingen laster er horisontale)."),
               TX("Moment om A: A har ingen arm og forsvinner fra likningen. Med klokka positivt:"),
               EQ(f"Στ_{{A}} = {n(F1, 2)} · {n(x1, 2)} + {n(Gb, 2)} · {n(L / 2, 2)} + {n(F2, 2)} · {n(x2, 2)} − B · {n(L, 2)} = 0"),
               EQ(f"B = ({n(F1 * x1)} + {n(Gb * L / 2)} + {n(F2 * x2)}) kN·m / {u(L, 'm', 2)} = {u(B, 'kN')}")],
              hint="Velg momentpunktet der en ukjent kraft angriper. Da forsvinner den fra likningen."),
            DEL("b", "Finn kraften fra lageret A.",
              f"A = {u(A, 'kN')} (loddrett opp)",
              [EQ(f"ΣF_{{y}} = A + B − {n(F1, 2)} − {n(Gb, 2)} − {n(F2, 2)} = 0 ⇒ A = {n(F1 + F2 + Gb, 2)} kN − {u(B, 'kN')} = {u(A, 'kN')}"),
               TX("ΣF_{x} = 0 gir A_{x} = 0, siden ingen krefter virker horisontalt.")]),
            DEL("c", "Kontroller svaret ved å ta moment om B.",
              f"A = {u(A, 'kN')} (stemmer)",
              [EQ(f"Στ_{{B}} = A · {n(L, 2)} − {n(F1, 2)} · {n(L - x1, 2)} − {n(Gb, 2)} · {n(L / 2, 2)} − {n(F2, 2)} · {n(L - x2, 2)} = 0"),
               EQ(f"A = ({n(F1 * (L - x1))} + {n(Gb * L / 2)} + {n(F2 * (L - x2))}) kN·m / {u(L, 'm', 2)} = {u(A, 'kN')}"),
               TX("Samme svar. En slik kontroll tar ett minutt og fanger opp de fleste fortegnsfeil.")]),
        ], figur=f, alt="Bjelke på et fast lager og et rullelager med to punktlaster og egenvekt"))

    # S2 -----------------------------------------------------------
    L, Gp, xB, P, xP = 5.0, 600.0, 3.0, 800.0, 3.2
    B = (Gp * L / 2 + P * xP) / xB; A = Gp + P - B
    xmax = xB + Gp * (xB - L / 2) / P
    B2 = (Gp * L / 2 + P * L) / xB; A2 = Gp + P - B2
    f = lagre_fig("s2", fig.bjelke(L, [(xP, "800 N", None)], [(0, "kloss", "A"), (xB, "kloss", "B")],
                                   "Planke på 5,0 m som ligger på to klosser A og B og stikker 2,0 m ut forbi B",
                                   egenvekt=(2.5, "600 N"), maal=[0, 2.5, xB, L]))
    opp.append(OPPG(2, "Planke over kaikanten", MIDDELS,
        f"En planke er {u(L, 'm', 2)} lang og veier {u(Gp, 'N')}, med tyngdepunktet på midten. Den ligger løst på to klosser: "
        f"A helt i enden og B {u(xB, 'm', 2)} fra A, slik at {u(L - xB, 'm', 2)} stikker ut over kaikanten. En person på {u(P, 'N')} går utover planken.",
        [
            DEL("a", f"Personen står {u(xP, 'm', 2)} fra A. Finn kreftene fra klossene A og B.",
              f"A = {u(A, 'N', 2)}, B = {u(B, 'N')}",
              [EQ(f"Στ_{{A}} = B · {n(xB, 2)} − {u(Gp, 'N')} · {n(L / 2, 2)} − {u(P, 'N')} · {n(xP, 2)} = 0"),
               EQ(f"B = ({n(Gp * L / 2, 4)} + {n(P * xP, 4)}) N·m / {u(xB, 'm', 2)} = {u(B, 'N')}"),
               EQ(f"ΣF_{{y}} = 0 ⇒ A = {n(Gp + P, 4)} N − {u(B, 'N')} = {u(A, 'N', 2)}"),
               TX("A er bare så vidt positiv: planken er nær ved å vippe.")]),
            DEL("b", "Hvor langt ut kan personen gå før planken vipper?",
              f"{u(xmax, 'm', 4)} fra A, altså {u(xmax - xB, 'm')} utenfor B",
              [TX("Når planken akkurat vipper, løfter den seg fra A, og A = 0. Ta moment om B:"),
               EQ(f"{u(P, 'N')} · (x − {n(xB, 2)}) = {u(Gp, 'N')} · ({n(xB, 2)} − {n(L / 2, 2)})"),
               EQ(f"x − {n(xB, 2)} = {n(Gp * (xB - L / 2))} N·m / {u(P, 'N')} = {u(xmax - xB, 'm')} ⇒ x = {u(xmax, 'm', 4)}")],
              hint="Rett før planken vipper, er kraften fra A lik null."),
            DEL("c", "Planken boltes fast i A. Personen står helt ytterst. Hvor stor kraft må bolten ta opp, og i hvilken retning?",
              f"A = {u(abs(A2), 'N')}, rettet nedover (bolten holder planken nede)",
              [EQ(f"Στ_{{A}} = B · {n(xB, 2)} − {u(Gp, 'N')} · {n(L / 2, 2)} − {u(P, 'N')} · {n(L, 2)} = 0 ⇒ B = {u(B2, 'N')}"),
               EQ(f"ΣF_{{y}} = 0 ⇒ A = {n(Gp + P, 4)} N − {u(B2, 'N')} = {u(A2, 'N')}"),
               TX("Negativt fortegn betyr at kraften peker motsatt av det vi antok. Bolten må trekke planken ned.")],
              stj=True),
        ], figur=f, alt="Planke på to klosser som stikker ut over kaikanten"))

    # S3 -----------------------------------------------------------
    L, hw, Gb, Q = 4.0, 3.0, 500.0, 2000.0
    v = degrees(atan(hw / L)); S = (Gb * L / 2 + Q * L) / (L * sin(radians(v)))
    Ax = S * cos(radians(v)); Ay = Gb + Q - S * sin(radians(v)); A = sqrt(Ax ** 2 + Ay ** 2)
    d = 8.0e-3; Aw = pi * (d / 2) ** 2; sig = S / Aw
    f = lagre_fig("s3", fig.lastebom("Horisontal lastebom på 4,0 m, hengslet i veggen i A, med wire fra tuppen til veggen 3,0 m over A"))
    opp.append(OPPG(3, "Lastebom med wire", MIDDELS,
        f"En horisontal lastebom er {u(L, 'm', 2)} lang og hengslet i skottet i A. En wire går fra tuppen av bommen til skottet "
        f"{u(hw, 'm', 2)} over A. Bommen veier {u(Gb, 'N')} med tyngdepunktet på midten, og en last på {u(Q / 1000, 'kN', 2)} henger i tuppen.",
        [
            DEL("a", "Hvor stor vinkel danner wiren med bommen?",
              f"v = {n(v)}°",
              [EQ(f"tan v = {n(hw, 2)} / {n(L, 2)} ⇒ v = {n(v)}°   (sin v = {n(sin(radians(v)), 2)}, cos v = {n(cos(radians(v)), 2)})")]),
            DEL("b", "Finn snorkraften S i wiren.",
              f"S = {u(S, 'N')}",
              [TX("Ta moment om A, så forsvinner den ukjente hengselkraften. Armen til S er L sin v (avstanden fra A til virkningslinjen):"),
               EQ(f"S sin v · {n(L, 2)} = {u(Gb, 'N')} · {n(L / 2, 2)} + {u(Q, 'N')} · {n(L, 2)}"),
               EQ(f"S = {n(Gb * L / 2 + Q * L, 4)} N·m / ({n(sin(radians(v)), 2)} · {u(L, 'm', 2)}) = {u(S, 'N')}")],
              hint="Bare den delen av S som står vinkelrett på bommen gir moment om A."),
            DEL("c", "Finn kraften fra hengselet på bommen: komponentene, størrelsen og retningen.",
              f"A_{{x}} = {u(Ax, 'N')} (ut fra skottet), A_{{y}} = {u(Ay, 'N')} (opp), A = {u(A, 'N')}",
              [EQ(f"ΣF_{{x}} = A_{{x}} − S cos v = 0 ⇒ A_{{x}} = {u(S, 'N')} · {n(cos(radians(v)), 2)} = {u(Ax, 'N')}"),
               EQ(f"ΣF_{{y}} = A_{{y}} + S sin v − {u(Gb, 'N')} − {u(Q, 'N')} = 0 ⇒ A_{{y}} = {u(Gb + Q, 'N')} − {u(S * sin(radians(v)), 'N')} = {u(Ay, 'N')}"),
               EQ(f"A = √(A_{{x}}² + A_{{y}}²) = {u(A, 'N')},   {n(degrees(atan(Ay / Ax)), 2)}° over horisontalen"),
               TX("Wiren drar bommen inn mot skottet, så skottet må presse bommen ut. Det meste av lasten bæres av wiren.")]),
            DEL("d", "Wiren har diameter 8,0 mm. Hvor stor er den mekaniske spenningen i wiren?",
              f"σ = {u(sig / 1e6, 'MPa')}",
              [EQ(f"A_{{wire}} = π r² = π · (4,0·10⁻³ m)² = {ue(Aw, 'm²')}"),
               EQ(f"σ = F_{{N}} / A = {u(S, 'N')} / {ue(Aw, 'm²')} = {ue(sig, 'Pa')} = {u(sig / 1e6, 'MPa')}")],
              stj=True),
        ], figur=f, alt="Lastebom hengslet i et skott med en wire fra tuppen opp til skottet"))

    # S4 -----------------------------------------------------------
    L, ml, mp, th, ms, dp = 5.0, 15.0, 80.0, 65, 0.40, 3.0
    Nd = (ml + mp) * g
    Ns = (ml * g * L / 2 * cos(radians(th)) + mp * g * dp * cos(radians(th))) / (L * sin(radians(th)))
    Rmax = ms * Nd
    dmax = (Rmax * L * sin(radians(th)) - ml * g * L / 2 * cos(radians(th))) / (mp * g * cos(radians(th)))
    f = lagre_fig("s4", fig.stige("Stige på 5,0 m som lener mot et skott og danner 65° med dekket, med en person 3,0 m oppe"))
    opp.append(OPPG(4, "Stige mot et skott", STJ,
        f"En stige er {u(L, 'm', 2)} lang og har masse {u(ml, 'kg', 2)} med tyngdepunktet på midten. Den lener mot et glatt skott "
        f"(ingen friksjon der) og danner {th}° med dekket. Mellom foten og dekket er μ_{{s}} = {n(ms, 2)}. "
        f"En person på {u(mp, 'kg', 2)} står {u(dp, 'm', 2)} oppe langs stigen.",
        [
            DEL("a", "Hvilke krefter virker på stigen? Tegn dem.",
              "Toppen: N_{s} vannrett ut fra skottet. Foten: N_{d} loddrett opp og friksjonen R vannrett mot skottet. I tillegg tyngdene.",
              [TX("Ved skottet er det ingen friksjon, så kraften der er bare en normalkraft N_{s}, vannrett ut fra skottet."),
               TX("Ved foten virker normalkraften N_{d} loddrett opp og friksjonen R langs dekket, inn mot skottet (stigen vil skli ut)."),
               TX("Tyngden til stigen virker på midten, og tyngden til personen der personen står.")]),
            DEL("b", "Finn normalkraften fra dekket og fra skottet.",
              f"N_{{d}} = {u(Nd, 'N')}, N_{{s}} = {u(Ns, 'N')}",
              [EQ(f"ΣF_{{y}} = N_{{d}} − (m_{{s}} + m_{{p}}) g = 0 ⇒ N_{{d}} = {u(ml + mp, 'kg', 2)} · 9,81 m/s² = {u(Nd, 'N')}"),
               TX("Ta moment om foten. Armen til en loddrett kraft er den vannrette avstanden, og armen til N_{s} er høyden til toppen:"),
               EQ(f"N_{{s}} · L sin {th}° = m_{{s}} g · (L/2) cos {th}° + m_{{p}} g · d cos {th}°"),
               EQ(f"N_{{s}} · {u(L * sin(radians(th)), 'm')} = {n(ml * g * L / 2 * cos(radians(th)))} N·m + {n(mp * g * dp * cos(radians(th)))} N·m ⇒ N_{{s}} = {u(Ns, 'N')}")],
              hint="Moment om foten fjerner både N_{d} og friksjonen."),
            DEL("c", "Hvor stor friksjon trengs i foten? Blir stigen stående?",
              f"R = {u(Ns, 'N')}, og maks friksjon er {u(Rmax, 'N')}: stigen står",
              [EQ(f"ΣF_{{x}} = R − N_{{s}} = 0 ⇒ R = {u(Ns, 'N')}"),
               EQ(f"R_{{max}} = μ_{{s}} N_{{d}} = {n(ms, 2)} · {u(Nd, 'N')} = {u(Rmax, 'N')}"),
               TX("Friksjonen som trengs, er mindre enn den største mulige, så stigen står.")]),
            DEL("d", "Hvor langt opp langs stigen kan personen gå før stigen sklir?",
              f"d = {u(dmax, 'm')} (av {u(L, 'm', 2)})",
              [TX("Stigen sklir når friksjonen som trengs, blir μ_{s} N_{d}. Da er N_{s} = R_{max}:"),
               EQ(f"R_{{max}} · L sin {th}° = m_{{s}} g (L/2) cos {th}° + m_{{p}} g d cos {th}°"),
               EQ(f"d = ({n(Rmax * L * sin(radians(th)), 4)} − {n(ml * g * L / 2 * cos(radians(th)), 4)}) N·m / {n(mp * g * cos(radians(th)), 4)} N = {u(dmax, 'm')}"),
               TX("Jo høyere personen står, jo større blir N_{s}, og jo mer friksjon trengs i foten.")],
              stj=True),
        ], figur=f, alt="Stige som lener mot et skott"))

    # S5 -----------------------------------------------------------
    m, bb, hc, hF, ms = 2500.0, 2.4, 2.6, 1.3, 0.50
    Fg = ms * m * g; Fv = m * g * (bb / 2) / hF; hkrit = bb / (2 * ms)
    f = lagre_fig("s5", fig.container_vind("Container på 2,4 m bredde og 2,6 m høyde med vindkraft midt på siden"))
    opp.append(OPPG(5, "Container i vind: glir eller velter?", MIDDELS,
        f"En container har masse {u(m / 1000, 'tonn', 2)}, er {u(bb, 'm', 2)} bred og {u(hc, 'm', 2)} høy, med tyngdepunktet i midten. "
        f"Den står usikret på dekk med μ_{{s}} = {n(ms, 2)}. Vinden gir en vannrett kraft F som vi tenker oss angriper {u(hF, 'm', 2)} over dekket.",
        [
            DEL("a", "Hvor stor må vindkraften være før containeren begynner å gli?",
              f"F = {u(Fg / 1000, 'kN')}",
              [EQ(f"N = m g = {u(m * g / 1000, 'kN')}"),
               EQ(f"F = μ_{{s}} N = {n(ms, 2)} · {u(m * g / 1000, 'kN')} = {u(Fg / 1000, 'kN')}")]),
            DEL("b", "Containeren står mot en stoppekloss og kan ikke gli. Hvor stor vindkraft trengs for å velte den om kanten K?",
              f"F = {u(Fv / 1000, 'kN')}",
              [TX("Når containeren akkurat vipper, hviler hele tyngden på kanten K. Ta moment om K:"),
               EQ(f"F · {u(hF, 'm', 2)} = m g · {u(bb / 2, 'm', 2)}"),
               EQ(f"F = {u(m * g / 1000, 'kN')} · {n(bb / 2, 2)} / {n(hF, 2)} = {u(Fv / 1000, 'kN')}")],
              hint="Armen til tyngden er den vannrette avstanden fra K til tyngdepunktet: halve bredden."),
            DEL("c", "Hva skjer først uten stoppekloss? Hvor høyt over dekket må vindkraften angripe for at containeren skal velte før den glir?",
              f"Den glir først ({u(Fg / 1000, 'kN')} < {u(Fv / 1000, 'kN')}). Den velter først hvis kraften angriper over {u(hkrit, 'm', 2)}",
              [TX(f"Gliding krever {u(Fg / 1000, 'kN')}, velting {u(Fv / 1000, 'kN')}. Containeren glir først."),
               TX("Velting kommer før gliding hvis vippekraften er minst:"),
               EQ("m g · (b/2) / h_{F} < μ_{s} m g ⇒ h_{F} > b / (2 μ_{s})"),
               EQ(f"h_{{F}} > {n(bb, 2)} m / (2 · {n(ms, 2)}) = {u(hkrit, 'm', 2)}"),
               TX("Massen faller bort. Høye, smale kolli velter lettere enn de glir.")],
              stj=True),
        ], figur=f, alt="Container med vindkraft fra siden"))

    # S6 -----------------------------------------------------------
    L, F1, x1, F2, x2, vv = 4.0, 3.0, 1.0, 2.0, 3.0, 60
    F2x = F2 * cos(radians(vv)); F2y = F2 * sin(radians(vv))
    B = (F1 * x1 + F2y * x2) / L; Ax = F2x; Ay = F1 + F2y - B; A = sqrt(Ax ** 2 + Ay ** 2)
    f = lagre_fig("s6", fig.bjelke(L, [(x1, "F₁ = 3,0 kN", None), (x2, "F₂ = 2,0 kN", vv)], [(0, "fast", "A"), (L, "rull", "B")],
                                   "Bjelke på 4,0 m med en loddrett kraft på 3,0 kN og en skrå kraft på 2,0 kN i 60° med bjelken",
                                   maal=[0, x1, x2, L]))
    opp.append(OPPG(6, "Bjelke med en skrå kraft", MIDDELS,
        f"En bjelke er {u(L, 'm', 2)} lang med et fast lager i A og et rullelager i B. Den belastes med F_{{1}} = {u(F1, 'kN', 2)} loddrett "
        f"{u(x1, 'm', 2)} fra A, og med F_{{2}} = {u(F2, 'kN', 2)} {u(x2, 'm', 2)} fra A. F_{{2}} danner {vv}° med bjelken, som figuren viser. "
        "Se bort fra vekten til bjelken.",
        [
            DEL("a", "Dekomponer F_{2} i en vannrett og en loddrett komponent.",
              f"F_{{2x}} = {u(F2x, 'kN')} (mot høyre), F_{{2y}} = {u(F2y, 'kN')} (ned)",
              [EQ(f"F_{{2x}} = F_{{2}} cos {vv}° = {u(F2, 'kN', 2)} · {n(cos(radians(vv)), 2)} = {u(F2x, 'kN')}"),
               EQ(f"F_{{2y}} = F_{{2}} sin {vv}° = {u(F2, 'kN', 2)} · {n(sin(radians(vv)))} = {u(F2y, 'kN')}")]),
            DEL("b", "Finn kraften fra rullelageret B.",
              f"B = {u(B, 'kN')} (opp)",
              [TX("Et rullelager kan bare gi en kraft vinkelrett på underlaget, altså loddrett. Ta moment om A. F_{2x} går gjennom bjelkeaksen og gir ikke moment:"),
               EQ(f"B · {n(L, 2)} = {n(F1, 2)} · {n(x1, 2)} + {n(F2y)} · {n(x2, 2)} ⇒ B = {n(F1 * x1 + F2y * x2)} kN·m / {u(L, 'm', 2)} = {u(B, 'kN')}")],
              hint="Bare den loddrette komponenten av F_{2} gir moment om A."),
            DEL("c", "Finn kraften fra det faste lageret A: komponentene, størrelsen og retningen.",
              f"A_{{x}} = {u(Ax, 'kN')} mot venstre, A_{{y}} = {u(Ay, 'kN')} opp, A = {u(A, 'kN')} ({n(degrees(atan(Ay / Ax)))}° over horisontalen)",
              [EQ(f"ΣF_{{x}} = F_{{2x}} − A_{{x}} = 0 ⇒ A_{{x}} = {u(Ax, 'kN')} (mot venstre)"),
               EQ(f"ΣF_{{y}} = A_{{y}} + B − F_{{1}} − F_{{2y}} = 0 ⇒ A_{{y}} = {n(F1 + F2y)} − {n(B)} = {u(Ay, 'kN')}"),
               EQ(f"A = √(A_{{x}}² + A_{{y}}²) = {u(A, 'kN')},   arctan(A_{{y}} / A_{{x}}) = {n(degrees(atan(Ay / Ax)))}°"),
               TX("Hele den vannrette lasten må tas av det faste lageret, fordi rullelageret ikke kan ta vannrette krefter.")]),
        ], figur=f, alt="Bjelke med en loddrett og en skrå kraft"))

    return {
        "id": "statikk", "tittel": "Statikk og likevekt", "kort": "Bjelker, bommer, stiger og velting",
        "intro": "Likevekt for stive legemer: fritt-legeme-diagram, kraft- og momentlikevekt, opplagerkrefter, wirer og velting.",
        "formler": [h(x) for x in [
            "Likevekt: ΣF_{x} = 0,   ΣF_{y} = 0,   Στ = 0 om hvilket som helst punkt",
            "Dreiemoment: τ = F · a, der a er armen (vinkelrett avstand fra punktet til kraftens virkningslinje)",
            "τ = r F sin β, der β er vinkelen mellom r og F",
            "Kraftpar: τ = F · a",
            "Mekanisk spenning: σ = F_{N} / A",
            "Fast lager: to ukjente (A_{x}, A_{y}). Rullelager og glatt flate: én, vinkelrett på flaten. Wire og tau: langs tauet."]],
        "metode": [h(x) for x in [
            "Tegn et fritt-legeme-diagram med alle laster, egenvekten i tyngdepunktet og alle opplagerkrefter.",
            "Ta moment om punktet der flest ukjente krefter angriper. Da forsvinner de fra likningen.",
            "Bruk ΣF_{x} = 0 og ΣF_{y} = 0 for resten.",
            "Kontroller med moment om et annet punkt.",
            "Et negativt svar betyr at kraften peker motsatt vei av det du antok."]],
        "oppgaver": opp,
    }


# ================================================================== HYDRODYNAMIKK
def hydro():
    opp = []

    # H1 -----------------------------------------------------------
    D1, D2, qL = 64e-3, 22e-3, 500.0
    q = qL / 1000 / 60; A1 = pi * D1 ** 2 / 4; A2 = pi * D2 ** 2 / 4; v1 = q / A1; v2 = q / A2
    dp = 0.5 * RHO_F * (v2 ** 2 - v1 ** 2); hmax = v2 ** 2 / (2 * g)
    opp.append(OPPG(1, "Brannslange med dyse", GRUNN,
        f"En brannslange har indre diameter {u(D1 * 1000, 'mm', 2)}, og dysen har diameter {u(D2 * 1000, 'mm', 2)} ved åpningen. "
        f"Volumstrømmen er {u(qL, 'L/min')} ferskvann (ρ = 1000 kg/m³).",
        [
            DEL("a", "Regn om volumstrømmen til m³/s. Finn farten i slangen og ut av dysen.",
              f"q = {ue(q, 'm³/s')}, v_{{1}} = {u(v1, 'm/s')}, v_{{2}} = {u(v2, 'm/s')}",
              [EQ(f"q = {u(qL, 'L/min')} = {qL:.0f} · 10⁻³ m³ / 60 s = {ue(q, 'm³/s')}"),
               EQ(f"A_{{1}} = π d²/4 = π · ({n(D1, 2)} m)² / 4 = {ue(A1, 'm²')}   ⇒ v_{{1}} = q / A_{{1}} = {u(v1, 'm/s')}"),
               EQ(f"A_{{2}} = π · ({n(D2, 2)} m)² / 4 = {ue(A2, 'm²')}   ⇒ v_{{2}} = q / A_{{2}} = {u(v2, 'm/s')}")],
              hint="1 L = 10⁻³ m³ og 1 min = 60 s. q = A v."),
            DEL("b", "Hvor stort overtrykk må det være i slangen rett før dysen? Dysen er vannrett, og strålen går ut i friluft.",
              f"p_{{1}} − p_{{0}} = {u(dp / 1000, 'kPa')} (omtrent {n(dp / 1e5, 2)} bar)",
              [TX("Bernoulli mellom punkt 1 i slangen og punkt 2 i strålen, i samme høyde. I strålen er trykket lik lufttrykket p_{0}:"),
               EQ("p_{1} + ½ρv_{1}² = p_{0} + ½ρv_{2}²"),
               EQ(f"p_{{1}} − p_{{0}} = ½ρ(v_{{2}}² − v_{{1}}²) = ½ · 1000 · ({n(v2)}² − {n(v1)}²) Pa = {u(dp / 1000, 'kPa')}")],
              hint="Bernoulli med samme høyde: p + ½ρv² er lik i begge punktene."),
            DEL("c", "Hvor høyt kan strålen nå hvis den rettes rett opp? Se bort fra luftmotstand.",
              f"h = {u(hmax, 'm')}",
              [TX("Bernoulli fra dyseåpningen (fart v_{2}) til toppen av strålen (fart 0), med p_{0} begge steder:"),
               EQ(f"½ρv_{{2}}² = ρ g h ⇒ h = v_{{2}}² / (2g) = ({u(v2, 'm/s')})² / (2 · 9,81 m/s²) = {u(hmax, 'm')}")]),
        ]))

    # H2 -----------------------------------------------------------
    D1, D2, dp = 0.150, 0.075, 12.0e3
    A1 = pi * D1 ** 2 / 4; A2 = pi * D2 ** 2 / 4; rA = A2 / A1
    q = A2 * sqrt(2 * dp / ((1 - rA ** 2) * RHO_S)); v1 = q / A1; v2 = q / A2
    dpB = 0.5 * RHO_S * (v2 ** 2 - v1 ** 2)
    f = lagre_fig("h2", fig.venturi("Venturimåler: rør på 150 mm som snevres inn til 75 mm, med trykkuttak før og i innsnevringen"))
    opp.append(OPPG(2, "Venturimåler i kjølevannsrøret", MIDDELS,
        f"I et kjølevannsrør med diameter {u(D1 * 1000, 'mm')} sitter en venturimåler der røret snevres inn til {u(D2 * 1000, 'mm', 2)}. "
        f"Det strømmer sjøvann (ρ = 1025 kg/m³), og trykkfallet mellom røret og innsnevringen er Δp = {u(dp / 1000, 'kPa')}.",
        [
            DEL("a", "Finn arealforholdet r_{A} = A_{2} / A_{1} og arealet A_{2}.",
              f"r_{{A}} = {n(rA)}, A_{{2}} = {ue(A2, 'm²')}",
              [EQ(f"r_{{A}} = A_{{2}} / A_{{1}} = (d_{{2}} / d_{{1}})² = ({n(D2 * 1000, 2)} / {n(D1 * 1000)})² = {n(rA)}"),
               EQ(f"A_{{2}} = π · ({n(D2, 3)} m)² / 4 = {ue(A2, 'm²')}")],
              hint="Arealet går som diameteren i andre: halv diameter gir en firedel av arealet."),
            DEL("b", "Finn volumstrømmen. Oppgi svaret i L/s og m³/h.",
              f"q = {u(q * 1000, 'L/s')} = {u(q * 3600, 'm³/h')}",
              [EQ("q = A_{2} √(2Δp / ((1 − r_{A}²) ρ))"),
               EQ(f"q = {ue(A2, 'm²')} · √(2 · {n(dp, 3)} Pa / ((1 − {n(rA)}²) · 1025 kg/m³)) = {ue(A2, 'm²')} · {u(v2, 'm/s')} = {ue(q, 'm³/s')}"),
               EQ(f"q = {u(q * 1000, 'L/s')} = {u(q * 3600, 'm³/h')}")],
              hint="Formelen for trykkfallsmåling står i formelsamlingen."),
            DEL("c", "Vis at Bernoullis likning og kontinuitetslikningen gir samme trykkfall.",
              f"½ρ(v_{{2}}² − v_{{1}}²) = {u(dpB / 1000, 'kPa')}, som stemmer",
              [EQ(f"v_{{2}} = q / A_{{2}} = {u(v2, 'm/s')},   v_{{1}} = q / A_{{1}} = {u(v1, 'm/s')}   (v_{{2}} = 4 v_{{1}})"),
               EQ("p_{1} + ½ρv_{1}² = p_{2} + ½ρv_{2}² ⇒ Δp = ½ρ(v_{2}² − v_{1}²)"),
               EQ(f"Δp = ½ · 1025 · ({n(v2)}² − {n(v1)}²) Pa = {u(dpB / 1000, 'kPa')}"),
               TX("Formelen for trykkfallsmåling er nettopp Bernoulli og kontinuitetslikningen satt sammen og løst for q.")]),
            DEL("d", "Hva blir trykkfallet hvis volumstrømmen dobles?",
              f"Δp = {u(4 * dp / 1000, 'kPa')} (fire ganger så stort)",
              [TX("Fra formelen er q proporsjonal med √Δp, så Δp er proporsjonal med q²."),
               EQ(f"Δp_{{ny}} = 2² · {u(dp / 1000, 'kPa')} = {u(4 * dp / 1000, 'kPa')}")],
              stj=True),
        ], figur=f, alt="Venturimåler med trykkuttak før og i innsnevringen"))

    # H3 -----------------------------------------------------------
    d, dyp = 0.050, 2.5
    dp = RHO_S * g * dyp; v = sqrt(2 * g * dyp); A = pi * d ** 2 / 4; q = A * v; F = dp * A
    opp.append(OPPG(3, "Lekkasje i skroget", GRUNN,
        f"Et skip får et hull med diameter {u(d * 100, 'cm', 2)} i skroget, {u(dyp, 'm', 2)} under vannlinjen. "
        "Innenfor er det luft med atmosfæretrykk. Sjøvann har ρ = 1025 kg/m³.",
        [
            DEL("a", "Hvor stort er overtrykket i sjøen ved hullet?",
              f"Δp = {u(dp / 1000, 'kPa')}",
              [EQ(f"p − p_{{0}} = ρ g d = 1025 kg/m³ · 9,81 m/s² · {u(dyp, 'm', 2)} = {u(dp / 1000, 'kPa')}")]),
            DEL("b", "Hvor fort strømmer vannet inn?",
              f"v = {u(v, 'm/s')}",
              [TX("Bernoulli fra havoverflaten (p_{0}, fart 0, høyde d over hullet) til hullet (p_{0} på innsiden, fart v):"),
               EQ("p_{0} + ρ g d = p_{0} + ½ρv² ⇒ v = √(2 g d)"),
               EQ(f"v = √(2 · 9,81 m/s² · {u(dyp, 'm', 2)}) = {u(v, 'm/s')}")],
              hint="Velg ett punkt på havoverflaten langt unna, der vannet står stille."),
            DEL("c", "Hvor mye vann strømmer inn per sekund og per time?",
              f"q = {u(q * 1000, 'L/s')} = {u(q * 3600, 'm³/h')}",
              [EQ(f"A = π d²/4 = {ue(A, 'm²')}"),
               EQ(f"q = A v = {ue(A, 'm²')} · {u(v, 'm/s')} = {ue(q, 'm³/s')} = {u(q * 1000, 'L/s')}"),
               EQ(f"Per time: {ue(q, 'm³/s')} · 3600 s = {u(q * 3600, 'm³')}")]),
            DEL("d", "Hvor stor kraft trengs for å holde en plate over hullet fra innsiden?",
              f"F = {u(F, 'N')}",
              [EQ(f"F = Δp · A = {n(dp, 3)} Pa · {ue(A, 'm²')} = {u(F, 'N')}"),
               TX("Det tilsvarer omtrent 5 kg. Et lite hull kan holdes tett med håndkraft, men et hull med dobbel diameter gir fire ganger så stor kraft.")]),
        ]))

    # H4 -----------------------------------------------------------
    Dr, qL, hh, D2 = 0.050, 6.0, 4.0, 0.030
    q = qL / 1000; A = pi * Dr ** 2 / 4; v = q / A
    p1 = RHO_S * g * hh; mdot = RHO_S * q; P = mdot * (g * hh + 0.5 * v ** 2)
    v2 = q / (pi * D2 ** 2 / 4); p1d = RHO_S * g * hh + 0.5 * RHO_S * (v2 ** 2 - v ** 2)
    f = lagre_fig("h4", fig.lensepumpe("Lensepumpe i bilgen med rør som går 4,0 m opp til et utløp i skutesiden"))
    opp.append(OPPG(4, "Lensepumpe", STJ,
        f"En lensepumpe pumper {u(qL, 'L/s', 2)} sjøvann fra bilgen opp gjennom et rør med indre diameter {u(Dr * 1000, 'mm', 2)} og ut "
        f"gjennom skutesiden. Utløpet (punkt 2) ligger {u(hh, 'm', 2)} over punkt 1 rett etter pumpa. Anta at punkt 1 ligger i samme høyde "
        "som vannflaten i bilgen, og se bort fra friksjon i røret.",
        [
            DEL("a", "Finn farten i røret.",
              f"v = {u(v, 'm/s')}",
              [EQ(f"A = π d²/4 = π · ({n(Dr, 2)} m)² / 4 = {ue(A, 'm²')}"),
               EQ(f"v = q / A = {ue(q, 'm³/s')} / {ue(A, 'm²')} = {u(v, 'm/s')}")]),
            DEL("b", "Hvor stort overtrykk må pumpa lage i punkt 1?",
              f"p_{{1}} − p_{{0}} = {u(p1 / 1000, 'kPa')}",
              [TX("Røret har samme diameter hele veien, så farten er lik i punkt 1 og 2. Ved utløpet er trykket p_{0}:"),
               EQ("p_{1} + ½ρv² + 0 = p_{0} + ½ρv² + ρ g h"),
               EQ(f"p_{{1}} − p_{{0}} = ρ g h = 1025 · 9,81 · {n(hh, 2)} Pa = {u(p1 / 1000, 'kPa')}")],
              hint="Når farten er lik i begge punktene, faller ½ρv² bort."),
            DEL("c", "Hvor stor effekt må pumpa minst levere? Vannet i bilgen står i ro.",
              f"P = {u(P, 'W')}",
              [TX("Hvert sekund løfter pumpa en masse ṁ = ρ q vann høyden h og gir det farten v:"),
               EQ(f"ṁ = ρ q = 1025 kg/m³ · {ue(q, 'm³/s')} = {u(mdot, 'kg/s')}"),
               EQ(f"P = ṁ (g h + ½ v²) = {u(mdot, 'kg/s')} · ({n(g * hh, 4)} + {n(0.5 * v ** 2)}) J/kg = {u(P, 'W')}"),
               TX("Dette er den teoretiske effekten. En virkelig pumpe har tap og trenger mer.")],
              hint="Effekt = energi per tid. Regn ut hvor mye potensiell og kinetisk energi vannet får per sekund."),
            DEL("d", f"Utløpet får en dyse med diameter {u(D2 * 1000, 'mm', 2)}. Hvilket overtrykk trengs nå i punkt 1?",
              f"p_{{1}} − p_{{0}} = {u(p1d / 1000, 'kPa')}",
              [EQ(f"v_{{2}} = q / A_{{2}} = {ue(q, 'm³/s')} / {ue(pi * D2 ** 2 / 4, 'm²')} = {u(v2, 'm/s')}"),
               EQ("p_{1} − p_{0} = ρ g h + ½ρ(v_{2}² − v_{1}²)"),
               EQ(f"p_{{1}} − p_{{0}} = {n(p1, 4)} Pa + ½ · 1025 · ({n(v2)}² − {n(v)}²) Pa = {u(p1d / 1000, 'kPa')}")],
              stj=True),
        ], figur=f, alt="Lensepumpe med rør opp til et utløp i skutesiden"))

    # H5 -----------------------------------------------------------
    Lb, Bb, mt, dmax = 20.0, 6.0, 30.0e3, 1.5
    Aw = Lb * Bb; d0 = mt / (RHO_S * Aw); last = RHO_S * Aw * dmax - mt
    dF = (mt + last) / (RHO_F * Aw); pb = RHO_S * g * dmax; Fb = pb * Aw
    opp.append(OPPG(5, "Lekter i sjøvann og ferskvann", MIDDELS,
        f"En lekter har rektangulær form, {u(Lb, 'm', 2)} lang og {u(Bb, 'm', 2)} bred, med loddrette sider. Tom har den masse "
        f"{u(mt / 1000, 'tonn', 2)}. Største tillatte dypgang er {u(dmax, 'm', 2)}. Sjøvann har ρ = 1025 kg/m³ og ferskvann 1000 kg/m³.",
        [
            DEL("a", "Hvor stor dypgang har den tomme lekteren i sjøvann?",
              f"d = {u(d0, 'm')} = {u(d0 * 100, 'cm', 2)}",
              [TX("Lekteren flyter når oppdriften er lik tyngden: ρ V g = m g, der V = L B d."),
               EQ(f"d = m / (ρ L B) = {n(mt, 2)} kg / (1025 kg/m³ · {n(Aw, 3)} m²) = {u(d0, 'm')}")],
              hint="Oppdrift = vekten av fortrengt vann."),
            DEL("b", "Hvor mye last kan lekteren ta i sjøvann?",
              f"m_{{last}} = {u(last / 1000, 'tonn', 4)}",
              [EQ(f"m_{{total}} = ρ L B d_{{max}} = 1025 · {n(Aw, 3)} · {n(dmax, 2)} kg = {u((mt + last) / 1000, 'tonn', 4)}"),
               EQ(f"m_{{last}} = {u((mt + last) / 1000, 'tonn', 4)} − {u(mt / 1000, 'tonn', 2)} = {u(last / 1000, 'tonn', 4)}")]),
            DEL("c", "Den fullastede lekteren slepes opp en elv til ferskvann. Hvor stor blir dypgangen?",
              f"d = {u(dF, 'm')}, altså {u((dF - dmax) * 100, 'cm', 2)} mer enn i sjøvann",
              [EQ(f"d = m_{{total}} / (ρ_{{fersk}} L B) = {n(mt + last, 4)} kg / (1000 · {n(Aw, 3)}) m² = {u(dF, 'm')}"),
               TX("Ferskvann er lettere, så lekteren må fortrenge mer vann for å bære den samme tyngden. "
                 "En lekter som er lastet til merket i sjøvann, er overlastet i ferskvann.")]),
            DEL("d", "Hvor stort er overtrykket mot bunnen ved full dypgang i sjøvann? Hvor stor kraft gir det på bunnen, og hva sammenligner du den med?",
              f"p = {u(pb / 1000, 'kPa')}, F = {u(Fb / 1e6, 'MN')}, lik tyngden til lekter og last",
              [EQ(f"p − p_{{0}} = ρ g d = 1025 · 9,81 · {n(dmax, 2)} Pa = {u(pb / 1000, 'kPa')}"),
               EQ(f"F = (p − p_{{0}}) · L B = {n(pb, 4)} Pa · {n(Aw, 3)} m² = {u(Fb / 1e6, 'MN')}"),
               EQ(f"(m_{{tom}} + m_{{last}}) g = {n(mt + last, 4)} kg · 9,81 m/s² = {u((mt + last) * g / 1e6, 'MN')}"),
               TX("Trykkraften på bunnen er nettopp oppdriften. Sidekreftene opphever hverandre.")],
              stj=True),
        ]))

    # H6 -----------------------------------------------------------
    dp, vkn = 3.2e3, 12.0
    v = sqrt(2 * dp / RHO_S); vk = v / KNOP; v12 = vkn * KNOP; dp12 = 0.5 * RHO_S * v12 ** 2
    opp.append(OPPG(6, "Fartslogg med pitotrør", MIDDELS,
        "En fartslogg har et rør som peker forover under skroget. I tuppen av røret stopper vannet opp. Loggen måler "
        "forskjellen mellom trykket i tuppen og trykket i vannet rundt (statisk trykk). Sjøvann har ρ = 1025 kg/m³.",
        [
            DEL("a", "Forklar med Bernoulli hvorfor trykket i tuppen er større enn trykket i vannet rundt.",
              "I tuppen er farten null, så p_{tupp} = p + ½ρv²",
              [TX("Følg en strømlinje som treffer tuppen. Vannet langt foran har farten v (relativt til skipet), og i tuppen står det stille:"),
               EQ("p + ½ρv² = p_{tupp} + 0 ⇒ p_{tupp} − p = ½ρv²"),
               TX("Hele bevegelsesenergien blir til trykk. Trykkforskjellen kalles det dynamiske trykket.")]),
            DEL("b", f"Loggen måler en trykkforskjell på {u(dp / 1000, 'kPa', 2)}. Hvor stor er farten gjennom vannet, i m/s og knop?",
              f"v = {u(v, 'm/s')} = {u(vk, 'knop')}",
              [EQ(f"v = √(2Δp / ρ) = √(2 · {n(dp, 2)} Pa / 1025 kg/m³) = {u(v, 'm/s')}"),
               EQ(f"v = {u(v, 'm/s')} / 0,5144 (m/s)/knop = {u(vk, 'knop')}")]),
            DEL("c", f"Hvilken trykkforskjell måler loggen ved {n(vkn, 2)} knop?",
              f"Δp = {u(dp12 / 1000, 'kPa')}",
              [EQ(f"v = {n(vkn, 2)} · 0,5144 m/s = {u(v12, 'm/s')}"),
               EQ(f"Δp = ½ρv² = ½ · 1025 · ({n(v12)})² Pa = {u(dp12 / 1000, 'kPa')}"),
               TX("Trykket går som farten i andre: 2,5 ganger så stor fart gir over 6 ganger så stort trykk.")]),
            DEL("d", "Skipet går mot en strøm på 2,0 knop, og loggen viser 12 knop. Hva er farten over grunn?",
              "10 knop",
              [TX("Loggen måler fart gjennom vannet, ikke over grunn. Med strømmen rett imot blir farten over grunn 12 − 2,0 = 10 knop."),
               TX("Derfor sammenligner navigatøren loggen med GPS-fart: forskjellen gir strømmen.")]),
        ]))

    return {
        "id": "hydro", "tittel": "Hydrodynamikk", "kort": "Bernoulli, kontinuitet, trykk og oppdrift",
        "intro": "Strømning og trykk: kontinuitetslikningen, Bernoullis likning, trykkfallsmåling, utstrømning, pumper, oppdrift og fartslogg.",
        "formler": [h(x) for x in [
            "p = F / A,   p = p_{0} + ρ g d",
            "q = ΔV / Δt = A v,   A_{1} v_{1} = A_{2} v_{2}",
            "Bernoulli: p + ½ρv² + ρ g h = konstant langs en strømlinje",
            "Trykkfallsmåling: q = A_{2} √(2Δp / ((1 − r_{A}²) ρ)),   r_{A} = A_{2} / A_{1}",
            "Oppdrift: F_{B} = ρ_{v} V_{v} g",
            "Utstrømning fra et hull h under overflaten: v = √(2 g h)",
            "Areal av sirkel: A = π r² = π d² / 4.   1 L = 10⁻³ m³"]],
        "metode": [h(x) for x in [
            "Regn om til SI-enheter: mm → m, L → m³, L/min → m³/s.",
            "Finn farten fra q = A v.",
            "Velg to punkter langs strømmen og skriv Bernoulli mellom dem. I en fri stråle og på en fri overflate er p = p_{0}. I en stor tank er v ≈ 0.",
            "Er p_{0} med på begge sider, kan du regne med overtrykk (p − p_{0}).",
            "Sjekk svaret: er farten og trykket rimelige for situasjonen?"]],
        "oppgaver": opp,
    }


# ================================================================== ROTASJONSDYNAMIKK
def rotasjon():
    opp = []

    # R1 -----------------------------------------------------------
    m, r, tau, t = 120.0, 0.25, 45.0, 2.0
    I = 0.5 * m * r ** 2; al = tau / I; w = al * t; ph = 0.5 * al * t ** 2; E = 0.5 * I * w ** 2
    opp.append(OPPG(1, "Vinsjtrommel som starter", GRUNN,
        f"En vinsjtrommel er en massiv sylinder med masse {u(m, 'kg')} og radius {u(r, 'm', 2)}. Motoren gir et konstant dreiemoment "
        f"på {u(tau, 'N·m', 2)}. Trommelen starter i ro, og vi ser bort fra last og friksjon.",
        [
            DEL("a", "Finn treghetsmomentet til trommelen.",
              f"I = {u(I, 'kg·m²')}",
              [EQ(f"I = ½ m r² = ½ · {u(m, 'kg')} · ({u(r, 'm', 2)})² = {u(I, 'kg·m²')}")],
              hint="Massiv sylinder om sin egen akse: I = ½ m r²."),
            DEL("b", "Finn vinkelakselerasjonen.",
              f"α = {u(al, 'rad/s²')}",
              [EQ(f"Στ = I α ⇒ α = τ / I = {u(tau, 'N·m', 2)} / {u(I, 'kg·m²')} = {u(al, 'rad/s²')}")]),
            DEL("c", f"Hvor stor vinkelfart har trommelen etter {n(t, 2)} s? Oppgi også i omdreininger per minutt. Hvor mange omdreininger har den gått?",
              f"ω = {u(w, 'rad/s')} = {u(w * 60 / (2 * pi), 'rpm')}, {u(ph / (2 * pi), 'omdreininger')}",
              [EQ(f"ω = ω_{{0}} + α t = {u(al, 'rad/s²')} · {u(t, 's', 2)} = {u(w, 'rad/s')}"),
               EQ(f"n = ω · 60 / (2π) = {u(w * 60 / (2 * pi), 'omdr./min')}"),
               EQ(f"φ = ½ α t² = ½ · {n(al)} · {n(t, 2)}² rad = {u(ph, 'rad')} = {n(ph)} / (2π) = {u(ph / (2 * pi), 'omdreininger')}")],
              hint="1 omdreining = 2π rad."),
            DEL("d", "Hvor stor rotasjonsenergi har trommelen da? Sammenlign med arbeidet motoren har gjort, τ · φ.",
              f"E_{{rot}} = {u(E, 'J')} = τ · φ",
              [EQ(f"E_{{rot}} = ½ I ω² = ½ · {n(I)} · {n(w)}² J = {u(E, 'J')}"),
               EQ(f"W = τ · φ = {u(tau, 'N·m', 2)} · {u(ph, 'rad')} = {u(tau * ph, 'J')}"),
               TX("Alt arbeidet motoren gjør, blir rotasjonsenergi når det ikke er friksjon. τ · φ for rotasjon svarer til F · s for rettlinjet bevegelse.")]),
        ]))

    # R2 -----------------------------------------------------------
    mn, rn, mb, Lb, r0, rpm = 40.0, 0.20, 15.0, 0.60, 0.20, 180.0
    In = 0.5 * mn * rn ** 2; Icm = mb * Lb ** 2 / 12; R = r0 + Lb / 2; Ib = Icm + mb * R ** 2
    It = In + 3 * Ib; w = rpm * 2 * pi / 60; E = 0.5 * It * w ** 2
    opp.append(OPPG(2, "Treghetsmomentet til en propell", MIDDELS,
        f"En propell har et nav som vi kan regne som en massiv sylinder med masse {u(mn, 'kg', 2)} og radius {u(rn, 'm', 2)}. "
        f"Den har tre blader. Hvert blad regner vi som en tynn stav med masse {u(mb, 'kg', 2)} og lengde {u(Lb, 'm', 2)}, "
        f"som går fra r = {u(r0, 'm', 2)} til r = {u(r0 + Lb, 'm', 2)} fra akselen.",
        [
            DEL("a", "Finn treghetsmomentet til navet.",
              f"I_{{nav}} = {u(In, 'kg·m²')}",
              [EQ(f"I_{{nav}} = ½ m r² = ½ · {u(mn, 'kg', 2)} · ({u(rn, 'm', 2)})² = {u(In, 'kg·m²')}")]),
            DEL("b", "Finn treghetsmomentet til ett blad om akselen.",
              f"I_{{blad}} = {u(Ib, 'kg·m²')}",
              [TX("Om sitt eget tyngdepunkt (midt på staven) er I_{cm} = 1/12 m L²:"),
               EQ(f"I_{{cm}} = 1/12 · {u(mb, 'kg', 2)} · ({u(Lb, 'm', 2)})² = {u(Icm, 'kg·m²')}"),
               TX(f"Tyngdepunktet ligger R = {n(r0, 2)} + {n(Lb / 2, 2)} = {u(R, 'm', 2)} fra akselen. Parallellakseteoremet:"),
               EQ(f"I_{{blad}} = I_{{cm}} + m R² = {n(Icm)} + {n(mb, 2)} · {n(R, 2)}² = {u(Ib, 'kg·m²')}")],
              hint="Bruk parallellakseteoremet: I_{R} = I_{cm} + m R²."),
            DEL("c", "Hva blir treghetsmomentet til hele propellen?",
              f"I = {u(It, 'kg·m²')}",
              [EQ(f"I = I_{{nav}} + 3 I_{{blad}} = {n(In)} + 3 · {n(Ib)} = {u(It, 'kg·m²')}"),
               TX("Bladene gir nesten alt, selv om de til sammen veier like mye som navet. Massen langt ut teller mest, fordi I går som r².")]),
            DEL("d", f"Hvor stor rotasjonsenergi har propellen ved {n(rpm, 3)} omdreininger per minutt?",
              f"E_{{rot}} = {u(E / 1000, 'kJ')}",
              [EQ(f"ω = 2π · {n(rpm, 3)} / 60 s = {u(w, 'rad/s')}"),
               EQ(f"E_{{rot}} = ½ I ω² = ½ · {n(It)} · {n(w)}² J = {u(E / 1000, 'kJ')}")]),
        ]))

    # R3 -----------------------------------------------------------
    r, I, m, t = 0.30, 8.0, 60.0, 2.0
    a = m * g / (m + I / r ** 2); S = m * (g - a); v = a * t; s = 0.5 * a * t ** 2; w = v / r
    Ep = m * g * s; Ek = 0.5 * m * v ** 2; Er = 0.5 * I * w ** 2
    f = lagre_fig("r3", fig.trommel_lodd("Anker på 60 kg som henger i et tau viklet rundt en trommel"))
    opp.append(OPPG(3, "Anker som firés ut fra trommelen", STJ,
        f"Et anker på {u(m, 'kg', 2)} henger i en kjetting som er viklet rundt en trommel med radius {u(r, 'm', 2)} og treghetsmoment "
        f"{u(I, 'kg·m²', 2)}. Bremsen slippes, og ankeret faller fra ro. Se bort fra friksjon, oppdrift og massen til kjettingen.",
        [
            DEL("a", "Sett opp Newtons 2. lov for ankeret og for trommelen, og finn akselerasjonen til ankeret.",
              f"a = {u(a, 'm/s²')}",
              [EQ("Ankeret: m g − S = m a"),
               EQ("Trommelen: S r = I α,   og kjettingen ruller av uten å gli: a = α r ⇒ S = I a / r²"),
               TX("Sett S inn i likningen for ankeret:"),
               EQ(f"m g − I a / r² = m a ⇒ a = m g / (m + I / r²) = {n(m * g, 4)} N / ({n(m, 2)} + {n(I / r ** 2)}) kg = {u(a, 'm/s²')}")],
              hint="Kjettingen kobler dem: a = α r. Bruk det til å eliminere α."),
            DEL("b", "Hvor stor er strekket i kjettingen?",
              f"S = {u(S, 'N')}",
              [EQ(f"S = m (g − a) = {u(m, 'kg', 2)} · ({n(g)} − {n(a)}) m/s² = {u(S, 'N')}"),
               TX(f"Kontroll: S r = {u(S * r, 'N·m')} og I α = I a / r = {u(I * a / r, 'N·m')}.")]),
            DEL("c", f"Hvor fort går ankeret, og hvor langt har det falt etter {n(t, 2)} s? Hvor stor vinkelfart har trommelen?",
              f"v = {u(v, 'm/s')}, s = {u(s, 'm')}, ω = {u(w, 'rad/s')}",
              [EQ(f"v = a t = {u(v, 'm/s')},   s = ½ a t² = {u(s, 'm')}"),
               EQ(f"ω = v / r = {u(v, 'm/s')} / {u(r, 'm', 2)} = {u(w, 'rad/s')}")]),
            DEL("d", "Kontroller med energibevaring.",
              f"m g s = {u(Ep, 'J', 4)} = E_{{k}} + E_{{rot}} = {u(Ek, 'J', 4)} + {u(Er, 'J', 4)}",
              [EQ(f"Tapt potensiell energi: m g s = {u(Ep, 'J', 4)}"),
               EQ(f"E_{{k}} = ½ m v² = {u(Ek, 'J', 4)},   E_{{rot}} = ½ I ω² = {u(Er, 'J', 4)}"),
               EQ(f"E_{{k}} + E_{{rot}} = {u(Ek + Er, 'J', 4)}"),
               TX("Et avvik på 1 J i siste siffer skyldes avrunding."),
               TX("Det stemmer. Over halvparten av energien går med til å sette trommelen i rotasjon.")]),
        ], figur=f, alt="Trommel med anker som henger i en kjetting"))

    # R4 -----------------------------------------------------------
    I, rpm, tau = 45.0, 300.0, 18.0
    w0 = rpm * 2 * pi / 60; E = 0.5 * I * w0 ** 2; al = tau / I; t = w0 / al; ph = w0 ** 2 / (2 * al)
    opp.append(OPPG(4, "Propellakselen stopper", GRUNN,
        f"En propellaksel med propell har treghetsmoment {u(I, 'kg·m²', 2)} og roterer med {n(rpm, 3)} omdreininger per minutt. "
        f"Motoren kobles fra, og et konstant friksjonsmoment på {u(tau, 'N·m', 2)} bremser akselen.",
        [
            DEL("a", "Finn vinkelfarten og rotasjonsenergien før motoren kobles fra.",
              f"ω_{{0}} = {u(w0, 'rad/s')}, E_{{rot}} = {u(E / 1000, 'kJ')}",
              [EQ(f"ω_{{0}} = 2π · {n(rpm, 3)} / 60 s = {u(w0, 'rad/s')}"),
               EQ(f"E_{{rot}} = ½ I ω_{{0}}² = ½ · {n(I, 2)} · {n(w0)}² J = {u(E / 1000, 'kJ')}")]),
            DEL("b", "Hvor lang tid tar det før akselen står stille?",
              f"t = {u(t, 's')}",
              [EQ(f"α = −τ / I = −{n(tau, 2)} / {n(I, 2)} = {u(-al, 'rad/s²', 2)}"),
               EQ(f"ω = ω_{{0}} + α t = 0 ⇒ t = ω_{{0}} / |α| = {n(w0)} / {n(al, 2)} s = {u(t, 's')}")]),
            DEL("c", "Hvor mange omdreininger går akselen før den stopper?",
              f"{u(ph / (2 * pi), 'omdreininger')} ({u(ph, 'rad')})",
              [EQ(f"ω² = ω_{{0}}² + 2 α φ ⇒ φ = ω_{{0}}² / (2|α|) = {n(w0)}² / (2 · {n(al, 2)}) rad = {u(ph, 'rad')}"),
               EQ(f"φ / (2π) = {u(ph / (2 * pi), 'omdreininger')}")]),
            DEL("d", "Vis at friksjonsarbeidet τ · φ er lik rotasjonsenergien fra a).",
              f"τ · φ = {u(tau * ph / 1000, 'kJ')} = E_{{rot}}",
              [EQ(f"W = τ · φ = {u(tau, 'N·m', 2)} · {u(ph, 'rad')} = {u(tau * ph / 1000, 'kJ')}"),
               TX("All rotasjonsenergien går tapt som varme i friksjonen. Det gir en rask kontroll av c): φ = E_{rot} / τ.")]),
        ]))

    # R5 -----------------------------------------------------------
    m, L, F, b = 40.0, 0.90, 60.0, 60
    I = m * L ** 2 / 3; tau = L * F * sin(radians(b)); al = tau / I; t = sqrt(2 * (pi / 2) / al); F2 = tau / (L / 2)
    f = lagre_fig("r5", fig.dor_ovenfra("Vanntett dør sett ovenfra, 0,90 m bred, med et tau i ytterkanten som trekker med 60 N i 60° med døra"))
    opp.append(OPPG(5, "Vanntett dør med tau", MIDDELS,
        f"En vanntett dør er {u(L, 'm', 2)} bred og har masse {u(m, 'kg', 2)}. Den henger på en loddrett hengselakse, så tyngden gir ikke "
        f"dreiemoment. Vi regner døra som en tynn stav som roterer om enden. Et tau i ytterkanten trekker med {u(F, 'N', 2)} "
        f"i {b}° vinkel med døra, som figuren viser. Se bort fra friksjon i hengslene.",
        [
            DEL("a", "Finn treghetsmomentet til døra om hengselaksen.",
              f"I = {u(I, 'kg·m²')}",
              [EQ(f"I = ⅓ m L² = ⅓ · {u(m, 'kg', 2)} · ({u(L, 'm', 2)})² = {u(I, 'kg·m²')}")],
              hint="Stav om enden: I = ⅓ m L²."),
            DEL("b", "Finn dreiemomentet fra tauet og vinkelakselerasjonen til døra.",
              f"τ = {u(tau, 'N·m')}, α = {u(al, 'rad/s²')}",
              [EQ(f"τ = r F sin β = {u(L, 'm', 2)} · {u(F, 'N', 2)} · sin {b}° = {u(tau, 'N·m')}"),
               EQ(f"α = τ / I = {n(tau)} / {n(I)} rad/s² = {u(al, 'rad/s²')}")],
              hint="Bare kraftkomponenten vinkelrett på døra gir dreiemoment."),
            DEL("c", "Hvor lang tid tar det å svinge døra 90° fra ro, hvis dreiemomentet holdes konstant?",
              f"t = {u(t, 's')}",
              [EQ("φ = ½ α t² med φ = 90° = π/2 rad"),
               EQ(f"t = √(2φ / α) = √(2 · {n(pi / 2)} / {n(al)}) s = {u(t, 's')}")]),
            DEL("d", "Hvor stor kraft må du bruke midt på døra, vinkelrett på den, for å gi samme vinkelakselerasjon?",
              f"F = {u(F2, 'N')}",
              [EQ(f"F · {u(L / 2, 'm', 2)} = {u(tau, 'N·m')} ⇒ F = {u(F2, 'N')}"),
               TX("Halv arm krever dobbelt så stort vinkelrett kraftbidrag. Derfor sitter håndtaket ytterst på døra.")]),
        ], figur=f, alt="Vanntett dør sett ovenfra med et tau som trekker i ytterkanten"))

    # R6 -----------------------------------------------------------
    m, R, hh = 90.0, 0.30, 1.2
    v = sqrt(4 * g * hh / 3); w = v / R; Ep = m * g * hh; Er = Ep / 3; vring = sqrt(g * hh); vgli = sqrt(2 * g * hh)
    f = lagre_fig("r6", fig.fat_rampe("Fullt oljefat som ruller ned en rampe med høyde 1,2 m"))
    opp.append(OPPG(6, "Oljefat som ruller ned en rampe", STJ,
        f"Et fullt oljefat med masse {u(m, 'kg', 2)} og radius {u(R, 'm', 2)} ruller uten å gli ned en rampe. Toppen av rampa er "
        f"{u(hh, 'm', 2)} høyere enn bunnen. Vi regner det fulle fatet som en massiv sylinder. Fatet starter i ro.",
        [
            DEL("a", "Hvor stor fart har fatet nederst på rampa?",
              f"v = {u(v, 'm/s')}",
              [TX("Energibevaring. Rullebevegelse har både translasjons- og rotasjonsenergi, og ω = v / R:"),
               EQ("m g h = ½ m v² + ½ I ω² = ½ m v² + ½ (½ m R²)(v / R)² = ¾ m v²"),
               EQ(f"v = √(4 g h / 3) = √(4 · 9,81 · {n(hh, 2)} / 3) m/s = {u(v, 'm/s')}")],
              hint="E_{tot} = E_{rot,cm} + E_{kin,cm}. Sett inn I = ½ m R² og ω = v / R."),
            DEL("b", "Hvor stor er vinkelfarten da?",
              f"ω = {u(w, 'rad/s')}",
              [EQ(f"ω = v / R = {u(v, 'm/s')} / {u(R, 'm', 2)} = {u(w, 'rad/s')}")]),
            DEL("c", "Hvor stor del av bevegelsesenergien er rotasjonsenergi?",
              f"En tredjedel: E_{{rot}} = {u(Er, 'J')} av {u(Ep, 'J')}",
              [EQ("E_{rot} / E_{tot} = (¼ m v²) / (¾ m v²) = 1/3"),
               EQ(f"E_{{rot}} = ⅓ m g h = ⅓ · {u(Ep, 'J')} = {u(Er, 'J')}")]),
            DEL("d", "Hva blir farten nederst for et tomt fat (regn det som et tynt rør, I = m R²)? Og for en kasse som glir uten friksjon?",
              f"Tomt fat: {u(vring, 'm/s')}. Kasse uten friksjon: {u(vgli, 'm/s')}",
              [EQ(f"Tynt rør: m g h = ½ m v² + ½ m R² (v/R)² = m v² ⇒ v = √(g h) = {u(vring, 'm/s')}"),
               EQ(f"Glidning uten friksjon: m g h = ½ m v² ⇒ v = √(2 g h) = {u(vgli, 'm/s')}"),
               TX("Jo mer av massen som ligger langt fra aksen, jo mer energi går til rotasjon, og jo saktere ruller legemet. "
                 "Massen og radien faller bort i alle tre tilfellene.")],
              stj=True),
        ], figur=f, alt="Oljefat som ruller ned en rampe"))

    return {
        "id": "rotasjon", "tittel": "Rotasjonsdynamikk", "kort": "Treghetsmoment, dreiemoment og rotasjonsenergi",
        "intro": "Rotasjon om en fast akse: vinkelfart og vinkelakselerasjon, treghetsmoment og parallellakseteoremet, Στ = I α, rotasjonsenergi og rulling.",
        "formler": [h(x) for x in [
            "ω = 2π f = 2π · n / 60 (n i omdreininger per minutt),   v = ω r,   a = α r",
            "ω = ω_{0} + α t,   φ = ω_{0} t + ½ α t²,   ω² = ω_{0}² + 2 α φ",
            "τ = r F sin β,   Στ = I α",
            "I = Σ m_{i} r_{i}²,   I_{R} = I_{cm} + m R² (parallellakseteoremet)",
            "Massiv sylinder: ½ m r².   Tynn ring/rør: m r².   Stav om midten: 1/12 m L².   Stav om enden: ⅓ m L².   Kule: ⅖ m r²",
            "E_{rot} = ½ I ω².   Rulling: E = ½ m v² + ½ I ω² med v = ω R",
            "Arbeid av et konstant dreiemoment: W = τ φ"]],
        "metode": [h(x) for x in [
            "Regn om til radianer: 1 omdreining = 2π rad, og n omdreininger per minutt gir ω = 2π n / 60.",
            "Finn treghetsmomentet: bruk tabellen og parallellakseteoremet, og summer delene.",
            "Summer dreiemomentene og bruk Στ = I α.",
            "Bruk bevegelseslikningene for rotasjon, som for rettlinjet bevegelse (s → φ, v → ω, a → α).",
            "Lodd i tau rundt en trommel: én likning for loddet, én for trommelen, og a = α r.",
            "Kontroller gjerne med energi: W = τ φ, eller m g h = E_{k} + E_{rot}."]],
        "oppgaver": opp,
    }


# ================================================================== markdown
def md_tekst(html):
    deler = re.split(r"(<[^>]+>)", html)
    return "".join(d if d.startswith("<") else re.sub(r"([\\`*_\[\]|~$])", r"\\\1", d) for d in deler)


def md_side(tema, alle):
    l = [f"# Treningsoppgaver: {tema['tittel']}", "",
         "[← Oversikt](../README.md) · " + " · ".join(
             f"[{t['tittel']}](trening-{t['id']}.md)" for t in alle if t["id"] != tema["id"]), "",
         md_tekst(tema["intro"]), "",
         "Prøv selv først. Åpne «Hint» hvis du står fast, og «Løsning» når du vil sjekke.", "",
         "## Formler", ""] + [f"- {md_tekst(f)}" for f in tema["formler"]] + ["", "## Slik går du fram", ""]
    l += [f"{i}. {md_tekst(m)}" for i, m in enumerate(tema["metode"], 1)] + ["", "---", ""]
    for o in tema["oppgaver"]:
        l += [f'<a name="oppgave-{o["nr"]}"></a>', "", f"## Oppgave {o['nr']}: {o['tittel']}", "",
              f"*{md_tekst(o['niva'])}*", "", md_tekst(o["intro"]), ""]
        if o["figur"]:
            l += [f"![{o['figurAlt']}](../docs/{o['figur']})", ""]
        for p in o["deler"]:
            stj = "**(\\*)** " if p["s"] else ""
            l += [f"**{p['b']})** {stj}{md_tekst(p['q'])}", ""]
            if p["hint"]:
                l += ["<details><summary>Hint</summary>", "", md_tekst(p["hint"]), "", "</details>", ""]
            l += ["<details><summary>Løsning</summary>", ""]
            if p.get("figur"):
                l += [f"![Kreftene](../docs/{p['figur']})", ""]
            for s in p["steg"]:
                l += [("&emsp;" if s["t"] == "eq" else "") + md_tekst(s["h"]), ""]
            l += [f"**Svar:** {md_tekst(p['svar'])}", "", "</details>", ""]
        l += ["[Til toppen ↑](#top)", "", "---", ""]
    l += ["*Øvingsoppgaver for egentrening.*", ""]
    return "\n".join(l)


def main():
    temaer = [krefter(), statikk(), hydro(), rotasjon()]
    data = {"temaer": temaer}
    figdir = ROT / "docs/trening/fig"
    figdir.mkdir(parents=True, exist_ok=True)
    for navn, svg in FIGURER.items():
        (figdir / f"{navn}.svg").write_text(svg, encoding="utf8")
    js = json.dumps(data, ensure_ascii=False, indent=1)
    (ROT / "docs/data/trening.json").write_text(js, encoding="utf8")
    (ROT / "docs/data/trening.js").write_text(
        "// Generert med verktoy/lag_trening.py\nwindow.TRENING = " + js + ";\n", encoding="utf8")
    for t in temaer:
        (ROT / f"oppgaver/trening-{t['id']}.md").write_text(md_side(t, temaer), encoding="utf8")
    antall = sum(len(t["oppgaver"]) for t in temaer)
    deler = sum(len(o["deler"]) for t in temaer for o in t["oppgaver"])
    print(f"{antall} oppgaver, {deler} deloppgaver, {len(FIGURER)} figurer")


if __name__ == "__main__":
    main()
