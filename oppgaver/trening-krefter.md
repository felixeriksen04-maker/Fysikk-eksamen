# Treningsoppgaver: Krefter på skråplan

[← Oversikt](../README.md) · [Statikk og likevekt](trening-statikk.md) · [Hydrodynamikk](trening-hydro.md) · [Rotasjonsdynamikk](trening-rotasjon.md)

Skråplan med friksjon, slik som oppgave 4 på eksamen høsten 2025: dekomponer tyngdekraften, finn normalkraft og friksjon, bruk Newtons lover langs planet og regn arbeid og energi.

Prøv selv først. Åpne «Hint» hvis du står fast, og «Løsning» når du vil sjekke.

## Formler

- G = m g,   G<sub>x</sub> = G sin θ (langs planet),   G<sub>y</sub> = G cos θ (normalt på planet)
- N = G<sub>y</sub> når ingen andre krefter virker normalt på planet
- R<sub>s</sub> ≤ μ<sub>s</sub> N (statisk),   R<sub>k</sub> = μ<sub>k</sub> N (kinetisk)
- ΣF<sub>y</sub> = 0 normalt på planet,   ΣF<sub>x</sub> = m a langs planet
- s = v<sub>0</sub> t + ½ a t²,   v = v<sub>0</sub> + a t,   v² = v<sub>0</sub>² + 2 a s
- W = F s,   E<sub>p</sub> = m g h,   E<sub>k</sub> = ½ m v²,   P = W / t
- En kasse glir av seg selv når tan θ &gt; μ<sub>s</sub>

## Slik går du fram

1. Tegn alle kreftene: G, N, friksjonen (mot bevegelsen, eller mot det kassen vil gjøre) og trekk- eller skyvkrefter.
2. Legg x-aksen langs planet og y-aksen normalt på det.
3. Dekomponer G og eventuelle skrå krefter i x- og y-komponenter.
4. Finn N fra ΣF<sub>y</sub> = 0, og deretter friksjonen.
5. Bruk ΣF<sub>x</sub> = 0 (i ro eller konstant fart) eller ΣF<sub>x</sub> = m a.

---

<a name="oppgave-1"></a>

## Oppgave 1: Kasse på lasterampe

*Grunnleggende*

En kasse med masse 80 kg står på en lasterampe som heller 25° med horisontalen. Statisk friksjonskoeffisient er μ<sub>s</sub> = 0,60, og kinetisk er μ<sub>k</sub> = 0,45.

![Kasse på en lasterampe som heller 25 grader](../docs/trening/fig/k1.svg)

**a)** Tegn kreftene som virker på kassen når den står i ro. Regn ut tyngdekraften G, og dekomponer den i G<sub>x</sub> langs rampa og G<sub>y</sub> normalt på rampa.

<details><summary>Hint</summary>

G<sub>x</sub> = G sin θ og G<sub>y</sub> = G cos θ, der θ er vinkelen til rampa.

</details>

<details><summary>Løsning</summary>

![Kreftene](../docs/trening/fig/k1-krefter.svg)

Kreftene er tyngdekraften G (loddrett ned), normalkraften N (vinkelrett ut fra rampa) og den statiske friksjonen R<sub>s</sub> (opp langs rampa, fordi kassen vil gli nedover).

Legg x-aksen langs rampa og y-aksen normalt på den. Vinkelen mellom G og normalen er lik rampevinkelen.

&emsp;G = m g = 80 kg · 9,81 m/s² = 785 N

&emsp;G<sub>x</sub> = G sin 25° = 785 N · 0,423 = 332 N

&emsp;G<sub>y</sub> = G cos 25° = 785 N · 0,906 = 711 N

**Svar:** G = 785 N, G<sub>x</sub> = 332 N, G<sub>y</sub> = 711 N

</details>

**b)** Blir kassen liggende i ro? Hvor stor er friksjonskraften som faktisk virker?

<details><summary>Hint</summary>

