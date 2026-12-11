# Treningsoppgaver: Hydrodynamikk

[← Oversikt](../README.md) · [Krefter på skråplan](trening-krefter.md) · [Statikk og likevekt](trening-statikk.md) · [Rotasjonsdynamikk](trening-rotasjon.md)

Strømning og trykk: kontinuitetslikningen, Bernoullis likning, trykkfallsmåling, utstrømning, pumper, oppdrift og fartslogg.

Prøv selv først. Åpne «Hint» hvis du står fast, og «Løsning» når du vil sjekke.

## Formler

- p = F / A,   p = p<sub>0</sub> + ρ g d
- q = ΔV / Δt = A v,   A<sub>1</sub> v<sub>1</sub> = A<sub>2</sub> v<sub>2</sub>
- Bernoulli: p + ½ρv² + ρ g h = konstant langs en strømlinje
- Trykkfallsmåling: q = A<sub>2</sub> √(2Δp / ((1 − r<sub>A</sub>²) ρ)),   r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub>
- Oppdrift: F<sub>B</sub> = ρ<sub>v</sub> V<sub>v</sub> g
- Utstrømning fra et hull h under overflaten: v = √(2 g h)
- Areal av sirkel: A = π r² = π d² / 4.   1 L = 10⁻³ m³

## Slik går du fram

1. Regn om til SI-enheter: mm → m, L → m³, L/min → m³/s.
2. Finn farten fra q = A v.
3. Velg to punkter langs strømmen og skriv Bernoulli mellom dem. I en fri stråle og på en fri overflate er p = p<sub>0</sub>. I en stor tank er v ≈ 0.
4. Er p<sub>0</sub> med på begge sider, kan du regne med overtrykk (p − p<sub>0</sub>).
5. Sjekk svaret: er farten og trykket rimelige for situasjonen?

---

<a name="oppgave-1"></a>

## Oppgave 1: Brannslange med dyse

*Grunnleggende*

En brannslange har indre diameter 64 mm, og dysen har diameter 22 mm ved åpningen. Volumstrømmen er 500 L/min ferskvann (ρ = 1000 kg/m³).

**a)** Regn om volumstrømmen til m³/s. Finn farten i slangen og ut av dysen.

<details><summary>Hint</summary>

1 L = 10⁻³ m³ og 1 min = 60 s. q = A v.

</details>

<details><summary>Løsning</summary>

&emsp;q = 500 L/min = 500 · 10⁻³ m³ / 60 s = 8,33·10⁻³ m³/s

&emsp;A<sub>1</sub> = π d²/4 = π · (0,064 m)² / 4 = 3,22·10⁻³ m²   ⇒ v<sub>1</sub> = q / A<sub>1</sub> = 2,59 m/s

&emsp;A<sub>2</sub> = π · (0,022 m)² / 4 = 3,80·10⁻⁴ m²   ⇒ v<sub>2</sub> = q / A<sub>2</sub> = 21,9 m/s

**Svar:** q = 8,33·10⁻³ m³/s, v<sub>1</sub> = 2,59 m/s, v<sub>2</sub> = 21,9 m/s

</details>

**b)** Hvor stort overtrykk må det være i slangen rett før dysen? Dysen er vannrett, og strålen går ut i friluft.

<details><summary>Hint</summary>

Bernoulli med samme høyde: p + ½ρv² er lik i begge punktene.

</details>

<details><summary>Løsning</summary>

Bernoulli mellom punkt 1 i slangen og punkt 2 i strålen, i samme høyde. I strålen er trykket lik lufttrykket p<sub>0</sub>:

&emsp;p<sub>1</sub> + ½ρv<sub>1</sub>² = p<sub>0</sub> + ½ρv<sub>2</sub>²

&emsp;p<sub>1</sub> − p<sub>0</sub> = ½ρ(v<sub>2</sub>² − v<sub>1</sub>²) = ½ · 1000 · (21,9² − 2,59²) Pa = 237 kPa

**Svar:** p<sub>1</sub> − p<sub>0</sub> = 237 kPa (omtrent 2,4 bar)

</details>

**c)** Hvor høyt kan strålen nå hvis den rettes rett opp? Se bort fra luftmotstand.

<details><summary>Løsning</summary>

Bernoulli fra dyseåpningen (fart v<sub>2</sub>) til toppen av strålen (fart 0), med p<sub>0</sub> begge steder:

&emsp;½ρv<sub>2</sub>² = ρ g h ⇒ h = v<sub>2</sub>² / (2g) = (21,9 m/s)² / (2 · 9,81 m/s²) = 24,5 m

**Svar:** h = 24,5 m

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-2"></a>

