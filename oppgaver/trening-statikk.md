# Treningsoppgaver: Statikk og likevekt

[← Oversikt](../README.md) · [Krefter på skråplan](trening-krefter.md) · [Hydrodynamikk](trening-hydro.md) · [Rotasjonsdynamikk](trening-rotasjon.md)

Likevekt for stive legemer: fritt-legeme-diagram, kraft- og momentlikevekt, opplagerkrefter, wirer og velting.

Prøv selv først. Åpne «Hint» hvis du står fast, og «Løsning» når du vil sjekke.

## Formler

- Likevekt: ΣF<sub>x</sub> = 0,   ΣF<sub>y</sub> = 0,   Στ = 0 om hvilket som helst punkt
- Dreiemoment: τ = F · a, der a er armen (vinkelrett avstand fra punktet til kraftens virkningslinje)
- τ = r F sin β, der β er vinkelen mellom r og F
- Kraftpar: τ = F · a
- Mekanisk spenning: σ = F<sub>N</sub> / A
- Fast lager: to ukjente (A<sub>x</sub>, A<sub>y</sub>). Rullelager og glatt flate: én, vinkelrett på flaten. Wire og tau: langs tauet.

## Slik går du fram

1. Tegn et fritt-legeme-diagram med alle laster, egenvekten i tyngdepunktet og alle opplagerkrefter.
2. Ta moment om punktet der flest ukjente krefter angriper. Da forsvinner de fra likningen.
3. Bruk ΣF<sub>x</sub> = 0 og ΣF<sub>y</sub> = 0 for resten.
4. Kontroller med moment om et annet punkt.
5. Et negativt svar betyr at kraften peker motsatt vei av det du antok.

---

<a name="oppgave-1"></a>

## Oppgave 1: Landgang på to opplegg

*Grunnleggende*

En landgang er 6,0 m lang og hviler på et fast lager A i den ene enden og et rullelager B i den andre. Den veier 1,2 kN med tyngdepunktet på midten. To personer står 1,5 m og 4,5 m fra A og belaster med 2,0 kN og 3,0 kN.

![Bjelke på et fast lager og et rullelager med to punktlaster og egenvekt](../docs/trening/fig/s1.svg)

**a)** Tegn et fritt-legeme-diagram. Finn kraften fra lageret B ved å ta moment om A.

<details><summary>Hint</summary>

Velg momentpunktet der en ukjent kraft angriper. Da forsvinner den fra likningen.

</details>

<details><summary>Løsning</summary>

Kreftene er de to lastene, egenvekten i midten og lagerkreftene A og B (begge loddrett, fordi ingen laster er horisontale).

Moment om A: A har ingen arm og forsvinner fra likningen. Med klokka positivt:

&emsp;Στ<sub>A</sub> = 2,0 · 1,5 + 1,2 · 3,0 + 3,0 · 4,5 − B · 6,0 = 0

&emsp;B = (3,00 + 3,60 + 13,5) kN·m / 6,0 m = 3,35 kN

**Svar:** B = 3,35 kN

</details>

**b)** Finn kraften fra lageret A.

<details><summary>Løsning</summary>

&emsp;ΣF<sub>y</sub> = A + B − 2,0 − 1,2 − 3,0 = 0 ⇒ A = 6,2 kN − 3,35 kN = 2,85 kN

ΣF<sub>x</sub> = 0 gir A<sub>x</sub> = 0, siden ingen krefter virker horisontalt.

**Svar:** A = 2,85 kN (loddrett opp)

</details>

**c)** Kontroller svaret ved å ta moment om B.

<details><summary>Løsning</summary>

&emsp;Στ<sub>B</sub> = A · 6,0 − 2,0 · 4,5 − 1,2 · 3,0 − 3,0 · 1,5 = 0

&emsp;A = (9,00 + 3,60 + 4,50) kN·m / 6,0 m = 2,85 kN

Samme svar. En slik kontroll tar ett minutt og fanger opp de fleste fortegnsfeil.

**Svar:** A = 2,85 kN (stemmer)

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-2"></a>

## Oppgave 2: Planke over kaikanten

*Middels*

En planke er 5,0 m lang og veier 600 N, med tyngdepunktet på midten. Den ligger løst på to klosser: A helt i enden og B 3,0 m fra A, slik at 2,0 m stikker ut over kaikanten. En person på 800 N går utover planken.