Sammenlign G<sub>x</sub> med den største statiske friksjonen μ<sub>s</sub> N.

</details>

<details><summary>Løsning</summary>

&emsp;ΣF<sub>y</sub> = N − G<sub>y</sub> = 0 ⇒ N = 711 N

&emsp;R<sub>s,max</sub> = μ<sub>s</sub> N = 0,60 · 711 N = 427 N

Det som drar kassen nedover, er G<sub>x</sub> = 332 N. Det er mindre enn 427 N, så kassen blir liggende.

Statisk friksjon er bare så stor som den må være for å holde kassen i ro:

&emsp;ΣF<sub>x</sub> = R<sub>s</sub> − G<sub>x</sub> = 0 ⇒ R<sub>s</sub> = 332 N (opp langs rampa)

**Svar:** Ja, den ligger i ro. R<sub>s</sub> = 332 N (maks 427 N)

</details>

**c)** Hvor stor kraft F parallelt med rampa trengs for akkurat å sette kassen i bevegelse oppover?

<details><summary>Hint</summary>

Friksjonen snur retning: nå virker den nedover rampa.

</details>

<details><summary>Løsning</summary>

Når kassen dras oppover, virker friksjonen nedover. Akkurat idet den begynner å gli, er friksjonen maksimal.

&emsp;ΣF<sub>x</sub> = F − G<sub>x</sub> − μ<sub>s</sub> N = 0

&emsp;F = G<sub>x</sub> + μ<sub>s</sub> N = 332 N + 427 N = 758 N

**Svar:** F = 758 N

</details>

**d)** Når kassen først er i bevegelse, hvor stor kraft trengs for å dra den oppover med konstant fart?

<details><summary>Løsning</summary>

Konstant fart betyr ΣF<sub>x</sub> = 0 (Newtons 1. lov), og nå virker kinetisk friksjon.

&emsp;F = G<sub>x</sub> + μ<sub>k</sub> N = 332 N + 0,45 · 711 N = 332 N + 320 N = 652 N

Det trengs mindre kraft for å holde kassen i gang enn for å få den i gang, fordi μ<sub>k</sub> &lt; μ<sub>s</sub>.

**Svar:** F = 652 N

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-2"></a>

## Oppgave 2: Container opp en slipp

*Som eksamen 2025*

En container med masse 1200 kg står på en slipp som heller 15°. Statisk friksjonskoeffisient er μ<sub>s</sub> = 0,50 og kinetisk μ<sub>k</sub> = 0,35. En vinsj trekker parallelt med slippen. Denne oppgaven er bygd opp på samme måte som oppgave 4 på eksamen høsten 2025.

![Container på en slipp som heller 15 grader](../docs/trening/fig/k2.svg)

**a)** Hvor stor er tyngdekraften og komponentene G<sub>x</sub> og G<sub>y</sub>? Hvor stor kraft må vinsjen gi for akkurat å sette containeren i bevegelse oppover?

<details><summary>Hint</summary>

Samme fremgangsmåte som eksamen 2025 a)(iii): N fra ΣF<sub>y</sub> = 0, deretter ΣF<sub>x</sub> = 0 med R<sub>s</sub> = μ<sub>s</sub> N.

</details>

<details><summary>Løsning</summary>

&emsp;G = m g = 1200 kg · 9,81 m/s² = 11,8 kN

&emsp;G<sub>x</sub> = G sin 15° = 3,05 kN,   G<sub>y</sub> = G cos 15° = 11,4 kN

&emsp;ΣF<sub>y</sub> = N − G<sub>y</sub> = 0 ⇒ N = 11,4 kN

Akkurat idet containeren begynner å gli oppover, er friksjonen maksimal og peker nedover:

&emsp;ΣF<sub>x</sub> = F − G<sub>x</sub> − μ<sub>s</sub> N = 0 ⇒ F = 3,05 kN + 0,50 · 11,4 kN = 8,73 kN