## Oppgave 2: Venturimåler i kjølevannsrøret

*Middels*

I et kjølevannsrør med diameter 150 mm sitter en venturimåler der røret snevres inn til 75 mm. Det strømmer sjøvann (ρ = 1025 kg/m³), og trykkfallet mellom røret og innsnevringen er Δp = 12,0 kPa.

![Venturimåler med trykkuttak før og i innsnevringen](../docs/trening/fig/h2.svg)

**a)** Finn arealforholdet r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub> og arealet A<sub>2</sub>.

<details><summary>Hint</summary>

Arealet går som diameteren i andre: halv diameter gir en firedel av arealet.

</details>

<details><summary>Løsning</summary>

&emsp;r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub> = (d<sub>2</sub> / d<sub>1</sub>)² = (75 / 150)² = 0,250

&emsp;A<sub>2</sub> = π · (0,0750 m)² / 4 = 4,42·10⁻³ m²

**Svar:** r<sub>A</sub> = 0,250, A<sub>2</sub> = 4,42·10⁻³ m²

</details>

**b)** Finn volumstrømmen. Oppgi svaret i L/s og m³/h.

<details><summary>Hint</summary>

Formelen for trykkfallsmåling står i formelsamlingen.

</details>

<details><summary>Løsning</summary>

&emsp;q = A<sub>2</sub> √(2Δp / ((1 − r<sub>A</sub>²) ρ))

&emsp;q = 4,42·10⁻³ m² · √(2 · 12 000 Pa / ((1 − 0,250²) · 1025 kg/m³)) = 4,42·10⁻³ m² · 5,00 m/s = 2,21·10⁻² m³/s

&emsp;q = 22,1 L/s = 79,5 m³/h

**Svar:** q = 22,1 L/s = 79,5 m³/h

</details>

**c)** Vis at Bernoullis likning og kontinuitetslikningen gir samme trykkfall.

<details><summary>Løsning</summary>

&emsp;v<sub>2</sub> = q / A<sub>2</sub> = 5,00 m/s,   v<sub>1</sub> = q / A<sub>1</sub> = 1,25 m/s   (v<sub>2</sub> = 4 v<sub>1</sub>)

&emsp;p<sub>1</sub> + ½ρv<sub>1</sub>² = p<sub>2</sub> + ½ρv<sub>2</sub>² ⇒ Δp = ½ρ(v<sub>2</sub>² − v<sub>1</sub>²)

&emsp;Δp = ½ · 1025 · (5,00² − 1,25²) Pa = 12,0 kPa

Formelen for trykkfallsmåling er nettopp Bernoulli og kontinuitetslikningen satt sammen og løst for q.

**Svar:** ½ρ(v<sub>2</sub>² − v<sub>1</sub>²) = 12,0 kPa, som stemmer

</details>

**d)** **(\*)** Hva blir trykkfallet hvis volumstrømmen dobles?

<details><summary>Løsning</summary>

Fra formelen er q proporsjonal med √Δp, så Δp er proporsjonal med q².

&emsp;Δp<sub>ny</sub> = 2² · 12,0 kPa = 48,0 kPa

**Svar:** Δp = 48,0 kPa (fire ganger så stort)

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-3"></a>

## Oppgave 3: Lekkasje i skroget

*Grunnleggende*

Et skip får et hull med diameter 5,0 cm i skroget, 2,5 m under vannlinjen. Innenfor er det luft med atmosfæretrykk. Sjøvann har ρ = 1025 kg/m³.

**a)** Hvor stort er overtrykket i sjøen ved hullet?

<details><summary>Løsning</summary>

&emsp;p − p<sub>0</sub> = ρ g d = 1025 kg/m³ · 9,81 m/s² · 2,5 m = 25,1 kPa

**Svar:** Δp = 25,1 kPa

</details>

**b)** Hvor fort strømmer vannet inn?

<details><summary>Hint</summary>

Velg ett punkt på havoverflaten langt unna, der vannet står stille.

</details>

<details><summary>Løsning</summary>

Bernoulli fra havoverflaten (p<sub>0</sub>, fart 0, høyde d over hullet) til hullet (p<sub>0</sub> på innsiden, fart v):

&emsp;p<sub>0</sub> + ρ g d = p<sub>0</sub> + ½ρv² ⇒ v = √(2 g d)

&emsp;v = √(2 · 9,81 m/s² · 2,5 m) = 7,00 m/s

**Svar:** v = 7,00 m/s

</details>

**c)** Hvor mye vann strømmer inn per sekund og per time?

<details><summary>Løsning</summary>