![Planke på to klosser som stikker ut over kaikanten](../docs/trening/fig/s2.svg)

**a)** Personen står 3,2 m fra A. Finn kreftene fra klossene A og B.

<details><summary>Løsning</summary>

&emsp;Στ<sub>A</sub> = B · 3,0 − 600 N · 2,5 − 800 N · 3,2 = 0

&emsp;B = (1500 + 2560) N·m / 3,0 m = 1350 N

&emsp;ΣF<sub>y</sub> = 0 ⇒ A = 1400 N − 1350 N = 47 N

A er bare så vidt positiv: planken er nær ved å vippe.

**Svar:** A = 47 N, B = 1350 N

</details>

**b)** Hvor langt ut kan personen gå før planken vipper?

<details><summary>Hint</summary>

Rett før planken vipper, er kraften fra A lik null.

</details>

<details><summary>Løsning</summary>

Når planken akkurat vipper, løfter den seg fra A, og A = 0. Ta moment om B:

&emsp;800 N · (x − 3,0) = 600 N · (3,0 − 2,5)

&emsp;x − 3,0 = 300 N·m / 800 N = 0,375 m ⇒ x = 3,375 m

**Svar:** 3,375 m fra A, altså 0,375 m utenfor B

</details>

**c)** **(\*)** Planken boltes fast i A. Personen står helt ytterst. Hvor stor kraft må bolten ta opp, og i hvilken retning?

<details><summary>Løsning</summary>

&emsp;Στ<sub>A</sub> = B · 3,0 − 600 N · 2,5 − 800 N · 5,0 = 0 ⇒ B = 1830 N

&emsp;ΣF<sub>y</sub> = 0 ⇒ A = 1400 N − 1830 N = −433 N

Negativt fortegn betyr at kraften peker motsatt av det vi antok. Bolten må trekke planken ned.

**Svar:** A = 433 N, rettet nedover (bolten holder planken nede)

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-3"></a>

## Oppgave 3: Lastebom med wire

*Middels*

En horisontal lastebom er 4,0 m lang og hengslet i skottet i A. En wire går fra tuppen av bommen til skottet 3,0 m over A. Bommen veier 500 N med tyngdepunktet på midten, og en last på 2,0 kN henger i tuppen.

![Lastebom hengslet i et skott med en wire fra tuppen opp til skottet](../docs/trening/fig/s3.svg)

**a)** Hvor stor vinkel danner wiren med bommen?

<details><summary>Løsning</summary>

&emsp;tan v = 3,0 / 4,0 ⇒ v = 36,9°   (sin v = 0,60, cos v = 0,80)

**Svar:** v = 36,9°

</details>

**b)** Finn snorkraften S i wiren.

<details><summary>Hint</summary>

Bare den delen av S som står vinkelrett på bommen gir moment om A.

</details>

<details><summary>Løsning</summary>

Ta moment om A, så forsvinner den ukjente hengselkraften. Armen til S er L sin v (avstanden fra A til virkningslinjen):

&emsp;S sin v · 4,0 = 500 N · 2,0 + 2000 N · 4,0

&emsp;S = 9000 N·m / (0,60 · 4,0 m) = 3750 N

**Svar:** S = 3750 N

</details>

**c)** Finn kraften fra hengselet på bommen: komponentene, størrelsen og retningen.

<details><summary>Løsning</summary>

&emsp;ΣF<sub>x</sub> = A<sub>x</sub> − S cos v = 0 ⇒ A<sub>x</sub> = 3750 N · 0,80 = 3000 N

&emsp;ΣF<sub>y</sub> = A<sub>y</sub> + S sin v − 500 N − 2000 N = 0 ⇒ A<sub>y</sub> = 2500 N − 2250 N = 250 N

&emsp;A = √(A<sub>x</sub>² + A<sub>y</sub>²) = 3010 N,   4,8° over horisontalen

Wiren drar bommen inn mot skottet, så skottet må presse bommen ut. Det meste av lasten bæres av wiren.

**Svar:** A<sub>x</sub> = 3000 N (ut fra skottet), A<sub>y</sub> = 250 N (opp), A = 3010 N

</details>

**d)** **(\*)** Wiren har diameter 8,0 mm. Hvor stor er den mekaniske spenningen i wiren?

<details><summary>Løsning</summary>

&emsp;A<sub>wire</sub> = π r² = π · (4,0·10⁻³ m)² = 5,03·10⁻⁵ m²