**Svar:** G = 11,8 kN, G<sub>x</sub> = 3,05 kN, G<sub>y</sub> = 11,4 kN, F = 8,73 kN

</details>

**b)** Containeren skal dras 6,0 høydemeter opp slippen på 40 s. Vinsjen gir konstant kraft, og containeren starter i ro. Hvor langt går containeren langs slippen, og hvilken akselerasjon trengs?

<details><summary>Hint</summary>

Bruk s = v<sub>0</sub> t + ½ a t² med v<sub>0</sub> = 0.

</details>

<details><summary>Løsning</summary>

Strekningen langs slippen er hypotenusen i en trekant med høyde h:

&emsp;s = h / sin 15° = 6,0 m / 0,259 = 23,2 m

Start i ro og konstant akselerasjon:

&emsp;s = ½ a t² ⇒ a = 2 s / t² = 2 · 23,2 m / (40 s)² = 0,0290 m/s²

**Svar:** s = 23,2 m, a = 0,0290 m/s²

</details>

**c)** Hvor stor kraft må vinsjen levere under flyttingen?

<details><summary>Hint</summary>

ΣF<sub>x</sub> = m a, der F peker opp langs slippen og både G<sub>x</sub> og R<sub>k</sub> peker ned.

</details>

<details><summary>Løsning</summary>

Nå glir containeren, så friksjonen er kinetisk. Akselerasjonen peker oppover, samme vei som vinsjkraften:

&emsp;R<sub>k</sub> = μ<sub>k</sub> N = 0,35 · 11,4 kN = 3,98 kN

&emsp;ΣF<sub>x</sub> = F − G<sub>x</sub> − R<sub>k</sub> = m a

&emsp;F = G<sub>x</sub> + R<sub>k</sub> + m a = 3050 N + 3980 N + 34,8 N = 7,06 kN

Merk: I løsningsforslaget til eksamen 2025 står formelen som F<sub>motor</sub> = R<sub>k</sub> + G<sub>x</sub> − m a, men tallet som er regnet ut der, svarer til + m a. Det er + m a som er riktig.

**Svar:** F = 7,06 kN

</details>

**d)** Hvor mye energi går med til å løfte containeren, og hvor stort er friksjonsarbeidet? Hva blir det totale arbeidet til vinsjen og gjennomsnittseffekten?

<details><summary>Hint</summary>

Arbeid = kraft · strekning. Friksjonen virker langs hele strekningen s, ikke bare høyden h.

</details>

<details><summary>Løsning</summary>

&emsp;ΔE<sub>p</sub> = m g h = 1200 kg · 9,81 m/s² · 6,0 m = 70,6 kJ

&emsp;W<sub>friksjon</sub> = R<sub>k</sub> · s = 3980 N · 23,2 m = 92,3 kJ

I tillegg har containeren fått kinetisk energi: v = a t = 1,16 m/s, så E<sub>k</sub> = ½ m v² = 806 J.

&emsp;W<sub>vinsj</sub> = F · s = 7060 N · 23,2 m = 164 kJ

Kontroll: 70,6 kJ + 92,3 kJ + 0,806 kJ = 164 kJ.

&emsp;P = W / t = 164 000 J / 40 s = 4,09 kW

Pass på prefiksene: i løsningsforslaget til eksamen 2025 står svarene i c) som 245 MJ og 537 MJ, men med 500 kg og 50 m blir det 245 kJ og 537 kJ.

**Svar:** ΔE<sub>p</sub> = 70,6 kJ, W<sub>friksjon</sub> = 92,3 kJ, W<sub>vinsj</sub> = 164 kJ, P = 4,09 kW

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-3"></a>

## Oppgave 3: Tau i vinkel over slippen

*Middels*

En jolle med masse 150 kg dras opp en slipp som heller 12°. Den kinetiske friksjonskoeffisienten er μ<sub>k</sub> = 0,30. Tauet danner 20° med slippen, og jolla dras med konstant fart.

