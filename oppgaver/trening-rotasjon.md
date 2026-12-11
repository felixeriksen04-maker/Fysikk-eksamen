# Treningsoppgaver: Rotasjonsdynamikk

[← Oversikt](../README.md) · [Krefter på skråplan](trening-krefter.md) · [Statikk og likevekt](trening-statikk.md) · [Hydrodynamikk](trening-hydro.md)

Rotasjon om en fast akse: vinkelfart og vinkelakselerasjon, treghetsmoment og parallellakseteoremet, Στ = I α, rotasjonsenergi og rulling.

Prøv selv først. Åpne «Hint» hvis du står fast, og «Løsning» når du vil sjekke.

## Formler

- ω = 2π f = 2π · n / 60 (n i omdreininger per minutt),   v = ω r,   a = α r
- ω = ω<sub>0</sub> + α t,   φ = ω<sub>0</sub> t + ½ α t²,   ω² = ω<sub>0</sub>² + 2 α φ
- τ = r F sin β,   Στ = I α
- I = Σ m<sub>i</sub> r<sub>i</sub>²,   I<sub>R</sub> = I<sub>cm</sub> + m R² (parallellakseteoremet)
- Massiv sylinder: ½ m r².   Tynn ring/rør: m r².   Stav om midten: 1/12 m L².   Stav om enden: ⅓ m L².   Kule: ⅖ m r²
- E<sub>rot</sub> = ½ I ω².   Rulling: E = ½ m v² + ½ I ω² med v = ω R
- Arbeid av et konstant dreiemoment: W = τ φ

## Slik går du fram

1. Regn om til radianer: 1 omdreining = 2π rad, og n omdreininger per minutt gir ω = 2π n / 60.
2. Finn treghetsmomentet: bruk tabellen og parallellakseteoremet, og summer delene.
3. Summer dreiemomentene og bruk Στ = I α.
4. Bruk bevegelseslikningene for rotasjon, som for rettlinjet bevegelse (s → φ, v → ω, a → α).
5. Lodd i tau rundt en trommel: én likning for loddet, én for trommelen, og a = α r.
6. Kontroller gjerne med energi: W = τ φ, eller m g h = E<sub>k</sub> + E<sub>rot</sub>.

---

<a name="oppgave-1"></a>

## Oppgave 1: Vinsjtrommel som starter

*Grunnleggende*

En vinsjtrommel er en massiv sylinder med masse 120 kg og radius 0,25 m. Motoren gir et konstant dreiemoment på 45 N·m. Trommelen starter i ro, og vi ser bort fra last og friksjon.

**a)** Finn treghetsmomentet til trommelen.

<details><summary>Hint</summary>

Massiv sylinder om sin egen akse: I = ½ m r².

</details>

<details><summary>Løsning</summary>

&emsp;I = ½ m r² = ½ · 120 kg · (0,25 m)² = 3,75 kg·m²

**Svar:** I = 3,75 kg·m²

</details>

**b)** Finn vinkelakselerasjonen.

<details><summary>Løsning</summary>

&emsp;Στ = I α ⇒ α = τ / I = 45 N·m / 3,75 kg·m² = 12,0 rad/s²

**Svar:** α = 12,0 rad/s²

</details>

**c)** Hvor stor vinkelfart har trommelen etter 2,0 s? Oppgi også i omdreininger per minutt. Hvor mange omdreininger har den gått?

<details><summary>Hint</summary>

1 omdreining = 2π rad.

</details>

<details><summary>Løsning</summary>

&emsp;ω = ω<sub>0</sub> + α t = 12,0 rad/s² · 2,0 s = 24,0 rad/s

&emsp;n = ω · 60 / (2π) = 229 omdr./min

&emsp;φ = ½ α t² = ½ · 12,0 · 2,0² rad = 24,0 rad = 24,0 / (2π) = 3,82 omdreininger

**Svar:** ω = 24,0 rad/s = 229 rpm, 3,82 omdreininger

</details>

**d)** Hvor stor rotasjonsenergi har trommelen da? Sammenlign med arbeidet motoren har gjort, τ · φ.

<details><summary>Løsning</summary>