&emsp;σ = F<sub>N</sub> / A = 3750 N / 5,03·10⁻⁵ m² = 7,46·10⁷ Pa = 74,6 MPa

**Svar:** σ = 74,6 MPa

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-4"></a>

## Oppgave 4: Stige mot et skott

*Stjernenivå (\*)*

En stige er 5,0 m lang og har masse 15 kg med tyngdepunktet på midten. Den lener mot et glatt skott (ingen friksjon der) og danner 65° med dekket. Mellom foten og dekket er μ<sub>s</sub> = 0,40. En person på 80 kg står 3,0 m oppe langs stigen.

![Stige som lener mot et skott](../docs/trening/fig/s4.svg)

**a)** Hvilke krefter virker på stigen? Tegn dem.

<details><summary>Løsning</summary>

Ved skottet er det ingen friksjon, så kraften der er bare en normalkraft N<sub>s</sub>, vannrett ut fra skottet.

Ved foten virker normalkraften N<sub>d</sub> loddrett opp og friksjonen R langs dekket, inn mot skottet (stigen vil skli ut).

Tyngden til stigen virker på midten, og tyngden til personen der personen står.

**Svar:** Toppen: N<sub>s</sub> vannrett ut fra skottet. Foten: N<sub>d</sub> loddrett opp og friksjonen R vannrett mot skottet. I tillegg tyngdene.

</details>

**b)** Finn normalkraften fra dekket og fra skottet.

<details><summary>Hint</summary>

Moment om foten fjerner både N<sub>d</sub> og friksjonen.

</details>

<details><summary>Løsning</summary>

&emsp;ΣF<sub>y</sub> = N<sub>d</sub> − (m<sub>s</sub> + m<sub>p</sub>) g = 0 ⇒ N<sub>d</sub> = 95 kg · 9,81 m/s² = 932 N

Ta moment om foten. Armen til en loddrett kraft er den vannrette avstanden, og armen til N<sub>s</sub> er høyden til toppen:

&emsp;N<sub>s</sub> · L sin 65° = m<sub>s</sub> g · (L/2) cos 65° + m<sub>p</sub> g · d cos 65°

&emsp;N<sub>s</sub> · 4,53 m = 155 N·m + 995 N·m ⇒ N<sub>s</sub> = 254 N

**Svar:** N<sub>d</sub> = 932 N, N<sub>s</sub> = 254 N

</details>

**c)** Hvor stor friksjon trengs i foten? Blir stigen stående?

<details><summary>Løsning</summary>

&emsp;ΣF<sub>x</sub> = R − N<sub>s</sub> = 0 ⇒ R = 254 N

&emsp;R<sub>max</sub> = μ<sub>s</sub> N<sub>d</sub> = 0,40 · 932 N = 373 N

Friksjonen som trengs, er mindre enn den største mulige, så stigen står.

**Svar:** R = 254 N, og maks friksjon er 373 N: stigen står

</details>

**d)** **(\*)** Hvor langt opp langs stigen kan personen gå før stigen sklir?

<details><summary>Løsning</summary>

Stigen sklir når friksjonen som trengs, blir μ<sub>s</sub> N<sub>d</sub>. Da er N<sub>s</sub> = R<sub>max</sub>:

&emsp;R<sub>max</sub> · L sin 65° = m<sub>s</sub> g (L/2) cos 65° + m<sub>p</sub> g d cos 65°

&emsp;d = (1689 − 155,5) N·m / 331,7 N = 4,62 m

Jo høyere personen står, jo større blir N<sub>s</sub>, og jo mer friksjon trengs i foten.

**Svar:** d = 4,62 m (av 5,0 m)

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-5"></a>

## Oppgave 5: Container i vind: glir eller velter?

*Middels*

En container har masse 2,5 tonn, er 2,4 m bred og 2,6 m høy, med tyngdepunktet i midten. Den står usikret på dekk med μ<sub>s</sub> = 0,50. Vinden gir en vannrett kraft F som vi tenker oss angriper 1,3 m over dekket.

![Container med vindkraft fra siden](../docs/trening/fig/s5.svg)

**a)** Hvor stor må vindkraften være før containeren begynner å gli?

<details><summary>Løsning</summary>

&emsp;N = m g = 24,5 kN

&emsp;F = μ<sub>s</sub> N = 0,50 · 24,5 kN = 12,3 kN