![Jolle på en slipp med tau som trekker 20 grader over slippen](../docs/trening/fig/k3.svg)

**a)** Tegn kreftene på jolla. Dekomponer snorkraften S i en komponent langs slippen og en normalt på slippen.

<details><summary>Hint</summary>

Vinkelen mellom S og slippen er 20°, så komponenten langs slippen har cos.

</details>

<details><summary>Løsning</summary>

Kreftene er G (loddrett ned), N (normalt ut fra slippen), friksjonen R<sub>k</sub> (ned langs slippen) og snorkraften S.

&emsp;S<sub>x</sub> = S cos 20° = 0,940 S   (langs slippen)

&emsp;S<sub>y</sub> = S sin 20° = 0,342 S   (normalt ut fra slippen)

**Svar:** S<sub>x</sub> = S cos 20° = 0,940 S, S<sub>y</sub> = S sin 20° = 0,342 S

</details>

**b)** Skriv normalkraften N uttrykt ved S. Hvorfor blir N mindre enn G<sub>y</sub>?

<details><summary>Løsning</summary>

&emsp;G<sub>y</sub> = m g cos 12° = 150 kg · 9,81 m/s² · 0,978 = 1440 N

&emsp;ΣF<sub>y</sub> = N + S sin 20° − G<sub>y</sub> = 0 ⇒ N = G<sub>y</sub> − S sin 20°

Tauet løfter litt i jolla, så slippen trenger ikke bære hele G<sub>y</sub>. Mindre N gir også mindre friksjon.

**Svar:** N = G<sub>y</sub> − S sin 20° = 1440 N − 0,342 S

</details>

**c)** Hvor stor må S være?

<details><summary>Hint</summary>

Sett inn N fra b) i ΣF<sub>x</sub> = 0, og samle alle ledd med S på én side.

</details>

<details><summary>Løsning</summary>

&emsp;G<sub>x</sub> = m g sin 12° = 306 N

&emsp;ΣF<sub>x</sub> = S cos 20° − G<sub>x</sub> − μ<sub>k</sub> N = 0

&emsp;S cos 20° − G<sub>x</sub> − μ<sub>k</sub>(G<sub>y</sub> − S sin 20°) = 0

&emsp;S = (G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub>) / (cos 20° + μ<sub>k</sub> sin 20°) = 738 N / 1,042 = 708 N

Da er N = 1200 N og friksjonen μ<sub>k</sub> N = 359 N.

**Svar:** S = 708 N

</details>

**d)** **(\*)** Hvor stor kraft trengs hvis tauet er parallelt med slippen? Ved hvilken vinkel med slippen blir snorkraften minst?

<details><summary>Hint</summary>

Skriv S som funksjon av vinkelen β og finn når nevneren er størst.

</details>

<details><summary>Løsning</summary>

&emsp;Parallelt tau: S = G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub> = 738 N

Generelt er S(β) = (G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub>) / (cos β + μ<sub>k</sub> sin β). S er minst når nevneren er størst:

&emsp;d/dβ (cos β + μ<sub>k</sub> sin β) = −sin β + μ<sub>k</sub> cos β = 0 ⇒ tan β = μ<sub>k</sub>

&emsp;β = arctan 0,30 = 16,7°,   S<sub>min</sub> = 738 N / √(1 + μ<sub>k</sub>²) = 707 N

Å trekke litt oppover lønner seg altså, men gevinsten er liten.

**Svar:** Parallelt: 738 N. Minst ved β = 16,7° med S = 707 N

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-4"></a>

## Oppgave 4: Kasse som sklir ned ferjerampa

*Middels*

En kasse med masse 400 kg blir satt fra seg på en ferjerampe som heller 18°. Rampa er 9,0 m lang. Mellom kassen og rampa er μ<sub>s</sub> = 0,30 og μ<sub>k</sub> = 0,22.