&emsp;E<sub>rot</sub> = ½ I ω² = ½ · 3,75 · 24,0² J = 1080 J

&emsp;W = τ · φ = 45 N·m · 24,0 rad = 1080 J

Alt arbeidet motoren gjør, blir rotasjonsenergi når det ikke er friksjon. τ · φ for rotasjon svarer til F · s for rettlinjet bevegelse.

**Svar:** E<sub>rot</sub> = 1080 J = τ · φ

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-2"></a>

## Oppgave 2: Treghetsmomentet til en propell

*Middels*

En propell har et nav som vi kan regne som en massiv sylinder med masse 40 kg og radius 0,20 m. Den har tre blader. Hvert blad regner vi som en tynn stav med masse 15 kg og lengde 0,60 m, som går fra r = 0,20 m til r = 0,80 m fra akselen.

**a)** Finn treghetsmomentet til navet.

<details><summary>Løsning</summary>

&emsp;I<sub>nav</sub> = ½ m r² = ½ · 40 kg · (0,20 m)² = 0,800 kg·m²

**Svar:** I<sub>nav</sub> = 0,800 kg·m²

</details>

**b)** Finn treghetsmomentet til ett blad om akselen.

<details><summary>Hint</summary>

Bruk parallellakseteoremet: I<sub>R</sub> = I<sub>cm</sub> + m R².

</details>

<details><summary>Løsning</summary>

Om sitt eget tyngdepunkt (midt på staven) er I<sub>cm</sub> = 1/12 m L²:

&emsp;I<sub>cm</sub> = 1/12 · 15 kg · (0,60 m)² = 0,450 kg·m²

Tyngdepunktet ligger R = 0,20 + 0,30 = 0,50 m fra akselen. Parallellakseteoremet:

&emsp;I<sub>blad</sub> = I<sub>cm</sub> + m R² = 0,450 + 15 · 0,50² = 4,20 kg·m²

**Svar:** I<sub>blad</sub> = 4,20 kg·m²

</details>

**c)** Hva blir treghetsmomentet til hele propellen?

<details><summary>Løsning</summary>

&emsp;I = I<sub>nav</sub> + 3 I<sub>blad</sub> = 0,800 + 3 · 4,20 = 13,4 kg·m²

Bladene gir nesten alt, selv om de til sammen veier like mye som navet. Massen langt ut teller mest, fordi I går som r².

**Svar:** I = 13,4 kg·m²

</details>

**d)** Hvor stor rotasjonsenergi har propellen ved 180 omdreininger per minutt?

<details><summary>Løsning</summary>

&emsp;ω = 2π · 180 / 60 s = 18,8 rad/s

&emsp;E<sub>rot</sub> = ½ I ω² = ½ · 13,4 · 18,8² J = 2,38 kJ

**Svar:** E<sub>rot</sub> = 2,38 kJ

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-3"></a>

## Oppgave 3: Anker som firés ut fra trommelen

*Stjernenivå (\*)*

Et anker på 60 kg henger i en kjetting som er viklet rundt en trommel med radius 0,30 m og treghetsmoment 8,0 kg·m². Bremsen slippes, og ankeret faller fra ro. Se bort fra friksjon, oppdrift og massen til kjettingen.

![Trommel med anker som henger i en kjetting](../docs/trening/fig/r3.svg)

**a)** Sett opp Newtons 2. lov for ankeret og for trommelen, og finn akselerasjonen til ankeret.

<details><summary>Hint</summary>

Kjettingen kobler dem: a = α r. Bruk det til å eliminere α.

</details>

<details><summary>Løsning</summary>

&emsp;Ankeret: m g − S = m a

&emsp;Trommelen: S r = I α,   og kjettingen ruller av uten å gli: a = α r ⇒ S = I a / r²

Sett S inn i likningen for ankeret:

&emsp;m g − I a / r² = m a ⇒ a = m g / (m + I / r²) = 588,6 N / (60 + 88,9) kg = 3,95 m/s²

**Svar:** a = 3,95 m/s²

</details>

**b)** Hvor stor er strekket i kjettingen?

<details><summary>Løsning</summary>

&emsp;S = m (g − a) = 60 kg · (9,81 − 3,95) m/s² = 351 N

