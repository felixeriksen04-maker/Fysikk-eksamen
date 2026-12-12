#!/usr/bin/env python3
"""Lager README.md og oppgaver/eksamen-N.md fra docs/data/eksamener.json.

Bruk (fra roten av repoet):
    python3 verktoy/lag_sider.py

Sidene skal være lette å navigere på GitHub: oversiktstabeller med lenker,
én side per eksamen med fasit i sammenleggbare bokser, og en indeks etter tema.
"""
import json
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROT / "docs/data/eksamener.json").read_text(encoding="utf8"))
_TR = ROT / "docs/data/trening.json"
TRENING = json.loads(_TR.read_text(encoding="utf8")) if _TR.exists() else None
REPO_SIDER = "https://felixeriksen04-maker.github.io/Fysikk-eksamen/"

KONSTANTER = ("oppgis i oppgaveteksten, som på eksamen 2024 og 2025 (g = 9.81 m/s², ρ<sub>sjø</sub> = 1030 kg/m³, "
              "ρ<sub>ferskvann</sub> = 1000 kg/m³, p<sub>0</sub> = 101.3 kPa, 1 knop = 0.514 m/s)")
STJ = "**(\\*)**"


def md(html):
    """HTML-feltene fra build_data.py → trygg GitHub-markdown (tagger beholdes, tekst escapes)."""
    html = re.sub(r'<span class="vec">(.*?)</span>', lambda m: "$\\overrightarrow{" + m.group(1) + "}$", html)
    deler = re.split(r"(<[^>]+>|\$\\overrightarrow\{[^}]*\}\$)", html)
    ut = []
    for d in deler:
        if d.startswith("<") or d.startswith("$"):
            ut.append(d)
        else:
            ut.append(re.sub(r"([\\`*_\[\]|~$])", r"\\\1", d))
    return "".join(ut)


def stor(t):
    return t[:1].upper() + t[1:]


def pdf(e, lf=False):
    return f"docs/pdf/{e['pdfLf'] if lf else e['pdf']}"


def eksamen_side(e):
    n = e["nr"]
    antall = len(DATA["eksamener"])
    nav = ["[← Oversikt](../README.md)",
           f"[Oppgavesett (PDF)](../{pdf(e)})",
           f"[Løsningsforslag (PDF)](../{pdf(e, True)})"]
    if n > 1:
        nav.append(f"[← Prøveeksamen {n - 1}](eksamen-{n - 1}.md)")
    if n < antall:
        nav.append(f"[Prøveeksamen {n + 1} →](eksamen-{n + 1}.md)")
    l = ['<a name="topp"></a>', "", f"# Prøveeksamen {n}", "", " · ".join(nav), "",
         f"**Tid:** 5 timer · **Hjelpemidler:** godkjent kalkulator og utdelt formelsamling  ",
         f"**Konstanter:** {KONSTANTER}", "",
         f"> Deloppgaver merket {STJ} er på nivå med stjerneoppgavene i ukeoppgavene. I PDF-en vises merket bare i "
         "versjonen med løsningsforslag, slik som på en ekte eksamen. "
         "Prøv selv først, åpne så «Fasit» under deloppgaven, og se løsningsforslaget for hele utregningen.",
         "", f"**{e['fokusKort']}.** {e['fokus']}",
         "", "| Nr | Oppgave | Tema | Uke | Vekt | Variant av |", "|---:|---|---|---|---:|---|"]
    for o in e["oppgaver"]:
        stj = f" {STJ}" if o["stjerne"] else ""
        l.append(f"| {o['nr']} | [{o['tittel']}](#oppgave-{o['nr']}){stj} | {stor(o['tema'])} | "
                 f"{', '.join(map(str, o['uker']))} | {o['vekt']} % | {o['kilde']} |")
    l += ["", "---", ""]
    for o in e["oppgaver"]:
        meta = f"*{stor(o['tema'])} · uke {', '.join(map(str, o['uker']))} · vekt {o['vekt']} %*"
        if o["stjerne"]:
            meta += f" · {STJ} " + ("hele oppgaven" if o["helStjerne"] else "noen deloppgaver")
        meta += f"  \n**Variant av** {o['kilde']}"
        l += [f'<a name="oppgave-{o["nr"]}"></a>', "", f"## Oppgave {o['nr']} – {o['tittel']}", "", meta, "",
              md(o["introHtml"]), ""]
        if o["figur"]:
            l += [f"> **Figur:** se [oppgavesettet (PDF)](../{pdf(e)}), side {o['side']}.", ""]
        for p in o["deler"]:
            stj = f"{STJ} " if p["stjerne"] else ""
            if p.get("forHtml"):
                l += [md(p["forHtml"]), ""]
            l += [f"**{p['bokstav']})** {stj}{md(p['html'])}", "",
                  f"<details><summary>Fasit {p['bokstav']})</summary>", "", md(p["fasitHtml"]), "", "</details>", ""]
        l += [f"Hele utregningen står i [løsningsforslaget (PDF)](../{pdf(e, True)}), side {o['sideLf']}. "
              "[Til toppen ↑](#topp)", "", "---", ""]
    l += ["*Øvingssett for egentrening – ikke en offisiell eksamen.*", ""]
    return "\n".join(l)