![Kasse på en ferjerampe som heller 18 grader](../docs/trening/fig/k4.svg)

**a)** Vil kassen begynne å gli av seg selv når den slippes i ro øverst på rampa?

<details><summary>Hint</summary>

Sammenlign G<sub>x</sub> med μ<sub>s</sub> N, eller tan θ med μ<sub>s</sub>.

</details>

<details><summary>Løsning</summary>

&emsp;G<sub>x</sub> = m g sin 18° = 1210 N

&emsp;N = G<sub>y</sub> = m g cos 18° = 3730 N,   R<sub>s,max</sub> = μ<sub>s</sub> N = 1120 N

G<sub>x</sub> er større enn den største friksjonen, så kassen glir.

Raskere sjekk: kassen glir når tan θ &gt; μ<sub>s</sub>. Her er tan 18° = 0,325 &gt; 0,30.

**Svar:** Ja: G<sub>x</sub> = 1210 N er større enn μ<sub>s</sub> N = 1120 N

</details>

**b)** Finn akselerasjonen nedover rampa.

<details><summary>Løsning</summary>

&emsp;ΣF<sub>x</sub> = G<sub>x</sub> − μ<sub>k</sub> N = m a

&emsp;a = (G<sub>x</sub> − μ<sub>k</sub> N) / m = (1210 N − 821 N) / 400 kg = 0,979 m/s²

Det samme blir a = g(sin θ − μ<sub>k</sub> cos θ), som viser at massen ikke spiller noen rolle.

**Svar:** a = 0,979 m/s²

</details>

**c)** Hvor stor fart har kassen nederst på rampa?

<details><summary>Løsning</summary>

&emsp;v² = v<sub>0</sub>² + 2 a s ⇒ v = √(2 · 0,979 m/s² · 9,0 m) = 4,20 m/s

**Svar:** v = 4,20 m/s

</details>

**d)** Sett opp et energiregnskap: hvor mye potensiell energi tapes, hvor mye blir kinetisk energi, og hvor mye går til friksjonsarbeid?

<details><summary>Løsning</summary>

&emsp;h = L sin 18° = 9,0 m · 0,309 = 2,78 m

&emsp;ΔE<sub>p</sub> = m g h = 10,9 kJ

&emsp;E<sub>k</sub> = ½ m v² = ½ · 400 kg · (4,20 m/s)² = 3,52 kJ

&emsp;W<sub>friksjon</sub> = μ<sub>k</sub> N L = 821 N · 9,0 m = 7,39 kJ

Kontroll: 3,52 kJ + 7,39 kJ = 10,9 kJ = ΔE<sub>p</sub>.

**Svar:** ΔE<sub>p</sub> = 10,9 kJ, E<sub>k</sub> = 3,52 kJ, W<sub>friksjon</sub> = 7,39 kJ

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-5"></a>

## Oppgave 5: Last på dekk når skipet krenger

*Middels*

En kasse med masse 650 kg står på dekk. Mellom kassen og dekket er μ<sub>s</sub> = 0,40 og μ<sub>k</sub> = 0,30. Når skipet krenger, blir dekket et skråplan.

![Kasse på et dekk som heller 30 grader](../docs/trening/fig/k5.svg)

**a)** Ved hvilken krengningsvinkel begynner en usikret kasse å gli?

<details><summary>Hint</summary>

Sett G<sub>x</sub> = μ<sub>s</sub> N og del på m g cos θ.

</details>

<details><summary>Løsning</summary>

Kassen begynner å gli når G<sub>x</sub> blir like stor som den største statiske friksjonen:

&emsp;m g sin θ = μ<sub>s</sub> m g cos θ ⇒ tan θ = μ<sub>s</sub>

&emsp;θ = arctan 0,40 = 21,8°

Massen faller bort: det gjelder både lette og tunge kasser.

**Svar:** θ = 21,8°

</details>

**b)** Skipet krenger 30°. Kassen er surret med en strapp parallelt med dekket. Hvor stor kraft må strappen minst holde?

