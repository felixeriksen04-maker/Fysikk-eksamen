#!/usr/bin/env python3
"""Lager eksamener.json / eksamener.js fra LaTeX-kildene til prøveeksamenene.

Bruk (fra roten av repoet):
    python3 verktoy/build_data.py latex docs/pdf docs/data

Argumentene er: <mappe med eksamenN.tex> <mappe med PDF-er> <utmappe>.
PDF-ene trengs for å finne sidetallene (pdfinfo og pdftotext fra poppler-utils).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

SRC, PDFDIR, OUT = (Path(a) for a in sys.argv[1:4])

UKER = {
    1: "Bevegelse og vektorer",
    2: "Newtons lover og krefter",
    3: "Friksjon, skråplan og sirkelbevegelse",
    4: "Arbeid, energi og effekt",
    5: "Trykk, oppdrift og strømning",
    6: "Rotasjon",
    7: "Statikk og likevekt",
}

SUP = str.maketrans("0123456789-−+=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻⁺⁼⁽⁾ⁿ")
LT, GT, EQ = "\ue000", "\ue001", "\ue003"  # plassholdere for <, > og = i HTML-tagger
SUB_MAP = dict(zip("0123456789aehijklmnoprstuvx+-=()",
                   "₀₁₂₃₄₅₆₇₈₉ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ₊₋₌₍₎"))
GREEK = {
    "mu": "μ", "theta": "θ", "varphi": "φ", "phi": "φ", "rho": "ρ", "Delta": "Δ", "pi": "π",
    "alpha": "α", "omega": "ω", "tau": "τ", "beta": "β", "lambda": "λ", "eta": "η",
    "le": "≤", "ge": "≥", "approx": "≈", "times": "×", "perp": "⊥", "Rightarrow": "⇒",
    "cdot": "·", "degr": "°", "max": "max", "sin": " sin ", "cos": " cos ", "tan": " tan ",
    "infty": "∞", "pm": "±", "to": "→",
}
THIN = "\u202f"


def braced(s, i):
    """Returner (innhold, ny indeks) for {…} som starter ved s[i], eller ett tegn/kommando."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 0, i
        while j < len(s):
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
                if depth == 0:
                    return s[i + 1:j], j + 1
            j += 1
        raise ValueError("ubalanserte klammer: " + s[i:i + 40])
    if s[i] == "\\":
        m = re.match(r"\\[A-Za-z]+", s[i:])
        if m:
            return m.group(0), i + len(m.group(0))
    return s[i], i + 1


def sup(t, html):
    if html:
        return f"{LT}sup{GT}{t}{LT}/sup{GT}"
    out = t.translate(SUP)
    return out if all(c in "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺⁼⁽⁾ⁿ" for c in out) else "^(" + t + ")"


def sub(t, html):
    if html:
        return f"{LT}sub{GT}{t.replace(', ', ',').replace(',', chr(0xe002))}{LT}/sub{GT}"
    if t == "⊥":
        return "⊥"
    t = t.replace(" ", "")
    if all(c in SUB_MAP for c in t.replace(",", "")):
        return "".join(SUB_MAP.get(c, c) for c in t)
    return "_" + t


def frac(a, b):
    table = {("1", "2"): "½", ("1", "4"): "¼", ("3", "4"): "¾", ("1", "3"): "⅓", ("2", "3"): "⅔",
             ("4", "3"): "4/3", ("1", "12"): "(1/12)", ("3", "5"): "3/5"}
    if (a, b) in table:
        return table[(a, b)]
    wrap = lambda x: x if re.fullmatch(r"[\w.,·²³]+", x) else "(" + x + ")"
    return wrap(a) + "/" + wrap(b)