&emsp;A = π d²/4 = 1,96·10⁻³ m²

&emsp;q = A v = 1,96·10⁻³ m² · 7,00 m/s = 1,38·10⁻² m³/s = 13,8 L/s

&emsp;Per time: 1,38·10⁻² m³/s · 3600 s = 49,5 m³

**Svar:** q = 13,8 L/s = 49,5 m³/h

</details>

**d)** Hvor stor kraft trengs for å holde en plate over hullet fra innsiden?

<details><summary>Løsning</summary>

&emsp;F = Δp · A = 25 100 Pa · 1,96·10⁻³ m² = 49,4 N

Det tilsvarer omtrent 5 kg. Et lite hull kan holdes tett med håndkraft, men et hull med dobbel diameter gir fire ganger så stor kraft.

**Svar:** F = 49,4 N

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-4"></a>

## Oppgave 4: Lensepumpe

*Stjernenivå (\*)*

En lensepumpe pumper 6,0 L/s sjøvann fra bilgen opp gjennom et rør med indre diameter 50 mm og ut gjennom skutesiden. Utløpet (punkt 2) ligger 4,0 m over punkt 1 rett etter pumpa. Anta at punkt 1 ligger i samme høyde som vannflaten i bilgen, og se bort fra friksjon i røret.

![Lensepumpe med rør opp til et utløp i skutesiden](../docs/trening/fig/h4.svg)

**a)** Finn farten i røret.

<details><summary>Løsning</summary>

&emsp;A = π d²/4 = π · (0,050 m)² / 4 = 1,96·10⁻³ m²

&emsp;v = q / A = 6,00·10⁻³ m³/s / 1,96·10⁻³ m² = 3,06 m/s

**Svar:** v = 3,06 m/s

</details>

**b)** Hvor stort overtrykk må pumpa lage i punkt 1?

<details><summary>Hint</summary>

Når farten er lik i begge punktene, faller ½ρv² bort.

</details>

<details><summary>Løsning</summary>

Røret har samme diameter hele veien, så farten er lik i punkt 1 og 2. Ved utløpet er trykket p<sub>0</sub>:

&emsp;p<sub>1</sub> + ½ρv² + 0 = p<sub>0</sub> + ½ρv² + ρ g h

&emsp;p<sub>1</sub> − p<sub>0</sub> = ρ g h = 1025 · 9,81 · 4,0 Pa = 40,2 kPa

**Svar:** p<sub>1</sub> − p<sub>0</sub> = 40,2 kPa

</details>

**c)** Hvor stor effekt må pumpa minst levere? Vannet i bilgen står i ro.

<details><summary>Hint</summary>

Effekt = energi per tid. Regn ut hvor mye potensiell og kinetisk energi vannet får per sekund.

</details>

<details><summary>Løsning</summary>

Hvert sekund løfter pumpa en masse ṁ = ρ q vann høyden h og gir det farten v:

&emsp;ṁ = ρ q = 1025 kg/m³ · 6,00·10⁻³ m³/s = 6,15 kg/s

&emsp;P = ṁ (g h + ½ v²) = 6,15 kg/s · (39,24 + 4,67) J/kg = 270 W

Dette er den teoretiske effekten. En virkelig pumpe har tap og trenger mer.

**Svar:** P = 270 W

</details>

**d)** **(\*)** Utløpet får en dyse med diameter 30 mm. Hvilket overtrykk trengs nå i punkt 1?

<details><summary>Løsning</summary>

&emsp;v<sub>2</sub> = q / A<sub>2</sub> = 6,00·10⁻³ m³/s / 7,07·10⁻⁴ m² = 8,49 m/s

&emsp;p<sub>1</sub> − p<sub>0</sub> = ρ g h + ½ρ(v<sub>2</sub>² − v<sub>1</sub>²)

&emsp;p<sub>1</sub> − p<sub>0</sub> = 40 220 Pa + ½ · 1025 · (8,49² − 3,06²) Pa = 72,4 kPa

**Svar:** p<sub>1</sub> − p<sub>0</sub> = 72,4 kPa

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-5"></a>

## Oppgave 5: Lekter i sjøvann og ferskvann

*Middels*

En lekter har rektangulær form, 20 m lang og 6,0 m bred, med loddrette sider. Tom har den masse 30 tonn. Største tillatte dypgang er 1,5 m. Sjøvann har ρ = 1025 kg/m³ og ferskvann 1000 kg/m³.

**a)** Hvor stor dypgang har den tomme lekteren i sjøvann?

<details><summary>Hint</summary>

Oppdrift = vekten av fortrengt vann.

</details>

<details><summary>Løsning</summary>