<details><summary>Hint</summary>

Strapp og friksjon virker begge oppover dekket.

</details>

<details><summary>Løsning</summary>

Strappen må ta det friksjonen ikke klarer. Den minste kraften får vi når den statiske friksjonen er maksimal:

&emsp;ΣF<sub>x</sub> = F + μ<sub>s</sub> N − G<sub>x</sub> = 0 ⇒ F = m g (sin 30° − μ<sub>s</sub> cos 30°)

&emsp;F = 650 kg · 9,81 m/s² · (0,500 − 0,346) = 979 N

**Svar:** F = 979 N

</details>

**c)** **(\*)** Strappen ryker ved 30° krengning. Hvor stor fart har kassen etter å ha glidd 3,0 m langs dekket?

<details><summary>Løsning</summary>

&emsp;a = g (sin 30° − μ<sub>k</sub> cos 30°) = 9,81 · (0,500 − 0,260) = 2,36 m/s²

&emsp;v = √(2 a s) = √(2 · 2,36 m/s² · 3,0 m) = 3,76 m/s

I virkeligheten krenger skipet frem og tilbake, men dette gir et inntrykk av hvor fort usikret last kommer i fart.

**Svar:** a = 2,36 m/s², v = 3,76 m/s

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-6"></a>

## Oppgave 6: Kasse og lodd over en trinse

*Stjernenivå (\*)*

En kasse på 60 kg står på et skråplan som heller 30°. Et tau går fra kassen over en friksjonsfri trinse øverst på planet til et lodd på 50 kg som henger fritt. Mellom kassen og planet er μ<sub>s</sub> = 0,35 og μ<sub>k</sub> = 0,25. Systemet holdes i ro og slippes.

![Kasse på skråplan koblet til et hengende lodd over en trinse](../docs/trening/fig/k6.svg)

**a)** Begynner systemet å bevege seg? Hvilken vei?

<details><summary>Hint</summary>

Sammenlign m<sub>2</sub> g med G<sub>1x</sub> + μ<sub>s</sub> N<sub>1</sub>.

</details>

<details><summary>Løsning</summary>

Loddet drar i kassen med sin tyngde, og kassen holdes igjen av G<sub>x</sub> og friksjonen:

&emsp;m<sub>2</sub> g = 490 N

&emsp;G<sub>1x</sub> + μ<sub>s</sub> N<sub>1</sub> = 294 N + 0,35 · 510 N = 473 N

Loddet trekker hardere enn det som holder igjen, så loddet går ned og kassen opp.

**Svar:** Ja, loddet går ned: 490 N &gt; 473 N

</details>

**b)** Finn akselerasjonen.

<details><summary>Hint</summary>

Skriv én likning for loddet og én for kassen, og legg dem sammen.

</details>

<details><summary>Løsning</summary>

Newtons 2. lov for hvert legeme, med S som snordrag:

&emsp;Lodd: m<sub>2</sub> g − S = m<sub>2</sub> a

&emsp;Kasse: S − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub> = m<sub>1</sub> a

Legg sammen likningene, så forsvinner S:

&emsp;a = (m<sub>2</sub> g − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub>) / (m<sub>1</sub> + m<sub>2</sub>) = (490 N − 294 N − 127 N) / 110 kg = 0,625 m/s²

**Svar:** a = 0,625 m/s²

</details>

**c)** Hvor stort er snordraget?

<details><summary>Løsning</summary>

&emsp;S = m<sub>2</sub>(g − a) = 50 kg · (9,81 − 0,625) m/s² = 459 N

Kontroll med kassen: S − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub> = 37,5 N = m<sub>1</sub> a = 37,5 N.

Snordraget er mindre enn tyngden til loddet, ellers ville ikke loddet akselerert nedover.

**Svar:** S = 459 N

</details>

[Til toppen ↑](#top)

---

*Øvingsoppgaver for egentrening.*