def math(s, html):
    """Konverter matte-innhold (uten $) til tekst eller HTML."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[i:])
            name = m.group(1)
            i += len(m.group(0))
            if name == "enh":
                arg, i = braced(s, i)
                out.append(" " + math(arg, html).replace(" ", THIN))
            elif name in ("frac", "tfrac", "dfrac"):
                a, i = braced(s, i)
                b, i = braced(s, i)
                out.append(frac(math(a, html), math(b, html)))
            elif name in ("text", "mathrm", "mathit", "textbf", "mathbf", "operatorname"):
                arg, i = braced(s, i)
                out.append(prose(arg, html) if name == "text" else math(arg, html))
            elif name == "vec":
                arg, i = braced(s, i)
                v = math(arg, html)
                out.append(f'{LT}span class{EQ}"vec"{GT}{v}{LT}/span{GT}' if html else v)
            elif name == "bar":
                arg, i = braced(s, i)
                v = math(arg, html)
                out.append(v + "\u0304")
            elif name == "sqrt":
                arg, i = braced(s, i)
                v = math(arg, html)
                out.append("√" + (v if re.fullmatch(r"[\w.,]+", v) else "(" + v + ")"))
            elif name in GREEK:
                out.append(GREEK[name])
            elif name in (",", ";", ":", " "):
                out.append(THIN if name == "," else " ")
            elif name in ("quad", "qquad"):
                out.append("  ")
            elif name == "%":
                out.append("%")
            elif name in ("left", "right", "big", "Big", "displaystyle", "limits", "!"):
                pass
            elif name in ("{", "}"):
                out.append(name)
            else:
                raise ValueError("ukjent kommando i matte: \\" + name + " i: " + s)
        elif c in "^_":
            arg, i = braced(s, i + 1)
            v = math(arg, html)
            out.append(sup(v, html) if c == "^" else sub(v, html))
        elif c == "-":
            out.append("−")
            i += 1
        elif c in "{}":
            i += 1
        elif c in " \n\t":
            i += 1          # mellomrom i matte er uten betydning (som i LaTeX)
        else:
            out.append(c)
            i += 1
    res = "".join(out)
    res = re.sub(r"\s*·\s*", "·", res)
    res = re.sub(r"\s*([=+≤≥≈⇒×<>])\s*", r" \1 ", res)
    res = re.sub(r"(?<=[\w)\]°⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ" + GT + r"])\s*−\s*", " − ", res)
    res = re.sub(r",(?=[^\d\s\u2080-\u209c\u1d62-\u1d65" + LT + GT + "])", ", ", res)
    res = re.sub(r";(?=\S)", "; ", res)
    res = re.sub(r" {2,}", " ", res)
    return res


def prose(s, html):
    """Konverter løpende tekst med innebygd matte."""
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = s.replace("\\stj", "").replace("\\sluttoppgaver", "").replace("~", "\u00a0").replace("---", "—").replace("--", "–")
    s = re.sub(r"\\merknad\{([^{}]*)\}", r"\\emph{\1}", s)
    s = re.sub(r"\s*\n\s*", " ", s)
    parts = re.split(r"(\\\[.*?\\\]|\$.*?\$)", s)
    out = []
    for p in parts:
        if p.startswith("\\["):
            br = "<br>" if html else "\n"
            out.append(br + re.sub(r"\s+,", ",", math(p[2:-2].strip(), html).strip()) + br)
        elif p.startswith("$"):
            out.append(math(p[1:-1], html))
        else:
            t = p
            t = re.sub(r"\\(textbf|emph|textit)\{([^{}]*)\}",
                       (lambda m: f"<b>{m.group(2)}</b>" if html and m.group(1) == "textbf" else
                        (f"<i>{m.group(2)}</i>" if html else m.group(2))), t)
            t = t.replace("\\%", "%").replace("\\ ", " ").replace("\\,", THIN)
            t = re.sub(r"\\([A-Za-z]+)", lambda m: GREEK.get(m.group(1), m.group(0)), t)
            out.append(t)
    res = "".join(out)
    if html:
        res = res.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace(LT, "<").replace(GT, ">").replace(EQ, "=")
    else:
        res = res.replace(LT, "<").replace(GT, ">").replace(EQ, "=")
    res = res.replace(chr(0xe002), ",")
    res = re.sub(r"[ \u00a0]{2,}", " ", res).strip()
    res = re.sub(r"\n\s*", "\n", res)
    if "\\" in res or "$" in res or "{" in res or "}" in res or LT in res or GT in res:
        raise ValueError("rester av LaTeX: " + res)
    return res


def parse_forside(tex):
    block = re.search(r"\\forside\{%\n(.*?)\}\n", tex, re.S).group(1)
    rows = []
    for line in block.strip().splitlines():
        cells = [c.strip() for c in line.rstrip("\\").split("&")]
        nr, tema, uker, vekt, kilde = cells
        m = re.match(r"(.*?)\s*(\(\*\))?\s*\(([^()]*)\)$", tema)
        title, star, topic = m.group(1), bool(m.group(2)), m.group(3)
        ukeliste = []
        for a, b in re.findall(r"(\d)(?:--(\d))?", uker):
            ukeliste += list(range(int(a), int(b or a) + 1))
        rows.append({"nr": int(nr), "tittel": prose(title, False), "tema": prose(topic, False), "uker": sorted(set(ukeliste)),
                     "stjerneTittel": star, "vekt": int(re.match(r"\d+", vekt).group(0)),
                     "kilde": prose(kilde, False)})
    return rows


def strip_figures(body):
    body = re.sub(r"\\begin\{center\}.*?\\end\{center\}", "\n", body, flags=re.S)
    return body


def page_texts(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True,
                                                         text=True).stdout).group(1))
    pages = []
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", str(pdf), "-"],
                           capture_output=True, text=True).stdout
        pages.append(t)
    return pages


def find_page(pages, pattern, start=1):
    for i, t in enumerate(pages, 1):
        if i >= start and re.search(pattern, t, re.M):
            return i
    return None


def parse_kortsvar(tex):
    block = re.search(r"\\begin\{kortsvar\}(.*?)\\end\{kortsvar\}", tex, re.S).group(1)
    res = {}
    for line in block.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        nr, rest = line.split("&", 1)
        rest = rest.strip()
        if rest.endswith("\\\\"):
            rest = rest[:-2]
        pieces = re.split(r"(?:^|\\quad)\s*([a-e])\)(?:~|\s)*", rest)
        ans = {}
        for k in range(1, len(pieces) - 1, 2):
            ans[pieces[k]] = pieces[k + 1].strip()
        res[int(nr)] = ans
    return res


# Hva hvert sett er laget som variant av (vises i appen og README, ikke i oppgavesettet).
FOKUS = {
    1: ("Speiler eksamen 2025",
        "Oppgave 1–7 er varianter av oppgave 1–7 på eksamen høst 2025, i samme rekkefølge. "
        "Oppgave 8 bygger på ukeoppgavene."),
    2: ("Speiler eksamen 2024",
        "Oppgave 1–6 er varianter av oppgave 1–6 på eksamen høst 2024, i samme rekkefølge. "
        "Oppgave 7–8 bygger på ukeoppgavene."),
    3: ("Varianter av ukeoppgavene",
        "Alle oppgavene er varianter av ukeoppgavene fra uke 1–7."),
    4: ("Eksamen 2025, ny runde",
        "Nye varianter av oppgave 1–7 på eksamen høst 2025 (oppgave 5 sammen med uke 6, oppg. 15), "
        "pluss en rotasjonsoppgave fra uke 6."),
    5: ("Eksamen 2024, ny runde",
        "Nye varianter av oppgave 1, 2, 3, 5 og 6 på eksamen høst 2024, pluss ukeoppgaver og "
        "eksamen 2025, oppgave 6."),
}


def main():
    data = {"kurs": "ING2321 Fysikk for navigatører 1", "uker": UKER, "eksamener": []}
    for n in range(1, 6):
        tex = (SRC / f"eksamen{n}.tex").read_text(encoding="utf8")
        rows = parse_forside(tex)
        tasks_part = tex.split("\\iflosning")[0]
        tasks_part = tasks_part.split("\\begin{center}\\textit{Slutt")[0]
        chunks = re.split(r"\\oppgave\*?\{", tasks_part)[1:]
        ks = parse_kortsvar(tex)
        pdf = PDFDIR / f"Proveeksamen_{n}.pdf"
        pdf_lf = PDFDIR / f"Proveeksamen_{n}_med_losningsforslag.pdf"
        pt, plf = page_texts(pdf), page_texts(pdf_lf)
        lf_start = find_page(plf, r"^\s*Oppgave\s+1\s+.*[–-]\s*Fasit\s*$")
        exam = {"nr": n, "pdf": pdf.name, "pdfLf": pdf_lf.name, "sider": len(pt), "siderLf": len(plf),
                "lfStartSide": lf_start, "fokusKort": FOKUS[n][0], "fokus": FOKUS[n][1], "oppgaver": []}
        assert len(chunks) == 8 == len(rows), (n, len(chunks))
        for k, (chunk, row) in enumerate(zip(chunks, rows), 1):
            title = chunk.split("}", 1)[0]
            body = chunk.split("}", 2)[2]
            has_fig = "\\begin{tikzpicture}" in body
            body = strip_figures(body)
            # Deloppgavene kan komme i flere blokker med fortellende tekst imellom.
            blokker = list(re.finditer(r"\\begin\{deloppg\}(?:\[resume\])?(.*?)\\end\{deloppg\}", body, re.S))
            intro = body[:blokker[0].start()]
            items, for_tekst = [], []
            for b, m in enumerate(blokker):
                mellom = "" if b == 0 else body[blokker[b - 1].end():m.start()]
                for j, it in enumerate(re.split(r"\\item\b", m.group(1))[1:]):
                    items.append(it)
                    for_tekst.append(mellom if j == 0 else "")
            etter = body[blokker[-1].end():]
            assert not prose(etter, False), (n, k, etter)
            deler = []
            for j, it in enumerate(items):
                letter = "abcde"[j]
                deler.append({
                    "bokstav": letter,
                    "stjerne": "\\stj" in it,
                    "for": prose(for_tekst[j], False),
                    "forHtml": prose(for_tekst[j], True),
                    "tekst": prose(it, False),
                    "html": prose(it, True),
                    "fasit": prose(ks[k][letter], False),
                    "fasitHtml": prose(ks[k][letter], True),
                })
            assert len(deler) == len(ks[k]), (n, k, len(deler), ks[k].keys())
            side = find_page(pt, rf"^\s*Oppgave\s+{k}\s{{2,}}")
            side_lf = find_page(plf, rf"^\s*Oppgave\s+{k}\s+.*[–-]\s*Fasit\s*$", start=lf_start or 1)
            clean_title = prose(re.sub(r"\s*\(\*\)\s*$", "", title), False)
            exam["oppgaver"].append({
                "nr": k, "tittel": clean_title, "tema": row["tema"], "uker": row["uker"],
                "vekt": row["vekt"], "kilde": row["kilde"], "figur": has_fig,
                "stjerne": row["stjerneTittel"] or "(*)" in title or any(d["stjerne"] for d in deler),
                "helStjerne": row["stjerneTittel"] or "(*)" in title,
                "intro": prose(intro, False), "introHtml": prose(intro, True),
                "side": side, "sideLf": side_lf, "deler": deler,
            })
        # Kildemerket i forsiderad og løsningsforslag må stemme overens.
        lf_kilder = re.findall(r"\\lfoppgave\{(\d+)\}\{[^}]*\}\n\\kilde\{([^}]*)\}", tex)
        assert [int(a) for a, _ in lf_kilder] == list(range(1, 9)), (n, lf_kilder)
        for (_, kl), row in zip(lf_kilder, rows):
            assert prose(kl, False) == row["kilde"], (n, kl, row["kilde"])
        data["eksamener"].append(exam)
    OUT.mkdir(parents=True, exist_ok=True)
    js = json.dumps(data, ensure_ascii=False, indent=1)
    (OUT / "eksamener.json").write_text(js, encoding="utf8")
    (OUT / "eksamener.js").write_text("// Generert fra LaTeX-kildene med verktoy/build_data.py\nwindow.EKSAMENER = "
                                      + js + ";\n", encoding="utf8")
    # oppsummering
    for e in data["eksamener"]:
        print(f"E{e['nr']}: sider {e['sider']}/{e['siderLf']} (LF fra s. {e['lfStartSide']})")
        for o in e["oppgaver"]:
            print(f"   {o['nr']} {o['tittel']:<28} uker {o['uker']} {o['vekt']}% s.{o['side']}/{o['sideLf']} "
                  f"{'*' if o['stjerne'] else ' '} fig={o['figur']} deler={len(o['deler'])}")


if __name__ == "__main__":
    main()