Lekteren flyter når oppdriften er lik tyngden: ρ V g = m g, der V = L B d.

&emsp;d = m / (ρ L B) = 30 000 kg / (1025 kg/m³ · 120 m²) = 0,244 m

**Svar:** d = 0,244 m = 24 cm

</details>

**b)** Hvor mye last kan lekteren ta i sjøvann?

<details><summary>Løsning</summary>

&emsp;m<sub>total</sub> = ρ L B d<sub>max</sub> = 1025 · 120 · 1,5 kg = 184,5 tonn

&emsp;m<sub>last</sub> = 184,5 tonn − 30 tonn = 154,5 tonn

**Svar:** m<sub>last</sub> = 154,5 tonn

</details>

**c)** Den fullastede lekteren slepes opp en elv til ferskvann. Hvor stor blir dypgangen?

<details><summary>Løsning</summary>

&emsp;d = m<sub>total</sub> / (ρ<sub>fersk</sub> L B) = 184 500 kg / (1000 · 120) m² = 1,54 m

Ferskvann er lettere, så lekteren må fortrenge mer vann for å bære den samme tyngden. En lekter som er lastet til merket i sjøvann, er overlastet i ferskvann.

**Svar:** d = 1,54 m, altså 3,8 cm mer enn i sjøvann

</details>

**d)** **(\*)** Hvor stort er overtrykket mot bunnen ved full dypgang i sjøvann? Hvor stor kraft gir det på bunnen, og hva sammenligner du den med?

<details><summary>Løsning</summary>

&emsp;p − p<sub>0</sub> = ρ g d = 1025 · 9,81 · 1,5 Pa = 15,1 kPa

&emsp;F = (p − p<sub>0</sub>) · L B = 15 080 Pa · 120 m² = 1,81 MN

&emsp;(m<sub>tom</sub> + m<sub>last</sub>) g = 184 500 kg · 9,81 m/s² = 1,81 MN

Trykkraften på bunnen er nettopp oppdriften. Sidekreftene opphever hverandre.

**Svar:** p = 15,1 kPa, F = 1,81 MN, lik tyngden til lekter og last

</details>

[Til toppen ↑](#top)

---

<a name="oppgave-6"></a>

## Oppgave 6: Fartslogg med pitotrør

*Middels*

En fartslogg har et rør som peker forover under skroget. I tuppen av røret stopper vannet opp. Loggen måler forskjellen mellom trykket i tuppen og trykket i vannet rundt (statisk trykk). Sjøvann har ρ = 1025 kg/m³.

**a)** Forklar med Bernoulli hvorfor trykket i tuppen er større enn trykket i vannet rundt.

<details><summary>Løsning</summary>

Følg en strømlinje som treffer tuppen. Vannet langt foran har farten v (relativt til skipet), og i tuppen står det stille:

&emsp;p + ½ρv² = p<sub>tupp</sub> + 0 ⇒ p<sub>tupp</sub> − p = ½ρv²

Hele bevegelsesenergien blir til trykk. Trykkforskjellen kalles det dynamiske trykket.

**Svar:** I tuppen er farten null, så p<sub>tupp</sub> = p + ½ρv²

</details>

**b)** Loggen måler en trykkforskjell på 3,2 kPa. Hvor stor er farten gjennom vannet, i m/s og knop?

<details><summary>Løsning</summary>

&emsp;v = √(2Δp / ρ) = √(2 · 3200 Pa / 1025 kg/m³) = 2,50 m/s

&emsp;v = 2,50 m/s / 0,5144 (m/s)/knop = 4,86 knop

**Svar:** v = 2,50 m/s = 4,86 knop

</details>

**c)** Hvilken trykkforskjell måler loggen ved 12 knop?

<details><summary>Løsning</summary>

&emsp;v = 12 · 0,5144 m/s = 6,17 m/s

&emsp;Δp = ½ρv² = ½ · 1025 · (6,17)² Pa = 19,5 kPa

Trykket går som farten i andre: 2,5 ganger så stor fart gir over 6 ganger så stort trykk.

**Svar:** Δp = 19,5 kPa

</details>

**d)** Skipet går mot en strøm på 2,0 knop, og loggen viser 12 knop. Hva er farten over grunn?

<details><summary>Løsning</summary>

Loggen måler fart gjennom vannet, ikke over grunn. Med strømmen rett imot blir farten over grunn 12 − 2,0 = 10 knop.

Derfor sammenligner navigatøren loggen med GPS-fart: forskjellen gir strømmen.

**Svar:** 10 knop

</details>

[Til toppen ↑](#top)

---

*Øvingsoppgaver for egentrening.*