Kontroll: S r = 105 N·m og I α = I a / r = 105 N·m.

**Svar:** S = 351 N

</details>

**c)** Hvor fort går ankeret, og hvor langt har det falt etter 2,0 s? Hvor stor vinkelfart har trommelen?

<details><summary>Løsning</summary>

&emsp;v = a t = 7,91 m/s,   s = ½ a t² = 7,91 m

&emsp;ω = v / r = 7,91 m/s / 0,30 m = 26,4 rad/s

**Svar:** v = 7,91 m/s, s = 7,91 m, ω = 26,4 rad/s

</details>

**d)** Kontroller med energibevaring.

<details><summary>Løsning</summary>

&emsp;Tapt potensiell energi: m g s = 4654 J

&emsp;E<sub>k</sub> = ½ m v² = 1875 J,   E<sub>rot</sub> = ½ I ω² = 2778 J

&emsp;E<sub>k</sub> + E<sub>rot</sub> = 4654 J

Et avvik på 1 J i siste siffer skyldes avrunding.

Det stemmer. Over halvparten av energien går med til å sette trommelen i rotasjon.

**Svar:** m g s = 4654 J = E<sub>k</sub> + E<sub>rot</sub> = 1875 J + 2778 J

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-4"></a>

## Oppgave 4: Propellakselen stopper

*Grunnleggende*

En propellaksel med propell har treghetsmoment 45 kg·m² og roterer med 300 omdreininger per minutt. Motoren kobles fra, og et konstant friksjonsmoment på 18 N·m bremser akselen.

**a)** Finn vinkelfarten og rotasjonsenergien før motoren kobles fra.

<details><summary>Løsning</summary>

&emsp;ω<sub>0</sub> = 2π · 300 / 60 s = 31,4 rad/s

&emsp;E<sub>rot</sub> = ½ I ω<sub>0</sub>² = ½ · 45 · 31,4² J = 22,2 kJ

**Svar:** ω<sub>0</sub> = 31,4 rad/s, E<sub>rot</sub> = 22,2 kJ

</details>

**b)** Hvor lang tid tar det før akselen står stille?

<details><summary>Løsning</summary>

&emsp;α = −τ / I = −18 / 45 = −0,40 rad/s²

&emsp;ω = ω<sub>0</sub> + α t = 0 ⇒ t = ω<sub>0</sub> / \|α\| = 31,4 / 0,40 s = 78,5 s

**Svar:** t = 78,5 s

</details>

**c)** Hvor mange omdreininger går akselen før den stopper?

<details><summary>Løsning</summary>

&emsp;ω² = ω<sub>0</sub>² + 2 α φ ⇒ φ = ω<sub>0</sub>² / (2\|α\|) = 31,4² / (2 · 0,40) rad = 1230 rad

&emsp;φ / (2π) = 196 omdreininger

**Svar:** 196 omdreininger (1230 rad)

</details>

**d)** Vis at friksjonsarbeidet τ · φ er lik rotasjonsenergien fra a).

<details><summary>Løsning</summary>

&emsp;W = τ · φ = 18 N·m · 1230 rad = 22,2 kJ

All rotasjonsenergien går tapt som varme i friksjonen. Det gir en rask kontroll av c): φ = E<sub>rot</sub> / τ.

**Svar:** τ · φ = 22,2 kJ = E<sub>rot</sub>

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-5"></a>

## Oppgave 5: Vanntett dør med tau

*Middels*

En vanntett dør er 0,90 m bred og har masse 40 kg. Den henger på en loddrett hengselakse, så tyngden gir ikke dreiemoment. Vi regner døra som en tynn stav som roterer om enden. Et tau i ytterkanten trekker med 60 N i 60° vinkel med døra, som figuren viser. Se bort fra friksjon i hengslene.

![Vanntett dør sett ovenfra med et tau som trekker i ytterkanten](../docs/trening/fig/r5.svg)

**a)** Finn treghetsmomentet til døra om hengselaksen.

<details><summary>Hint</summary>

Stav om enden: I = ⅓ m L².

</details>

<details><summary>Løsning</summary>

&emsp;I = ⅓ m L² = ⅓ · 40 kg · (0,90 m)² = 10,8 kg·m²