**Svar:** F = 12,3 kN

</details>

**b)** Containeren står mot en stoppekloss og kan ikke gli. Hvor stor vindkraft trengs for å velte den om kanten K?

<details><summary>Hint</summary>

Armen til tyngden er den vannrette avstanden fra K til tyngdepunktet: halve bredden.

</details>

<details><summary>Løsning</summary>

Når containeren akkurat vipper, hviler hele tyngden på kanten K. Ta moment om K:

&emsp;F · 1,3 m = m g · 1,2 m

&emsp;F = 24,5 kN · 1,2 / 1,3 = 22,6 kN

**Svar:** F = 22,6 kN

</details>

**c)** **(\*)** Hva skjer først uten stoppekloss? Hvor høyt over dekket må vindkraften angripe for at containeren skal velte før den glir?

<details><summary>Løsning</summary>

Gliding krever 12,3 kN, velting 22,6 kN. Containeren glir først.

Velting kommer før gliding hvis vippekraften er minst:

&emsp;m g · (b/2) / h<sub>F</sub> &lt; μ<sub>s</sub> m g ⇒ h<sub>F</sub> &gt; b / (2 μ<sub>s</sub>)

&emsp;h<sub>F</sub> &gt; 2,4 m / (2 · 0,50) = 2,4 m

Massen faller bort. Høye, smale kolli velter lettere enn de glir.

**Svar:** Den glir først (12,3 kN &lt; 22,6 kN). Den velter først hvis kraften angriper over 2,4 m

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-6"></a>

## Oppgave 6: Bjelke med en skrå kraft

*Middels*

En bjelke er 4,0 m lang med et fast lager i A og et rullelager i B. Den belastes med F<sub>1</sub> = 3,0 kN loddrett 1,0 m fra A, og med F<sub>2</sub> = 2,0 kN 3,0 m fra A. F<sub>2</sub> danner 60° med bjelken, som figuren viser. Se bort fra vekten til bjelken.

![Bjelke med en loddrett og en skrå kraft](../docs/trening/fig/s6.svg)

**a)** Dekomponer F<sub>2</sub> i en vannrett og en loddrett komponent.

<details><summary>Løsning</summary>

&emsp;F<sub>2x</sub> = F<sub>2</sub> cos 60° = 2,0 kN · 0,50 = 1,00 kN

&emsp;F<sub>2y</sub> = F<sub>2</sub> sin 60° = 2,0 kN · 0,866 = 1,73 kN

**Svar:** F<sub>2x</sub> = 1,00 kN (mot høyre), F<sub>2y</sub> = 1,73 kN (ned)

</details>

**b)** Finn kraften fra rullelageret B.

<details><summary>Hint</summary>

Bare den loddrette komponenten av F<sub>2</sub> gir moment om A.

</details>

<details><summary>Løsning</summary>

Et rullelager kan bare gi en kraft vinkelrett på underlaget, altså loddrett. Ta moment om A. F<sub>2x</sub> går gjennom bjelkeaksen og gir ikke moment:

&emsp;B · 4,0 = 3,0 · 1,0 + 1,73 · 3,0 ⇒ B = 8,20 kN·m / 4,0 m = 2,05 kN

**Svar:** B = 2,05 kN (opp)

</details>

**c)** Finn kraften fra det faste lageret A: komponentene, størrelsen og retningen.

<details><summary>Løsning</summary>

&emsp;ΣF<sub>x</sub> = F<sub>2x</sub> − A<sub>x</sub> = 0 ⇒ A<sub>x</sub> = 1,00 kN (mot venstre)

&emsp;ΣF<sub>y</sub> = A<sub>y</sub> + B − F<sub>1</sub> − F<sub>2y</sub> = 0 ⇒ A<sub>y</sub> = 4,73 − 2,05 = 2,68 kN

&emsp;A = √(A<sub>x</sub>² + A<sub>y</sub>²) = 2,86 kN,   arctan(A<sub>y</sub> / A<sub>x</sub>) = 69,6°

Hele den vannrette lasten må tas av det faste lageret, fordi rullelageret ikke kan ta vannrette krefter.

**Svar:** A<sub>x</sub> = 1,00 kN mot venstre, A<sub>y</sub> = 2,68 kN opp, A = 2,86 kN (69,6° over horisontalen)

</details>

[Til toppen ↑](#top)

---

*Øvingsoppgaver for egentrening.*