def readme():
    ek = DATA["eksamener"]
    alle = [(e, o) for e in ek for o in e["oppgaver"]]
    l = ["# Prøveeksamener i fysikk – ING2321 Fysikk for navigatører 1", "",
         "Fem prøveeksamener med fasit og løsningsforslag, laget for å øve til eksamen. Hver oppgave er en variant "
         "av en bestemt oppgave fra eksamen høst 2025, eksamen høst 2024 eller ukeoppgavene: samme oppbygging og "
         "samme type spørsmål, men med nye tall og ny maritim sammenheng. Settene følger formen til eksamenene: "
         "vekt i prosent på hver oppgave, konstantene oppgitt i teksten og desimalpunktum. Hvert sett har "
         "8 hovedoppgaver med 3–4 deloppgaver og 5 timer. Deloppgaver merket "
         f"{STJ} er på nivå med stjerneoppgavene. I PDF-ene vises merket bare i versjonen med løsningsforslag.", "",
         "Hvilken oppgave hver oppgave er en variant av, står i tabellene under, i appen og først i hvert "
         "løsningsforslag. Oppgavesettene selv har ikke dette merket, slik at de ser ut som en vanlig eksamen.", "",
         "Løsningsforslaget har en del per oppgave («Oppgave N Tittel - Fasit») med nummererte ligninger, og en "
         "fasit i kortform til slutt.", "",
         "I tillegg er det 24 treningsoppgaver med hint og fullstendig løsning i krefter på skråplan, statikk, "
         "hydrodynamikk og rotasjonsdynamikk.", "",
         "> Øvingssett for egentrening – ikke en offisiell eksamen.", "",
         f"**Åpne appen:** {REPO_SIDER}", "",
         "**Gå til:** [Eksamenene](#s-eksamener) · [Treningsoppgaver](#s-trening) · [Oppgaver etter tema](#s-tema) · [Nettappen](#s-app) · "
         "[Slik kan du øve](#s-tips) · [Innhold](#s-innhold) · [Bygge selv](#s-bygge)", "",
         '<a name="s-eksamener"></a>', "", "## Eksamenene", "",
         "| Sett | Variant av | Oppgavesett | Med løsningsforslag | Les på GitHub | Oppgaver med (\\*) |",
         "|---|---|---|---|---|---|"]
    for e in ek:
        stj = ", ".join(str(o["nr"]) for o in e["oppgaver"] if o["stjerne"])
        l.append(f"| **Prøveeksamen {e['nr']}** | {e['fokusKort']} | [PDF ({e['sider']} s.)]({pdf(e)}) | "
                 f"[PDF ({e['siderLf']} s.)]({pdf(e, True)}) | [Eksamen {e['nr']}](oppgaver/eksamen-{e['nr']}.md) | {stj} |")
    l += ["", "Klikk på et sett under for å se oppgavene i det.", ""]
    for e in ek:
        l += [f"<details><summary><b>Prøveeksamen {e['nr']}</b> – {e['fokusKort'].lower()}</summary>", "",
              e["fokus"], "",
              "| Nr | Oppgave | Tema | Uke | Vekt | Variant av |", "|---:|---|---|---|---:|---|"]
        for o in e["oppgaver"]:
            stj = f" {STJ}" if o["stjerne"] else ""
            l.append(f"| {o['nr']} | [{o['tittel']}](oppgaver/eksamen-{e['nr']}.md#oppgave-{o['nr']}){stj} | "
                     f"{stor(o['tema'])} | {', '.join(map(str, o['uker']))} | {o['vekt']} % | {o['kilde']} |")
        l += ["", "</details>", ""]

    if TRENING:
        l += ['<a name="s-trening"></a>', "", "## Treningsoppgaver", "",
              "Seks oppgaver per tema, fra grunnleggende til stjernenivå. Hver deloppgave har hint, fasit og "
              "løsningsforslag steg for steg. I appen åpner du dem under **Treningsoppgaver**.", "",
              "| Tema | Hva du øver på | Les på GitHub | I appen |", "|---|---|---|---|"]
        for t in TRENING["temaer"]:
            l.append(f"| **{t['tittel']}** | {t['kort']} | [{len(t['oppgaver'])} oppgaver](oppgaver/trening-{t['id']}.md) | "
                     f"[Åpne]({REPO_SIDER}#/trening/{t['id']}) |")
        l += ["", "Oppgave 2 i *Krefter på skråplan* er bygd opp som oppgave 4 på eksamen høsten 2025.", ""]

    l += ['<a name="s-tema"></a>', "", "## Oppgaver etter tema", "",
          "Hver uke i kurset med oppgavene som bygger på den. En oppgave kan høre til flere uker.", ""]
    for k, navn in DATA["uker"].items():
        uke = int(k)
        treff = [(e, o) for e, o in alle if uke in o["uker"]]
        l += [f"<details><summary><b>Uke {uke} – {navn}</b> ({len(treff)} oppgaver)</summary>", ""]
        for e, o in treff:
            stj = f" {STJ}" if o["stjerne"] else ""
            l.append(f"- [Prøveeksamen {e['nr']}, oppgave {o['nr']}: {o['tittel']}]"
                     f"(oppgaver/eksamen-{e['nr']}.md#oppgave-{o['nr']}) – {o['tema']}, {o['vekt']} %{stj}")
        l += ["", "</details>", ""]

    l += ['<a name="s-app"></a>', "", "## Nettappen", "",
          "I `docs/` ligger en liten nettapp for å øve med settene. Den har:", "",
          "- eksamensklokke på 5 timer som teller videre selv om du lukker fanen",
          "- oversikt over oppgavene i hvert sett, og fasit du kan vise for én deloppgave om gangen",
          "- «Øv på tema»: alle oppgavene som bygger på én uke, på tvers av settene",
          "- «Treningsoppgaver»: 24 oppgaver med figur, hint, fasit og løsning steg for steg",
          f"- filter som viser bare oppgavene med {STJ}",
          "- «Marker som ferdig» og en fremdriftslinje (lagres bare i nettleseren din)",
          "- lenker rett til riktig side i PDF-ene, og piltastene ← → for å bla mellom oppgavene", "",
          "**Bruke den på din egen maskin:** Last ned repoet (grønn **Code**-knapp → **Download ZIP**), pakk ut "
          "og åpne `docs/index.html` i nettleseren. Den virker uten internett.", "",
          f"**Bruke den som nettside:** Appen ligger på {REPO_SIDER} (GitHub Pages fra grenen `main`). "
          "Etter en endring tar det et par minutter før nettsiden er oppdatert.", "",
          '<a name="s-tips"></a>', "", "## Slik kan du øve", "",
          "1. Begynn med Prøveeksamen 1 og 2. De følger eksamen 2025 og eksamen 2024 oppgave for oppgave, så du ser "
          "hvordan hver eksamensoppgave kan bli variert.",
          "2. Ta et helt sett på 5 timer med klokka i appen, med bare kalkulator og formelarket dere får utdelt.",
          "3. Rett med fasitsvarene, og les løsningsforslaget for oppgavene du bommet på.",
          "4. Ta Prøveeksamen 4 og 5 som en ny runde med de samme eksamensoppgavene, og Prøveeksamen 3 for ukeoppgavene.",
          "5. Bruk [treningsoppgavene](#s-trening) og [oppgaver etter tema](#s-tema) til å drille temaene du er usikker på. "
          f"Øv på oppgavene med {STJ} til slutt.", "",
          '<a name="s-innhold"></a>', "", "## Innhold i repoet", "",
          "```text",
          "README.md              denne oversikten",
          "oppgaver/              én side per eksamen og per treningstema, med fasit og løsning",
          "docs/index.html        nettappen (åpnes i nettleseren)",
          "docs/pdf/              oppgavesett og løsningsforslag som PDF",
          "docs/data/             oppgavene som data (eksamener.* og trening.*)",
          "docs/trening/fig/      figurene til treningsoppgavene (SVG)",
          "latex/                 LaTeX-kildene, byggeskript og fasitkontroll",
          "verktoy/               skript som lager data og sider fra LaTeX-kildene",
          "```", "",
          '<a name="s-bygge"></a>', "", "## Bygge selv", "",
          "Endrer du en oppgave i `latex/`, bygger du alt på nytt slik:", "",
          "```bash",
          "cd latex && ./build.sh && cd ..                         # PDF-ene (./build.sh 3 bygger bare eksamen 3)",
          "python3 verktoy/build_data.py latex docs/pdf docs/data   # data til nettappen",
          "python3 verktoy/lag_trening.py                           # treningsoppgaver, figurer og sidene deres",
          "python3 verktoy/lag_sider.py                             # README og oppgavesidene",
          "python3 latex/fasitkontroll.py                           # regner ut alle tallsvarene på nytt",
          "```", "",
          "Det krever TeX Live (pdflatex med pgfplots og tcolorbox), poppler-utils (`pdfinfo`, `pdftotext`) og Python 3.",
          ""]
    return "\n".join(l)


def main():
    (ROT / "oppgaver").mkdir(exist_ok=True)
    for e in DATA["eksamener"]:
        (ROT / f"oppgaver/eksamen-{e['nr']}.md").write_text(eksamen_side(e), encoding="utf8")
    (ROT / "README.md").write_text(readme(), encoding="utf8")
    print("Skrev README.md og", len(DATA["eksamener"]), "oppgavesider i oppgaver/")


if __name__ == "__main__":
    main()