**Svar:** I = 10,8 kg·m²

</details>

**b)** Finn dreiemomentet fra tauet og vinkelakselerasjonen til døra.

<details><summary>Hint</summary>

Bare kraftkomponenten vinkelrett på døra gir dreiemoment.

</details>

<details><summary>Løsning</summary>

&emsp;τ = r F sin β = 0,90 m · 60 N · sin 60° = 46,8 N·m

&emsp;α = τ / I = 46,8 / 10,8 rad/s² = 4,33 rad/s²

**Svar:** τ = 46,8 N·m, α = 4,33 rad/s²

</details>

**c)** Hvor lang tid tar det å svinge døra 90° fra ro, hvis dreiemomentet holdes konstant?

<details><summary>Løsning</summary>

&emsp;φ = ½ α t² med φ = 90° = π/2 rad

&emsp;t = √(2φ / α) = √(2 · 1,57 / 4,33) s = 0,852 s

**Svar:** t = 0,852 s

</details>

**d)** Hvor stor kraft må du bruke midt på døra, vinkelrett på den, for å gi samme vinkelakselerasjon?

<details><summary>Løsning</summary>

&emsp;F · 0,45 m = 46,8 N·m ⇒ F = 104 N

Halv arm krever dobbelt så stort vinkelrett kraftbidrag. Derfor sitter håndtaket ytterst på døra.

**Svar:** F = 104 N

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-6"></a>

## Oppgave 6: Oljefat som ruller ned en rampe

*Stjernenivå (\*)*

Et fullt oljefat med masse 90 kg og radius 0,30 m ruller uten å gli ned en rampe. Toppen av rampa er 1,2 m høyere enn bunnen. Vi regner det fulle fatet som en massiv sylinder. Fatet starter i ro.

![Oljefat som ruller ned en rampe](../docs/trening/fig/r6.svg)

**a)** Hvor stor fart har fatet nederst på rampa?

<details><summary>Hint</summary>

E<sub>tot</sub> = E<sub>rot,cm</sub> + E<sub>kin,cm</sub>. Sett inn I = ½ m R² og ω = v / R.

</details>

<details><summary>Løsning</summary>

Energibevaring. Rullebevegelse har både translasjons- og rotasjonsenergi, og ω = v / R:

&emsp;m g h = ½ m v² + ½ I ω² = ½ m v² + ½ (½ m R²)(v / R)² = ¾ m v²

&emsp;v = √(4 g h / 3) = √(4 · 9,81 · 1,2 / 3) m/s = 3,96 m/s

**Svar:** v = 3,96 m/s

</details>

**b)** Hvor stor er vinkelfarten da?

<details><summary>Løsning</summary>

&emsp;ω = v / R = 3,96 m/s / 0,30 m = 13,2 rad/s

**Svar:** ω = 13,2 rad/s

</details>

**c)** Hvor stor del av bevegelsesenergien er rotasjonsenergi?

<details><summary>Løsning</summary>

&emsp;E<sub>rot</sub> / E<sub>tot</sub> = (¼ m v²) / (¾ m v²) = 1/3

&emsp;E<sub>rot</sub> = ⅓ m g h = ⅓ · 1060 J = 353 J

**Svar:** En tredjedel: E<sub>rot</sub> = 353 J av 1060 J

</details>

**d)** **(\*)** Hva blir farten nederst for et tomt fat (regn det som et tynt rør, I = m R²)? Og for en kasse som glir uten friksjon?

<details><summary>Løsning</summary>

&emsp;Tynt rør: m g h = ½ m v² + ½ m R² (v/R)² = m v² ⇒ v = √(g h) = 3,43 m/s

&emsp;Glidning uten friksjon: m g h = ½ m v² ⇒ v = √(2 g h) = 4,85 m/s

Jo mer av massen som ligger langt fra aksen, jo mer energi går til rotasjon, og jo saktere ruller legemet. Massen og radien faller bort i alle tre tilfellene.

**Svar:** Tomt fat: 3,43 m/s. Kasse uten friksjon: 4,85 m/s

</details>

[Til toppen ↑](#top)

---

*Øvingsoppgaver for egentrening.*
