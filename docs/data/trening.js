// Generert med verktoy/lag_trening.py
window.TRENING = {
 "temaer": [
  {
   "id": "krefter",
   "tittel": "Krefter på skråplan",
   "kort": "Som eksamen 2025, oppgave 4",
   "intro": "Skråplan med friksjon, slik som oppgave 4 på eksamen høsten 2025: dekomponer tyngdekraften, finn normalkraft og friksjon, bruk Newtons lover langs planet og regn arbeid og energi.",
   "formler": [
    "G = m g,   G<sub>x</sub> = G sin θ (langs planet),   G<sub>y</sub> = G cos θ (normalt på planet)",
    "N = G<sub>y</sub> når ingen andre krefter virker normalt på planet",
    "R<sub>s</sub> ≤ μ<sub>s</sub> N (statisk),   R<sub>k</sub> = μ<sub>k</sub> N (kinetisk)",
    "ΣF<sub>y</sub> = 0 normalt på planet,   ΣF<sub>x</sub> = m a langs planet",
    "s = v<sub>0</sub> t + ½ a t²,   v = v<sub>0</sub> + a t,   v² = v<sub>0</sub>² + 2 a s",
    "W = F s,   E<sub>p</sub> = m g h,   E<sub>k</sub> = ½ m v²,   P = W / t",
    "En kasse glir av seg selv når tan θ &gt; μ<sub>s</sub>"
   ],
   "metode": [
    "Tegn alle kreftene: G, N, friksjonen (mot bevegelsen, eller mot det kassen vil gjøre) og trekk- eller skyvkrefter.",
    "Legg x-aksen langs planet og y-aksen normalt på det.",
    "Dekomponer G og eventuelle skrå krefter i x- og y-komponenter.",
    "Finn N fra ΣF<sub>y</sub> = 0, og deretter friksjonen.",
    "Bruk ΣF<sub>x</sub> = 0 (i ro eller konstant fart) eller ΣF<sub>x</sub> = m a."
   ],
   "oppgaver": [
    {
     "nr": 1,
     "tittel": "Kasse på lasterampe",
     "niva": "Grunnleggende",
     "intro": "En kasse med masse 80 kg står på en lasterampe som heller 25° med horisontalen. Statisk friksjonskoeffisient er μ<sub>s</sub> = 0,60, og kinetisk er μ<sub>k</sub> = 0,45.",
     "figur": "trening/fig/k1.svg",
     "figurAlt": "Kasse på en lasterampe som heller 25 grader",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Tegn kreftene som virker på kassen når den står i ro. Regn ut tyngdekraften G, og dekomponer den i G<sub>x</sub> langs rampa og G<sub>y</sub> normalt på rampa.",
       "hint": "G<sub>x</sub> = G sin θ og G<sub>y</sub> = G cos θ, der θ er vinkelen til rampa.",
       "steg": [
        {
         "t": "tx",
         "h": "Kreftene er tyngdekraften G (loddrett ned), normalkraften N (vinkelrett ut fra rampa) og den statiske friksjonen R<sub>s</sub> (opp langs rampa, fordi kassen vil gli nedover)."
        },
        {
         "t": "tx",
         "h": "Legg x-aksen langs rampa og y-aksen normalt på den. Vinkelen mellom G og normalen er lik rampevinkelen."
        },
        {
         "t": "eq",
         "h": "G = m g = 80 kg · 9,81 m/s² = 785 N"
        },
        {
         "t": "eq",
         "h": "G<sub>x</sub> = G sin 25° = 785 N · 0,423 = 332 N"
        },
        {
         "t": "eq",
         "h": "G<sub>y</sub> = G cos 25° = 785 N · 0,906 = 711 N"
        }
       ],
       "svar": "G = 785 N, G<sub>x</sub> = 332 N, G<sub>y</sub> = 711 N",
       "figur": "trening/fig/k1-krefter.svg"
      },
      {
       "b": "b",
       "s": false,
       "q": "Blir kassen liggende i ro? Hvor stor er friksjonskraften som faktisk virker?",
       "hint": "Sammenlign G<sub>x</sub> med den største statiske friksjonen μ<sub>s</sub> N.",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = N − G<sub>y</sub> = 0 ⇒ N = 711 N"
        },
        {
         "t": "eq",
         "h": "R<sub>s,max</sub> = μ<sub>s</sub> N = 0,60 · 711 N = 427 N"
        },
        {
         "t": "tx",
         "h": "Det som drar kassen nedover, er G<sub>x</sub> = 332 N. Det er mindre enn 427 N, så kassen blir liggende."
        },
        {
         "t": "tx",
         "h": "Statisk friksjon er bare så stor som den må være for å holde kassen i ro:"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = R<sub>s</sub> − G<sub>x</sub> = 0 ⇒ R<sub>s</sub> = 332 N (opp langs rampa)"
        }
       ],
       "svar": "Ja, den ligger i ro. R<sub>s</sub> = 332 N (maks 427 N)",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor kraft F parallelt med rampa trengs for akkurat å sette kassen i bevegelse oppover?",
       "hint": "Friksjonen snur retning: nå virker den nedover rampa.",
       "steg": [
        {
         "t": "tx",
         "h": "Når kassen dras oppover, virker friksjonen nedover. Akkurat idet den begynner å gli, er friksjonen maksimal."
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = F − G<sub>x</sub> − μ<sub>s</sub> N = 0"
        },
        {
         "t": "eq",
         "h": "F = G<sub>x</sub> + μ<sub>s</sub> N = 332 N + 427 N = 758 N"
        }
       ],
       "svar": "F = 758 N",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Når kassen først er i bevegelse, hvor stor kraft trengs for å dra den oppover med konstant fart?",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Konstant fart betyr ΣF<sub>x</sub> = 0 (Newtons 1. lov), og nå virker kinetisk friksjon."
        },
        {
         "t": "eq",
         "h": "F = G<sub>x</sub> + μ<sub>k</sub> N = 332 N + 0,45 · 711 N = 332 N + 320 N = 652 N"
        },
        {
         "t": "tx",
         "h": "Det trengs mindre kraft for å holde kassen i gang enn for å få den i gang, fordi μ<sub>k</sub> &lt; μ<sub>s</sub>."
        }
       ],
       "svar": "F = 652 N",
       "figur": null
      }
     ]
    },
    {
     "nr": 2,
     "tittel": "Container opp en slipp",
     "niva": "Som eksamen 2025",
     "intro": "En container med masse 1200 kg står på en slipp som heller 15°. Statisk friksjonskoeffisient er μ<sub>s</sub> = 0,50 og kinetisk μ<sub>k</sub> = 0,35. En vinsj trekker parallelt med slippen. Denne oppgaven er bygd opp på samme måte som oppgave 4 på eksamen høsten 2025.",
     "figur": "trening/fig/k2.svg",
     "figurAlt": "Container på en slipp som heller 15 grader",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stor er tyngdekraften og komponentene G<sub>x</sub> og G<sub>y</sub>? Hvor stor kraft må vinsjen gi for akkurat å sette containeren i bevegelse oppover?",
       "hint": "Samme fremgangsmåte som eksamen 2025 a)(iii): N fra ΣF<sub>y</sub> = 0, deretter ΣF<sub>x</sub> = 0 med R<sub>s</sub> = μ<sub>s</sub> N.",
       "steg": [
        {
         "t": "eq",
         "h": "G = m g = 1200 kg · 9,81 m/s² = 11,8 kN"
        },
        {
         "t": "eq",
         "h": "G<sub>x</sub> = G sin 15° = 3,05 kN,   G<sub>y</sub> = G cos 15° = 11,4 kN"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = N − G<sub>y</sub> = 0 ⇒ N = 11,4 kN"
        },
        {
         "t": "tx",
         "h": "Akkurat idet containeren begynner å gli oppover, er friksjonen maksimal og peker nedover:"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = F − G<sub>x</sub> − μ<sub>s</sub> N = 0 ⇒ F = 3,05 kN + 0,50 · 11,4 kN = 8,73 kN"
        }
       ],
       "svar": "G = 11,8 kN, G<sub>x</sub> = 3,05 kN, G<sub>y</sub> = 11,4 kN, F = 8,73 kN",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Containeren skal dras 6,0 høydemeter opp slippen på 40 s. Vinsjen gir konstant kraft, og containeren starter i ro. Hvor langt går containeren langs slippen, og hvilken akselerasjon trengs?",
       "hint": "Bruk s = v<sub>0</sub> t + ½ a t² med v<sub>0</sub> = 0.",
       "steg": [
        {
         "t": "tx",
         "h": "Strekningen langs slippen er hypotenusen i en trekant med høyde h:"
        },
        {
         "t": "eq",
         "h": "s = h / sin 15° = 6,0 m / 0,259 = 23,2 m"
        },
        {
         "t": "tx",
         "h": "Start i ro og konstant akselerasjon:"
        },
        {
         "t": "eq",
         "h": "s = ½ a t² ⇒ a = 2 s / t² = 2 · 23,2 m / (40 s)² = 0,0290 m/s²"
        }
       ],
       "svar": "s = 23,2 m, a = 0,0290 m/s²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor kraft må vinsjen levere under flyttingen?",
       "hint": "ΣF<sub>x</sub> = m a, der F peker opp langs slippen og både G<sub>x</sub> og R<sub>k</sub> peker ned.",
       "steg": [
        {
         "t": "tx",
         "h": "Nå glir containeren, så friksjonen er kinetisk. Akselerasjonen peker oppover, samme vei som vinsjkraften:"
        },
        {
         "t": "eq",
         "h": "R<sub>k</sub> = μ<sub>k</sub> N = 0,35 · 11,4 kN = 3,98 kN"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = F − G<sub>x</sub> − R<sub>k</sub> = m a"
        },
        {
         "t": "eq",
         "h": "F = G<sub>x</sub> + R<sub>k</sub> + m a = 3050 N + 3980 N + 34,8 N = 7,06 kN"
        },
        {
         "t": "tx",
         "h": "Merk: I løsningsforslaget til eksamen 2025 står formelen som F<sub>motor</sub> = R<sub>k</sub> + G<sub>x</sub> − m a, men tallet som er regnet ut der, svarer til + m a. Det er + m a som er riktig."
        }
       ],
       "svar": "F = 7,06 kN",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Hvor mye energi går med til å løfte containeren, og hvor stort er friksjonsarbeidet? Hva blir det totale arbeidet til vinsjen og gjennomsnittseffekten?",
       "hint": "Arbeid = kraft · strekning. Friksjonen virker langs hele strekningen s, ikke bare høyden h.",
       "steg": [
        {
         "t": "eq",
         "h": "ΔE<sub>p</sub> = m g h = 1200 kg · 9,81 m/s² · 6,0 m = 70,6 kJ"
        },
        {
         "t": "eq",
         "h": "W<sub>friksjon</sub> = R<sub>k</sub> · s = 3980 N · 23,2 m = 92,3 kJ"
        },
        {
         "t": "tx",
         "h": "I tillegg har containeren fått kinetisk energi: v = a t = 1,16 m/s, så E<sub>k</sub> = ½ m v² = 806 J."
        },
        {
         "t": "eq",
         "h": "W<sub>vinsj</sub> = F · s = 7060 N · 23,2 m = 164 kJ"
        },
        {
         "t": "tx",
         "h": "Kontroll: 70,6 kJ + 92,3 kJ + 0,806 kJ = 164 kJ."
        },
        {
         "t": "eq",
         "h": "P = W / t = 164 000 J / 40 s = 4,09 kW"
        },
        {
         "t": "tx",
         "h": "Pass på prefiksene: i løsningsforslaget til eksamen 2025 står svarene i c) som 245 MJ og 537 MJ, men med 500 kg og 50 m blir det 245 kJ og 537 kJ."
        }
       ],
       "svar": "ΔE<sub>p</sub> = 70,6 kJ, W<sub>friksjon</sub> = 92,3 kJ, W<sub>vinsj</sub> = 164 kJ, P = 4,09 kW",
       "figur": null
      }
     ]
    },
    {
     "nr": 3,
     "tittel": "Tau i vinkel over slippen",
     "niva": "Middels",
     "intro": "En jolle med masse 150 kg dras opp en slipp som heller 12°. Den kinetiske friksjonskoeffisienten er μ<sub>k</sub> = 0,30. Tauet danner 20° med slippen, og jolla dras med konstant fart.",
     "figur": "trening/fig/k3.svg",
     "figurAlt": "Jolle på en slipp med tau som trekker 20 grader over slippen",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Tegn kreftene på jolla. Dekomponer snorkraften S i en komponent langs slippen og en normalt på slippen.",
       "hint": "Vinkelen mellom S og slippen er 20°, så komponenten langs slippen har cos.",
       "steg": [
        {
         "t": "tx",
         "h": "Kreftene er G (loddrett ned), N (normalt ut fra slippen), friksjonen R<sub>k</sub> (ned langs slippen) og snorkraften S."
        },
        {
         "t": "eq",
         "h": "S<sub>x</sub> = S cos 20° = 0,940 S   (langs slippen)"
        },
        {
         "t": "eq",
         "h": "S<sub>y</sub> = S sin 20° = 0,342 S   (normalt ut fra slippen)"
        }
       ],
       "svar": "S<sub>x</sub> = S cos 20° = 0,940 S, S<sub>y</sub> = S sin 20° = 0,342 S",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Skriv normalkraften N uttrykt ved S. Hvorfor blir N mindre enn G<sub>y</sub>?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "G<sub>y</sub> = m g cos 12° = 150 kg · 9,81 m/s² · 0,978 = 1440 N"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = N + S sin 20° − G<sub>y</sub> = 0 ⇒ N = G<sub>y</sub> − S sin 20°"
        },
        {
         "t": "tx",
         "h": "Tauet løfter litt i jolla, så slippen trenger ikke bære hele G<sub>y</sub>. Mindre N gir også mindre friksjon."
        }
       ],
       "svar": "N = G<sub>y</sub> − S sin 20° = 1440 N − 0,342 S",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor må S være?",
       "hint": "Sett inn N fra b) i ΣF<sub>x</sub> = 0, og samle alle ledd med S på én side.",
       "steg": [
        {
         "t": "eq",
         "h": "G<sub>x</sub> = m g sin 12° = 306 N"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = S cos 20° − G<sub>x</sub> − μ<sub>k</sub> N = 0"
        },
        {
         "t": "eq",
         "h": "S cos 20° − G<sub>x</sub> − μ<sub>k</sub>(G<sub>y</sub> − S sin 20°) = 0"
        },
        {
         "t": "eq",
         "h": "S = (G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub>) / (cos 20° + μ<sub>k</sub> sin 20°) = 738 N / 1,042 = 708 N"
        },
        {
         "t": "tx",
         "h": "Da er N = 1200 N og friksjonen μ<sub>k</sub> N = 359 N."
        }
       ],
       "svar": "S = 708 N",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Hvor stor kraft trengs hvis tauet er parallelt med slippen? Ved hvilken vinkel med slippen blir snorkraften minst?",
       "hint": "Skriv S som funksjon av vinkelen β og finn når nevneren er størst.",
       "steg": [
        {
         "t": "eq",
         "h": "Parallelt tau: S = G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub> = 738 N"
        },
        {
         "t": "tx",
         "h": "Generelt er S(β) = (G<sub>x</sub> + μ<sub>k</sub> G<sub>y</sub>) / (cos β + μ<sub>k</sub> sin β). S er minst når nevneren er størst:"
        },
        {
         "t": "eq",
         "h": "d/dβ (cos β + μ<sub>k</sub> sin β) = −sin β + μ<sub>k</sub> cos β = 0 ⇒ tan β = μ<sub>k</sub>"
        },
        {
         "t": "eq",
         "h": "β = arctan 0,30 = 16,7°,   S<sub>min</sub> = 738 N / √(1 + μ<sub>k</sub>²) = 707 N"
        },
        {
         "t": "tx",
         "h": "Å trekke litt oppover lønner seg altså, men gevinsten er liten."
        }
       ],
       "svar": "Parallelt: 738 N. Minst ved β = 16,7° med S = 707 N",
       "figur": null
      }
     ]
    },
    {
     "nr": 4,
     "tittel": "Kasse som sklir ned ferjerampa",
     "niva": "Middels",
     "intro": "En kasse med masse 400 kg blir satt fra seg på en ferjerampe som heller 18°. Rampa er 9,0 m lang. Mellom kassen og rampa er μ<sub>s</sub> = 0,30 og μ<sub>k</sub> = 0,22.",
     "figur": "trening/fig/k4.svg",
     "figurAlt": "Kasse på en ferjerampe som heller 18 grader",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Vil kassen begynne å gli av seg selv når den slippes i ro øverst på rampa?",
       "hint": "Sammenlign G<sub>x</sub> med μ<sub>s</sub> N, eller tan θ med μ<sub>s</sub>.",
       "steg": [
        {
         "t": "eq",
         "h": "G<sub>x</sub> = m g sin 18° = 1210 N"
        },
        {
         "t": "eq",
         "h": "N = G<sub>y</sub> = m g cos 18° = 3730 N,   R<sub>s,max</sub> = μ<sub>s</sub> N = 1120 N"
        },
        {
         "t": "tx",
         "h": "G<sub>x</sub> er større enn den største friksjonen, så kassen glir."
        },
        {
         "t": "tx",
         "h": "Raskere sjekk: kassen glir når tan θ &gt; μ<sub>s</sub>. Her er tan 18° = 0,325 &gt; 0,30."
        }
       ],
       "svar": "Ja: G<sub>x</sub> = 1210 N er større enn μ<sub>s</sub> N = 1120 N",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn akselerasjonen nedover rampa.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = G<sub>x</sub> − μ<sub>k</sub> N = m a"
        },
        {
         "t": "eq",
         "h": "a = (G<sub>x</sub> − μ<sub>k</sub> N) / m = (1210 N − 821 N) / 400 kg = 0,979 m/s²"
        },
        {
         "t": "tx",
         "h": "Det samme blir a = g(sin θ − μ<sub>k</sub> cos θ), som viser at massen ikke spiller noen rolle."
        }
       ],
       "svar": "a = 0,979 m/s²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor fart har kassen nederst på rampa?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v² = v<sub>0</sub>² + 2 a s ⇒ v = √(2 · 0,979 m/s² · 9,0 m) = 4,20 m/s"
        }
       ],
       "svar": "v = 4,20 m/s",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Sett opp et energiregnskap: hvor mye potensiell energi tapes, hvor mye blir kinetisk energi, og hvor mye går til friksjonsarbeid?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "h = L sin 18° = 9,0 m · 0,309 = 2,78 m"
        },
        {
         "t": "eq",
         "h": "ΔE<sub>p</sub> = m g h = 10,9 kJ"
        },
        {
         "t": "eq",
         "h": "E<sub>k</sub> = ½ m v² = ½ · 400 kg · (4,20 m/s)² = 3,52 kJ"
        },
        {
         "t": "eq",
         "h": "W<sub>friksjon</sub> = μ<sub>k</sub> N L = 821 N · 9,0 m = 7,39 kJ"
        },
        {
         "t": "tx",
         "h": "Kontroll: 3,52 kJ + 7,39 kJ = 10,9 kJ = ΔE<sub>p</sub>."
        }
       ],
       "svar": "ΔE<sub>p</sub> = 10,9 kJ, E<sub>k</sub> = 3,52 kJ, W<sub>friksjon</sub> = 7,39 kJ",
       "figur": null
      }
     ]
    },
    {
     "nr": 5,
     "tittel": "Last på dekk når skipet krenger",
     "niva": "Middels",
     "intro": "En kasse med masse 650 kg står på dekk. Mellom kassen og dekket er μ<sub>s</sub> = 0,40 og μ<sub>k</sub> = 0,30. Når skipet krenger, blir dekket et skråplan.",
     "figur": "trening/fig/k5.svg",
     "figurAlt": "Kasse på et dekk som heller 30 grader",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Ved hvilken krengningsvinkel begynner en usikret kasse å gli?",
       "hint": "Sett G<sub>x</sub> = μ<sub>s</sub> N og del på m g cos θ.",
       "steg": [
        {
         "t": "tx",
         "h": "Kassen begynner å gli når G<sub>x</sub> blir like stor som den største statiske friksjonen:"
        },
        {
         "t": "eq",
         "h": "m g sin θ = μ<sub>s</sub> m g cos θ ⇒ tan θ = μ<sub>s</sub>"
        },
        {
         "t": "eq",
         "h": "θ = arctan 0,40 = 21,8°"
        },
        {
         "t": "tx",
         "h": "Massen faller bort: det gjelder både lette og tunge kasser."
        }
       ],
       "svar": "θ = 21,8°",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Skipet krenger 30°. Kassen er surret med en strapp parallelt med dekket. Hvor stor kraft må strappen minst holde?",
       "hint": "Strapp og friksjon virker begge oppover dekket.",
       "steg": [
        {
         "t": "tx",
         "h": "Strappen må ta det friksjonen ikke klarer. Den minste kraften får vi når den statiske friksjonen er maksimal:"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = F + μ<sub>s</sub> N − G<sub>x</sub> = 0 ⇒ F = m g (sin 30° − μ<sub>s</sub> cos 30°)"
        },
        {
         "t": "eq",
         "h": "F = 650 kg · 9,81 m/s² · (0,500 − 0,346) = 979 N"
        }
       ],
       "svar": "F = 979 N",
       "figur": null
      },
      {
       "b": "c",
       "s": true,
       "q": "Strappen ryker ved 30° krengning. Hvor stor fart har kassen etter å ha glidd 3,0 m langs dekket?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "a = g (sin 30° − μ<sub>k</sub> cos 30°) = 9,81 · (0,500 − 0,260) = 2,36 m/s²"
        },
        {
         "t": "eq",
         "h": "v = √(2 a s) = √(2 · 2,36 m/s² · 3,0 m) = 3,76 m/s"
        },
        {
         "t": "tx",
         "h": "I virkeligheten krenger skipet frem og tilbake, men dette gir et inntrykk av hvor fort usikret last kommer i fart."
        }
       ],
       "svar": "a = 2,36 m/s², v = 3,76 m/s",
       "figur": null
      }
     ]
    },
    {
     "nr": 6,
     "tittel": "Kasse og lodd over en trinse",
     "niva": "Stjernenivå (*)",
     "intro": "En kasse på 60 kg står på et skråplan som heller 30°. Et tau går fra kassen over en friksjonsfri trinse øverst på planet til et lodd på 50 kg som henger fritt. Mellom kassen og planet er μ<sub>s</sub> = 0,35 og μ<sub>k</sub> = 0,25. Systemet holdes i ro og slippes.",
     "figur": "trening/fig/k6.svg",
     "figurAlt": "Kasse på skråplan koblet til et hengende lodd over en trinse",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Begynner systemet å bevege seg? Hvilken vei?",
       "hint": "Sammenlign m<sub>2</sub> g med G<sub>1x</sub> + μ<sub>s</sub> N<sub>1</sub>.",
       "steg": [
        {
         "t": "tx",
         "h": "Loddet drar i kassen med sin tyngde, og kassen holdes igjen av G<sub>x</sub> og friksjonen:"
        },
        {
         "t": "eq",
         "h": "m<sub>2</sub> g = 490 N"
        },
        {
         "t": "eq",
         "h": "G<sub>1x</sub> + μ<sub>s</sub> N<sub>1</sub> = 294 N + 0,35 · 510 N = 473 N"
        },
        {
         "t": "tx",
         "h": "Loddet trekker hardere enn det som holder igjen, så loddet går ned og kassen opp."
        }
       ],
       "svar": "Ja, loddet går ned: 490 N &gt; 473 N",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn akselerasjonen.",
       "hint": "Skriv én likning for loddet og én for kassen, og legg dem sammen.",
       "steg": [
        {
         "t": "tx",
         "h": "Newtons 2. lov for hvert legeme, med S som snordrag:"
        },
        {
         "t": "eq",
         "h": "Lodd: m<sub>2</sub> g − S = m<sub>2</sub> a"
        },
        {
         "t": "eq",
         "h": "Kasse: S − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub> = m<sub>1</sub> a"
        },
        {
         "t": "tx",
         "h": "Legg sammen likningene, så forsvinner S:"
        },
        {
         "t": "eq",
         "h": "a = (m<sub>2</sub> g − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub>) / (m<sub>1</sub> + m<sub>2</sub>) = (490 N − 294 N − 127 N) / 110 kg = 0,625 m/s²"
        }
       ],
       "svar": "a = 0,625 m/s²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stort er snordraget?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "S = m<sub>2</sub>(g − a) = 50 kg · (9,81 − 0,625) m/s² = 459 N"
        },
        {
         "t": "tx",
         "h": "Kontroll med kassen: S − G<sub>1x</sub> − μ<sub>k</sub> N<sub>1</sub> = 37,5 N = m<sub>1</sub> a = 37,5 N."
        },
        {
         "t": "tx",
         "h": "Snordraget er mindre enn tyngden til loddet, ellers ville ikke loddet akselerert nedover."
        }
       ],
       "svar": "S = 459 N",
       "figur": null
      }
     ]
    }
   ]
  },
  {
   "id": "statikk",
   "tittel": "Statikk og likevekt",
   "kort": "Bjelker, bommer, stiger og velting",
   "intro": "Likevekt for stive legemer: fritt-legeme-diagram, kraft- og momentlikevekt, opplagerkrefter, wirer og velting.",
   "formler": [
    "Likevekt: ΣF<sub>x</sub> = 0,   ΣF<sub>y</sub> = 0,   Στ = 0 om hvilket som helst punkt",
    "Dreiemoment: τ = F · a, der a er armen (vinkelrett avstand fra punktet til kraftens virkningslinje)",
    "τ = r F sin β, der β er vinkelen mellom r og F",
    "Kraftpar: τ = F · a",
    "Mekanisk spenning: σ = F<sub>N</sub> / A",
    "Fast lager: to ukjente (A<sub>x</sub>, A<sub>y</sub>). Rullelager og glatt flate: én, vinkelrett på flaten. Wire og tau: langs tauet."
   ],
   "metode": [
    "Tegn et fritt-legeme-diagram med alle laster, egenvekten i tyngdepunktet og alle opplagerkrefter.",
    "Ta moment om punktet der flest ukjente krefter angriper. Da forsvinner de fra likningen.",
    "Bruk ΣF<sub>x</sub> = 0 og ΣF<sub>y</sub> = 0 for resten.",
    "Kontroller med moment om et annet punkt.",
    "Et negativt svar betyr at kraften peker motsatt vei av det du antok."
   ],
   "oppgaver": [
    {
     "nr": 1,
     "tittel": "Landgang på to opplegg",
     "niva": "Grunnleggende",
     "intro": "En landgang er 6,0 m lang og hviler på et fast lager A i den ene enden og et rullelager B i den andre. Den veier 1,2 kN med tyngdepunktet på midten. To personer står 1,5 m og 4,5 m fra A og belaster med 2,0 kN og 3,0 kN.",
     "figur": "trening/fig/s1.svg",
     "figurAlt": "Bjelke på et fast lager og et rullelager med to punktlaster og egenvekt",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Tegn et fritt-legeme-diagram. Finn kraften fra lageret B ved å ta moment om A.",
       "hint": "Velg momentpunktet der en ukjent kraft angriper. Da forsvinner den fra likningen.",
       "steg": [
        {
         "t": "tx",
         "h": "Kreftene er de to lastene, egenvekten i midten og lagerkreftene A og B (begge loddrett, fordi ingen laster er horisontale)."
        },
        {
         "t": "tx",
         "h": "Moment om A: A har ingen arm og forsvinner fra likningen. Med klokka positivt:"
        },
        {
         "t": "eq",
         "h": "Στ<sub>A</sub> = 2,0 · 1,5 + 1,2 · 3,0 + 3,0 · 4,5 − B · 6,0 = 0"
        },
        {
         "t": "eq",
         "h": "B = (3,00 + 3,60 + 13,5) kN·m / 6,0 m = 3,35 kN"
        }
       ],
       "svar": "B = 3,35 kN",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn kraften fra lageret A.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = A + B − 2,0 − 1,2 − 3,0 = 0 ⇒ A = 6,2 kN − 3,35 kN = 2,85 kN"
        },
        {
         "t": "tx",
         "h": "ΣF<sub>x</sub> = 0 gir A<sub>x</sub> = 0, siden ingen krefter virker horisontalt."
        }
       ],
       "svar": "A = 2,85 kN (loddrett opp)",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Kontroller svaret ved å ta moment om B.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Στ<sub>B</sub> = A · 6,0 − 2,0 · 4,5 − 1,2 · 3,0 − 3,0 · 1,5 = 0"
        },
        {
         "t": "eq",
         "h": "A = (9,00 + 3,60 + 4,50) kN·m / 6,0 m = 2,85 kN"
        },
        {
         "t": "tx",
         "h": "Samme svar. En slik kontroll tar ett minutt og fanger opp de fleste fortegnsfeil."
        }
       ],
       "svar": "A = 2,85 kN (stemmer)",
       "figur": null
      }
     ]
    },
    {
     "nr": 2,
     "tittel": "Planke over kaikanten",
     "niva": "Middels",
     "intro": "En planke er 5,0 m lang og veier 600 N, med tyngdepunktet på midten. Den ligger løst på to klosser: A helt i enden og B 3,0 m fra A, slik at 2,0 m stikker ut over kaikanten. En person på 800 N går utover planken.",
     "figur": "trening/fig/s2.svg",
     "figurAlt": "Planke på to klosser som stikker ut over kaikanten",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Personen står 3,2 m fra A. Finn kreftene fra klossene A og B.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Στ<sub>A</sub> = B · 3,0 − 600 N · 2,5 − 800 N · 3,2 = 0"
        },
        {
         "t": "eq",
         "h": "B = (1500 + 2560) N·m / 3,0 m = 1350 N"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = 0 ⇒ A = 1400 N − 1350 N = 47 N"
        },
        {
         "t": "tx",
         "h": "A er bare så vidt positiv: planken er nær ved å vippe."
        }
       ],
       "svar": "A = 47 N, B = 1350 N",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor langt ut kan personen gå før planken vipper?",
       "hint": "Rett før planken vipper, er kraften fra A lik null.",
       "steg": [
        {
         "t": "tx",
         "h": "Når planken akkurat vipper, løfter den seg fra A, og A = 0. Ta moment om B:"
        },
        {
         "t": "eq",
         "h": "800 N · (x − 3,0) = 600 N · (3,0 − 2,5)"
        },
        {
         "t": "eq",
         "h": "x − 3,0 = 300 N·m / 800 N = 0,375 m ⇒ x = 3,375 m"
        }
       ],
       "svar": "3,375 m fra A, altså 0,375 m utenfor B",
       "figur": null
      },
      {
       "b": "c",
       "s": true,
       "q": "Planken boltes fast i A. Personen står helt ytterst. Hvor stor kraft må bolten ta opp, og i hvilken retning?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Στ<sub>A</sub> = B · 3,0 − 600 N · 2,5 − 800 N · 5,0 = 0 ⇒ B = 1830 N"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = 0 ⇒ A = 1400 N − 1830 N = −433 N"
        },
        {
         "t": "tx",
         "h": "Negativt fortegn betyr at kraften peker motsatt av det vi antok. Bolten må trekke planken ned."
        }
       ],
       "svar": "A = 433 N, rettet nedover (bolten holder planken nede)",
       "figur": null
      }
     ]
    },
    {
     "nr": 3,
     "tittel": "Lastebom med wire",
     "niva": "Middels",
     "intro": "En horisontal lastebom er 4,0 m lang og hengslet i skottet i A. En wire går fra tuppen av bommen til skottet 3,0 m over A. Bommen veier 500 N med tyngdepunktet på midten, og en last på 2,0 kN henger i tuppen.",
     "figur": "trening/fig/s3.svg",
     "figurAlt": "Lastebom hengslet i et skott med en wire fra tuppen opp til skottet",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stor vinkel danner wiren med bommen?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "tan v = 3,0 / 4,0 ⇒ v = 36,9°   (sin v = 0,60, cos v = 0,80)"
        }
       ],
       "svar": "v = 36,9°",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn snorkraften S i wiren.",
       "hint": "Bare den delen av S som står vinkelrett på bommen gir moment om A.",
       "steg": [
        {
         "t": "tx",
         "h": "Ta moment om A, så forsvinner den ukjente hengselkraften. Armen til S er L sin v (avstanden fra A til virkningslinjen):"
        },
        {
         "t": "eq",
         "h": "S sin v · 4,0 = 500 N · 2,0 + 2000 N · 4,0"
        },
        {
         "t": "eq",
         "h": "S = 9000 N·m / (0,60 · 4,0 m) = 3750 N"
        }
       ],
       "svar": "S = 3750 N",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Finn kraften fra hengselet på bommen: komponentene, størrelsen og retningen.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = A<sub>x</sub> − S cos v = 0 ⇒ A<sub>x</sub> = 3750 N · 0,80 = 3000 N"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = A<sub>y</sub> + S sin v − 500 N − 2000 N = 0 ⇒ A<sub>y</sub> = 2500 N − 2250 N = 250 N"
        },
        {
         "t": "eq",
         "h": "A = √(A<sub>x</sub>² + A<sub>y</sub>²) = 3010 N,   4,8° over horisontalen"
        },
        {
         "t": "tx",
         "h": "Wiren drar bommen inn mot skottet, så skottet må presse bommen ut. Det meste av lasten bæres av wiren."
        }
       ],
       "svar": "A<sub>x</sub> = 3000 N (ut fra skottet), A<sub>y</sub> = 250 N (opp), A = 3010 N",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Wiren har diameter 8,0 mm. Hvor stor er den mekaniske spenningen i wiren?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "A<sub>wire</sub> = π r² = π · (4,0·10⁻³ m)² = 5,03·10⁻⁵ m²"
        },
        {
         "t": "eq",
         "h": "σ = F<sub>N</sub> / A = 3750 N / 5,03·10⁻⁵ m² = 7,46·10⁷ Pa = 74,6 MPa"
        }
       ],
       "svar": "σ = 74,6 MPa",
       "figur": null
      }
     ]
    },
    {
     "nr": 4,
     "tittel": "Stige mot et skott",
     "niva": "Stjernenivå (*)",
     "intro": "En stige er 5,0 m lang og har masse 15 kg med tyngdepunktet på midten. Den lener mot et glatt skott (ingen friksjon der) og danner 65° med dekket. Mellom foten og dekket er μ<sub>s</sub> = 0,40. En person på 80 kg står 3,0 m oppe langs stigen.",
     "figur": "trening/fig/s4.svg",
     "figurAlt": "Stige som lener mot et skott",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvilke krefter virker på stigen? Tegn dem.",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Ved skottet er det ingen friksjon, så kraften der er bare en normalkraft N<sub>s</sub>, vannrett ut fra skottet."
        },
        {
         "t": "tx",
         "h": "Ved foten virker normalkraften N<sub>d</sub> loddrett opp og friksjonen R langs dekket, inn mot skottet (stigen vil skli ut)."
        },
        {
         "t": "tx",
         "h": "Tyngden til stigen virker på midten, og tyngden til personen der personen står."
        }
       ],
       "svar": "Toppen: N<sub>s</sub> vannrett ut fra skottet. Foten: N<sub>d</sub> loddrett opp og friksjonen R vannrett mot skottet. I tillegg tyngdene.",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn normalkraften fra dekket og fra skottet.",
       "hint": "Moment om foten fjerner både N<sub>d</sub> og friksjonen.",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = N<sub>d</sub> − (m<sub>s</sub> + m<sub>p</sub>) g = 0 ⇒ N<sub>d</sub> = 95 kg · 9,81 m/s² = 932 N"
        },
        {
         "t": "tx",
         "h": "Ta moment om foten. Armen til en loddrett kraft er den vannrette avstanden, og armen til N<sub>s</sub> er høyden til toppen:"
        },
        {
         "t": "eq",
         "h": "N<sub>s</sub> · L sin 65° = m<sub>s</sub> g · (L/2) cos 65° + m<sub>p</sub> g · d cos 65°"
        },
        {
         "t": "eq",
         "h": "N<sub>s</sub> · 4,53 m = 155 N·m + 995 N·m ⇒ N<sub>s</sub> = 254 N"
        }
       ],
       "svar": "N<sub>d</sub> = 932 N, N<sub>s</sub> = 254 N",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor friksjon trengs i foten? Blir stigen stående?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = R − N<sub>s</sub> = 0 ⇒ R = 254 N"
        },
        {
         "t": "eq",
         "h": "R<sub>max</sub> = μ<sub>s</sub> N<sub>d</sub> = 0,40 · 932 N = 373 N"
        },
        {
         "t": "tx",
         "h": "Friksjonen som trengs, er mindre enn den største mulige, så stigen står."
        }
       ],
       "svar": "R = 254 N, og maks friksjon er 373 N: stigen står",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Hvor langt opp langs stigen kan personen gå før stigen sklir?",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Stigen sklir når friksjonen som trengs, blir μ<sub>s</sub> N<sub>d</sub>. Da er N<sub>s</sub> = R<sub>max</sub>:"
        },
        {
         "t": "eq",
         "h": "R<sub>max</sub> · L sin 65° = m<sub>s</sub> g (L/2) cos 65° + m<sub>p</sub> g d cos 65°"
        },
        {
         "t": "eq",
         "h": "d = (1689 − 155,5) N·m / 331,7 N = 4,62 m"
        },
        {
         "t": "tx",
         "h": "Jo høyere personen står, jo større blir N<sub>s</sub>, og jo mer friksjon trengs i foten."
        }
       ],
       "svar": "d = 4,62 m (av 5,0 m)",
       "figur": null
      }
     ]
    },
    {
     "nr": 5,
     "tittel": "Container i vind: glir eller velter?",
     "niva": "Middels",
     "intro": "En container har masse 2,5 tonn, er 2,4 m bred og 2,6 m høy, med tyngdepunktet i midten. Den står usikret på dekk med μ<sub>s</sub> = 0,50. Vinden gir en vannrett kraft F som vi tenker oss angriper 1,3 m over dekket.",
     "figur": "trening/fig/s5.svg",
     "figurAlt": "Container med vindkraft fra siden",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stor må vindkraften være før containeren begynner å gli?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "N = m g = 24,5 kN"
        },
        {
         "t": "eq",
         "h": "F = μ<sub>s</sub> N = 0,50 · 24,5 kN = 12,3 kN"
        }
       ],
       "svar": "F = 12,3 kN",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Containeren står mot en stoppekloss og kan ikke gli. Hvor stor vindkraft trengs for å velte den om kanten K?",
       "hint": "Armen til tyngden er den vannrette avstanden fra K til tyngdepunktet: halve bredden.",
       "steg": [
        {
         "t": "tx",
         "h": "Når containeren akkurat vipper, hviler hele tyngden på kanten K. Ta moment om K:"
        },
        {
         "t": "eq",
         "h": "F · 1,3 m = m g · 1,2 m"
        },
        {
         "t": "eq",
         "h": "F = 24,5 kN · 1,2 / 1,3 = 22,6 kN"
        }
       ],
       "svar": "F = 22,6 kN",
       "figur": null
      },
      {
       "b": "c",
       "s": true,
       "q": "Hva skjer først uten stoppekloss? Hvor høyt over dekket må vindkraften angripe for at containeren skal velte før den glir?",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Gliding krever 12,3 kN, velting 22,6 kN. Containeren glir først."
        },
        {
         "t": "tx",
         "h": "Velting kommer før gliding hvis vippekraften er minst:"
        },
        {
         "t": "eq",
         "h": "m g · (b/2) / h<sub>F</sub> &lt; μ<sub>s</sub> m g ⇒ h<sub>F</sub> &gt; b / (2 μ<sub>s</sub>)"
        },
        {
         "t": "eq",
         "h": "h<sub>F</sub> &gt; 2,4 m / (2 · 0,50) = 2,4 m"
        },
        {
         "t": "tx",
         "h": "Massen faller bort. Høye, smale kolli velter lettere enn de glir."
        }
       ],
       "svar": "Den glir først (12,3 kN &lt; 22,6 kN). Den velter først hvis kraften angriper over 2,4 m",
       "figur": null
      }
     ]
    },
    {
     "nr": 6,
     "tittel": "Bjelke med en skrå kraft",
     "niva": "Middels",
     "intro": "En bjelke er 4,0 m lang med et fast lager i A og et rullelager i B. Den belastes med F<sub>1</sub> = 3,0 kN loddrett 1,0 m fra A, og med F<sub>2</sub> = 2,0 kN 3,0 m fra A. F<sub>2</sub> danner 60° med bjelken, som figuren viser. Se bort fra vekten til bjelken.",
     "figur": "trening/fig/s6.svg",
     "figurAlt": "Bjelke med en loddrett og en skrå kraft",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Dekomponer F<sub>2</sub> i en vannrett og en loddrett komponent.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "F<sub>2x</sub> = F<sub>2</sub> cos 60° = 2,0 kN · 0,50 = 1,00 kN"
        },
        {
         "t": "eq",
         "h": "F<sub>2y</sub> = F<sub>2</sub> sin 60° = 2,0 kN · 0,866 = 1,73 kN"
        }
       ],
       "svar": "F<sub>2x</sub> = 1,00 kN (mot høyre), F<sub>2y</sub> = 1,73 kN (ned)",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn kraften fra rullelageret B.",
       "hint": "Bare den loddrette komponenten av F<sub>2</sub> gir moment om A.",
       "steg": [
        {
         "t": "tx",
         "h": "Et rullelager kan bare gi en kraft vinkelrett på underlaget, altså loddrett. Ta moment om A. F<sub>2x</sub> går gjennom bjelkeaksen og gir ikke moment:"
        },
        {
         "t": "eq",
         "h": "B · 4,0 = 3,0 · 1,0 + 1,73 · 3,0 ⇒ B = 8,20 kN·m / 4,0 m = 2,05 kN"
        }
       ],
       "svar": "B = 2,05 kN (opp)",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Finn kraften fra det faste lageret A: komponentene, størrelsen og retningen.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ΣF<sub>x</sub> = F<sub>2x</sub> − A<sub>x</sub> = 0 ⇒ A<sub>x</sub> = 1,00 kN (mot venstre)"
        },
        {
         "t": "eq",
         "h": "ΣF<sub>y</sub> = A<sub>y</sub> + B − F<sub>1</sub> − F<sub>2y</sub> = 0 ⇒ A<sub>y</sub> = 4,73 − 2,05 = 2,68 kN"
        },
        {
         "t": "eq",
         "h": "A = √(A<sub>x</sub>² + A<sub>y</sub>²) = 2,86 kN,   arctan(A<sub>y</sub> / A<sub>x</sub>) = 69,6°"
        },
        {
         "t": "tx",
         "h": "Hele den vannrette lasten må tas av det faste lageret, fordi rullelageret ikke kan ta vannrette krefter."
        }
       ],
       "svar": "A<sub>x</sub> = 1,00 kN mot venstre, A<sub>y</sub> = 2,68 kN opp, A = 2,86 kN (69,6° over horisontalen)",
       "figur": null
      }
     ]
    }
   ]
  },
  {
   "id": "hydro",
   "tittel": "Hydrodynamikk",
   "kort": "Bernoulli, kontinuitet, trykk og oppdrift",
   "intro": "Strømning og trykk: kontinuitetslikningen, Bernoullis likning, trykkfallsmåling, utstrømning, pumper, oppdrift og fartslogg.",
   "formler": [
    "p = F / A,   p = p<sub>0</sub> + ρ g d",
    "q = ΔV / Δt = A v,   A<sub>1</sub> v<sub>1</sub> = A<sub>2</sub> v<sub>2</sub>",
    "Bernoulli: p + ½ρv² + ρ g h = konstant langs en strømlinje",
    "Trykkfallsmåling: q = A<sub>2</sub> √(2Δp / ((1 − r<sub>A</sub>²) ρ)),   r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub>",
    "Oppdrift: F<sub>B</sub> = ρ<sub>v</sub> V<sub>v</sub> g",
    "Utstrømning fra et hull h under overflaten: v = √(2 g h)",
    "Areal av sirkel: A = π r² = π d² / 4.   1 L = 10⁻³ m³"
   ],
   "metode": [
    "Regn om til SI-enheter: mm → m, L → m³, L/min → m³/s.",
    "Finn farten fra q = A v.",
    "Velg to punkter langs strømmen og skriv Bernoulli mellom dem. I en fri stråle og på en fri overflate er p = p<sub>0</sub>. I en stor tank er v ≈ 0.",
    "Er p<sub>0</sub> med på begge sider, kan du regne med overtrykk (p − p<sub>0</sub>).",
    "Sjekk svaret: er farten og trykket rimelige for situasjonen?"
   ],
   "oppgaver": [
    {
     "nr": 1,
     "tittel": "Brannslange med dyse",
     "niva": "Grunnleggende",
     "intro": "En brannslange har indre diameter 64 mm, og dysen har diameter 22 mm ved åpningen. Volumstrømmen er 500 L/min ferskvann (ρ = 1000 kg/m³).",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Regn om volumstrømmen til m³/s. Finn farten i slangen og ut av dysen.",
       "hint": "1 L = 10⁻³ m³ og 1 min = 60 s. q = A v.",
       "steg": [
        {
         "t": "eq",
         "h": "q = 500 L/min = 500 · 10⁻³ m³ / 60 s = 8,33·10⁻³ m³/s"
        },
        {
         "t": "eq",
         "h": "A<sub>1</sub> = π d²/4 = π · (0,064 m)² / 4 = 3,22·10⁻³ m²   ⇒ v<sub>1</sub> = q / A<sub>1</sub> = 2,59 m/s"
        },
        {
         "t": "eq",
         "h": "A<sub>2</sub> = π · (0,022 m)² / 4 = 3,80·10⁻⁴ m²   ⇒ v<sub>2</sub> = q / A<sub>2</sub> = 21,9 m/s"
        }
       ],
       "svar": "q = 8,33·10⁻³ m³/s, v<sub>1</sub> = 2,59 m/s, v<sub>2</sub> = 21,9 m/s",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor stort overtrykk må det være i slangen rett før dysen? Dysen er vannrett, og strålen går ut i friluft.",
       "hint": "Bernoulli med samme høyde: p + ½ρv² er lik i begge punktene.",
       "steg": [
        {
         "t": "tx",
         "h": "Bernoulli mellom punkt 1 i slangen og punkt 2 i strålen, i samme høyde. I strålen er trykket lik lufttrykket p<sub>0</sub>:"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> + ½ρv<sub>1</sub>² = p<sub>0</sub> + ½ρv<sub>2</sub>²"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> − p<sub>0</sub> = ½ρ(v<sub>2</sub>² − v<sub>1</sub>²) = ½ · 1000 · (21,9² − 2,59²) Pa = 237 kPa"
        }
       ],
       "svar": "p<sub>1</sub> − p<sub>0</sub> = 237 kPa (omtrent 2,4 bar)",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor høyt kan strålen nå hvis den rettes rett opp? Se bort fra luftmotstand.",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Bernoulli fra dyseåpningen (fart v<sub>2</sub>) til toppen av strålen (fart 0), med p<sub>0</sub> begge steder:"
        },
        {
         "t": "eq",
         "h": "½ρv<sub>2</sub>² = ρ g h ⇒ h = v<sub>2</sub>² / (2g) = (21,9 m/s)² / (2 · 9,81 m/s²) = 24,5 m"
        }
       ],
       "svar": "h = 24,5 m",
       "figur": null
      }
     ]
    },
    {
     "nr": 2,
     "tittel": "Venturimåler i kjølevannsrøret",
     "niva": "Middels",
     "intro": "I et kjølevannsrør med diameter 150 mm sitter en venturimåler der røret snevres inn til 75 mm. Det strømmer sjøvann (ρ = 1025 kg/m³), og trykkfallet mellom røret og innsnevringen er Δp = 12,0 kPa.",
     "figur": "trening/fig/h2.svg",
     "figurAlt": "Venturimåler med trykkuttak før og i innsnevringen",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn arealforholdet r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub> og arealet A<sub>2</sub>.",
       "hint": "Arealet går som diameteren i andre: halv diameter gir en firedel av arealet.",
       "steg": [
        {
         "t": "eq",
         "h": "r<sub>A</sub> = A<sub>2</sub> / A<sub>1</sub> = (d<sub>2</sub> / d<sub>1</sub>)² = (75 / 150)² = 0,250"
        },
        {
         "t": "eq",
         "h": "A<sub>2</sub> = π · (0,0750 m)² / 4 = 4,42·10⁻³ m²"
        }
       ],
       "svar": "r<sub>A</sub> = 0,250, A<sub>2</sub> = 4,42·10⁻³ m²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn volumstrømmen. Oppgi svaret i L/s og m³/h.",
       "hint": "Formelen for trykkfallsmåling står i formelsamlingen.",
       "steg": [
        {
         "t": "eq",
         "h": "q = A<sub>2</sub> √(2Δp / ((1 − r<sub>A</sub>²) ρ))"
        },
        {
         "t": "eq",
         "h": "q = 4,42·10⁻³ m² · √(2 · 12 000 Pa / ((1 − 0,250²) · 1025 kg/m³)) = 4,42·10⁻³ m² · 5,00 m/s = 2,21·10⁻² m³/s"
        },
        {
         "t": "eq",
         "h": "q = 22,1 L/s = 79,5 m³/h"
        }
       ],
       "svar": "q = 22,1 L/s = 79,5 m³/h",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Vis at Bernoullis likning og kontinuitetslikningen gir samme trykkfall.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v<sub>2</sub> = q / A<sub>2</sub> = 5,00 m/s,   v<sub>1</sub> = q / A<sub>1</sub> = 1,25 m/s   (v<sub>2</sub> = 4 v<sub>1</sub>)"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> + ½ρv<sub>1</sub>² = p<sub>2</sub> + ½ρv<sub>2</sub>² ⇒ Δp = ½ρ(v<sub>2</sub>² − v<sub>1</sub>²)"
        },
        {
         "t": "eq",
         "h": "Δp = ½ · 1025 · (5,00² − 1,25²) Pa = 12,0 kPa"
        },
        {
         "t": "tx",
         "h": "Formelen for trykkfallsmåling er nettopp Bernoulli og kontinuitetslikningen satt sammen og løst for q."
        }
       ],
       "svar": "½ρ(v<sub>2</sub>² − v<sub>1</sub>²) = 12,0 kPa, som stemmer",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Hva blir trykkfallet hvis volumstrømmen dobles?",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Fra formelen er q proporsjonal med √Δp, så Δp er proporsjonal med q²."
        },
        {
         "t": "eq",
         "h": "Δp<sub>ny</sub> = 2² · 12,0 kPa = 48,0 kPa"
        }
       ],
       "svar": "Δp = 48,0 kPa (fire ganger så stort)",
       "figur": null
      }
     ]
    },
    {
     "nr": 3,
     "tittel": "Lekkasje i skroget",
     "niva": "Grunnleggende",
     "intro": "Et skip får et hull med diameter 5,0 cm i skroget, 2,5 m under vannlinjen. Innenfor er det luft med atmosfæretrykk. Sjøvann har ρ = 1025 kg/m³.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stort er overtrykket i sjøen ved hullet?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "p − p<sub>0</sub> = ρ g d = 1025 kg/m³ · 9,81 m/s² · 2,5 m = 25,1 kPa"
        }
       ],
       "svar": "Δp = 25,1 kPa",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor fort strømmer vannet inn?",
       "hint": "Velg ett punkt på havoverflaten langt unna, der vannet står stille.",
       "steg": [
        {
         "t": "tx",
         "h": "Bernoulli fra havoverflaten (p<sub>0</sub>, fart 0, høyde d over hullet) til hullet (p<sub>0</sub> på innsiden, fart v):"
        },
        {
         "t": "eq",
         "h": "p<sub>0</sub> + ρ g d = p<sub>0</sub> + ½ρv² ⇒ v = √(2 g d)"
        },
        {
         "t": "eq",
         "h": "v = √(2 · 9,81 m/s² · 2,5 m) = 7,00 m/s"
        }
       ],
       "svar": "v = 7,00 m/s",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor mye vann strømmer inn per sekund og per time?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "A = π d²/4 = 1,96·10⁻³ m²"
        },
        {
         "t": "eq",
         "h": "q = A v = 1,96·10⁻³ m² · 7,00 m/s = 1,38·10⁻² m³/s = 13,8 L/s"
        },
        {
         "t": "eq",
         "h": "Per time: 1,38·10⁻² m³/s · 3600 s = 49,5 m³"
        }
       ],
       "svar": "q = 13,8 L/s = 49,5 m³/h",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Hvor stor kraft trengs for å holde en plate over hullet fra innsiden?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "F = Δp · A = 25 100 Pa · 1,96·10⁻³ m² = 49,4 N"
        },
        {
         "t": "tx",
         "h": "Det tilsvarer omtrent 5 kg. Et lite hull kan holdes tett med håndkraft, men et hull med dobbel diameter gir fire ganger så stor kraft."
        }
       ],
       "svar": "F = 49,4 N",
       "figur": null
      }
     ]
    },
    {
     "nr": 4,
     "tittel": "Lensepumpe",
     "niva": "Stjernenivå (*)",
     "intro": "En lensepumpe pumper 6,0 L/s sjøvann fra bilgen opp gjennom et rør med indre diameter 50 mm og ut gjennom skutesiden. Utløpet (punkt 2) ligger 4,0 m over punkt 1 rett etter pumpa. Anta at punkt 1 ligger i samme høyde som vannflaten i bilgen, og se bort fra friksjon i røret.",
     "figur": "trening/fig/h4.svg",
     "figurAlt": "Lensepumpe med rør opp til et utløp i skutesiden",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn farten i røret.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "A = π d²/4 = π · (0,050 m)² / 4 = 1,96·10⁻³ m²"
        },
        {
         "t": "eq",
         "h": "v = q / A = 6,00·10⁻³ m³/s / 1,96·10⁻³ m² = 3,06 m/s"
        }
       ],
       "svar": "v = 3,06 m/s",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor stort overtrykk må pumpa lage i punkt 1?",
       "hint": "Når farten er lik i begge punktene, faller ½ρv² bort.",
       "steg": [
        {
         "t": "tx",
         "h": "Røret har samme diameter hele veien, så farten er lik i punkt 1 og 2. Ved utløpet er trykket p<sub>0</sub>:"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> + ½ρv² + 0 = p<sub>0</sub> + ½ρv² + ρ g h"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> − p<sub>0</sub> = ρ g h = 1025 · 9,81 · 4,0 Pa = 40,2 kPa"
        }
       ],
       "svar": "p<sub>1</sub> − p<sub>0</sub> = 40,2 kPa",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor effekt må pumpa minst levere? Vannet i bilgen står i ro.",
       "hint": "Effekt = energi per tid. Regn ut hvor mye potensiell og kinetisk energi vannet får per sekund.",
       "steg": [
        {
         "t": "tx",
         "h": "Hvert sekund løfter pumpa en masse ṁ = ρ q vann høyden h og gir det farten v:"
        },
        {
         "t": "eq",
         "h": "ṁ = ρ q = 1025 kg/m³ · 6,00·10⁻³ m³/s = 6,15 kg/s"
        },
        {
         "t": "eq",
         "h": "P = ṁ (g h + ½ v²) = 6,15 kg/s · (39,24 + 4,67) J/kg = 270 W"
        },
        {
         "t": "tx",
         "h": "Dette er den teoretiske effekten. En virkelig pumpe har tap og trenger mer."
        }
       ],
       "svar": "P = 270 W",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Utløpet får en dyse med diameter 30 mm. Hvilket overtrykk trengs nå i punkt 1?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v<sub>2</sub> = q / A<sub>2</sub> = 6,00·10⁻³ m³/s / 7,07·10⁻⁴ m² = 8,49 m/s"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> − p<sub>0</sub> = ρ g h + ½ρ(v<sub>2</sub>² − v<sub>1</sub>²)"
        },
        {
         "t": "eq",
         "h": "p<sub>1</sub> − p<sub>0</sub> = 40 220 Pa + ½ · 1025 · (8,49² − 3,06²) Pa = 72,4 kPa"
        }
       ],
       "svar": "p<sub>1</sub> − p<sub>0</sub> = 72,4 kPa",
       "figur": null
      }
     ]
    },
    {
     "nr": 5,
     "tittel": "Lekter i sjøvann og ferskvann",
     "niva": "Middels",
     "intro": "En lekter har rektangulær form, 20 m lang og 6,0 m bred, med loddrette sider. Tom har den masse 30 tonn. Største tillatte dypgang er 1,5 m. Sjøvann har ρ = 1025 kg/m³ og ferskvann 1000 kg/m³.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stor dypgang har den tomme lekteren i sjøvann?",
       "hint": "Oppdrift = vekten av fortrengt vann.",
       "steg": [
        {
         "t": "tx",
         "h": "Lekteren flyter når oppdriften er lik tyngden: ρ V g = m g, der V = L B d."
        },
        {
         "t": "eq",
         "h": "d = m / (ρ L B) = 30 000 kg / (1025 kg/m³ · 120 m²) = 0,244 m"
        }
       ],
       "svar": "d = 0,244 m = 24 cm",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor mye last kan lekteren ta i sjøvann?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "m<sub>total</sub> = ρ L B d<sub>max</sub> = 1025 · 120 · 1,5 kg = 184,5 tonn"
        },
        {
         "t": "eq",
         "h": "m<sub>last</sub> = 184,5 tonn − 30 tonn = 154,5 tonn"
        }
       ],
       "svar": "m<sub>last</sub> = 154,5 tonn",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Den fullastede lekteren slepes opp en elv til ferskvann. Hvor stor blir dypgangen?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "d = m<sub>total</sub> / (ρ<sub>fersk</sub> L B) = 184 500 kg / (1000 · 120) m² = 1,54 m"
        },
        {
         "t": "tx",
         "h": "Ferskvann er lettere, så lekteren må fortrenge mer vann for å bære den samme tyngden. En lekter som er lastet til merket i sjøvann, er overlastet i ferskvann."
        }
       ],
       "svar": "d = 1,54 m, altså 3,8 cm mer enn i sjøvann",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Hvor stort er overtrykket mot bunnen ved full dypgang i sjøvann? Hvor stor kraft gir det på bunnen, og hva sammenligner du den med?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "p − p<sub>0</sub> = ρ g d = 1025 · 9,81 · 1,5 Pa = 15,1 kPa"
        },
        {
         "t": "eq",
         "h": "F = (p − p<sub>0</sub>) · L B = 15 080 Pa · 120 m² = 1,81 MN"
        },
        {
         "t": "eq",
         "h": "(m<sub>tom</sub> + m<sub>last</sub>) g = 184 500 kg · 9,81 m/s² = 1,81 MN"
        },
        {
         "t": "tx",
         "h": "Trykkraften på bunnen er nettopp oppdriften. Sidekreftene opphever hverandre."
        }
       ],
       "svar": "p = 15,1 kPa, F = 1,81 MN, lik tyngden til lekter og last",
       "figur": null
      }
     ]
    },
    {
     "nr": 6,
     "tittel": "Fartslogg med pitotrør",
     "niva": "Middels",
     "intro": "En fartslogg har et rør som peker forover under skroget. I tuppen av røret stopper vannet opp. Loggen måler forskjellen mellom trykket i tuppen og trykket i vannet rundt (statisk trykk). Sjøvann har ρ = 1025 kg/m³.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Forklar med Bernoulli hvorfor trykket i tuppen er større enn trykket i vannet rundt.",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Følg en strømlinje som treffer tuppen. Vannet langt foran har farten v (relativt til skipet), og i tuppen står det stille:"
        },
        {
         "t": "eq",
         "h": "p + ½ρv² = p<sub>tupp</sub> + 0 ⇒ p<sub>tupp</sub> − p = ½ρv²"
        },
        {
         "t": "tx",
         "h": "Hele bevegelsesenergien blir til trykk. Trykkforskjellen kalles det dynamiske trykket."
        }
       ],
       "svar": "I tuppen er farten null, så p<sub>tupp</sub> = p + ½ρv²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Loggen måler en trykkforskjell på 3,2 kPa. Hvor stor er farten gjennom vannet, i m/s og knop?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v = √(2Δp / ρ) = √(2 · 3200 Pa / 1025 kg/m³) = 2,50 m/s"
        },
        {
         "t": "eq",
         "h": "v = 2,50 m/s / 0,5144 (m/s)/knop = 4,86 knop"
        }
       ],
       "svar": "v = 2,50 m/s = 4,86 knop",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvilken trykkforskjell måler loggen ved 12 knop?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v = 12 · 0,5144 m/s = 6,17 m/s"
        },
        {
         "t": "eq",
         "h": "Δp = ½ρv² = ½ · 1025 · (6,17)² Pa = 19,5 kPa"
        },
        {
         "t": "tx",
         "h": "Trykket går som farten i andre: 2,5 ganger så stor fart gir over 6 ganger så stort trykk."
        }
       ],
       "svar": "Δp = 19,5 kPa",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Skipet går mot en strøm på 2,0 knop, og loggen viser 12 knop. Hva er farten over grunn?",
       "hint": "",
       "steg": [
        {
         "t": "tx",
         "h": "Loggen måler fart gjennom vannet, ikke over grunn. Med strømmen rett imot blir farten over grunn 12 − 2,0 = 10 knop."
        },
        {
         "t": "tx",
         "h": "Derfor sammenligner navigatøren loggen med GPS-fart: forskjellen gir strømmen."
        }
       ],
       "svar": "10 knop",
       "figur": null
      }
     ]
    }
   ]
  },
  {
   "id": "rotasjon",
   "tittel": "Rotasjonsdynamikk",
   "kort": "Treghetsmoment, dreiemoment og rotasjonsenergi",
   "intro": "Rotasjon om en fast akse: vinkelfart og vinkelakselerasjon, treghetsmoment og parallellakseteoremet, Στ = I α, rotasjonsenergi og rulling.",
   "formler": [
    "ω = 2π f = 2π · n / 60 (n i omdreininger per minutt),   v = ω r,   a = α r",
    "ω = ω<sub>0</sub> + α t,   φ = ω<sub>0</sub> t + ½ α t²,   ω² = ω<sub>0</sub>² + 2 α φ",
    "τ = r F sin β,   Στ = I α",
    "I = Σ m<sub>i</sub> r<sub>i</sub>²,   I<sub>R</sub> = I<sub>cm</sub> + m R² (parallellakseteoremet)",
    "Massiv sylinder: ½ m r².   Tynn ring/rør: m r².   Stav om midten: 1/12 m L².   Stav om enden: ⅓ m L².   Kule: ⅖ m r²",
    "E<sub>rot</sub> = ½ I ω².   Rulling: E = ½ m v² + ½ I ω² med v = ω R",
    "Arbeid av et konstant dreiemoment: W = τ φ"
   ],
   "metode": [
    "Regn om til radianer: 1 omdreining = 2π rad, og n omdreininger per minutt gir ω = 2π n / 60.",
    "Finn treghetsmomentet: bruk tabellen og parallellakseteoremet, og summer delene.",
    "Summer dreiemomentene og bruk Στ = I α.",
    "Bruk bevegelseslikningene for rotasjon, som for rettlinjet bevegelse (s → φ, v → ω, a → α).",
    "Lodd i tau rundt en trommel: én likning for loddet, én for trommelen, og a = α r.",
    "Kontroller gjerne med energi: W = τ φ, eller m g h = E<sub>k</sub> + E<sub>rot</sub>."
   ],
   "oppgaver": [
    {
     "nr": 1,
     "tittel": "Vinsjtrommel som starter",
     "niva": "Grunnleggende",
     "intro": "En vinsjtrommel er en massiv sylinder med masse 120 kg og radius 0,25 m. Motoren gir et konstant dreiemoment på 45 N·m. Trommelen starter i ro, og vi ser bort fra last og friksjon.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn treghetsmomentet til trommelen.",
       "hint": "Massiv sylinder om sin egen akse: I = ½ m r².",
       "steg": [
        {
         "t": "eq",
         "h": "I = ½ m r² = ½ · 120 kg · (0,25 m)² = 3,75 kg·m²"
        }
       ],
       "svar": "I = 3,75 kg·m²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn vinkelakselerasjonen.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Στ = I α ⇒ α = τ / I = 45 N·m / 3,75 kg·m² = 12,0 rad/s²"
        }
       ],
       "svar": "α = 12,0 rad/s²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor vinkelfart har trommelen etter 2,0 s? Oppgi også i omdreininger per minutt. Hvor mange omdreininger har den gått?",
       "hint": "1 omdreining = 2π rad.",
       "steg": [
        {
         "t": "eq",
         "h": "ω = ω<sub>0</sub> + α t = 12,0 rad/s² · 2,0 s = 24,0 rad/s"
        },
        {
         "t": "eq",
         "h": "n = ω · 60 / (2π) = 229 omdr./min"
        },
        {
         "t": "eq",
         "h": "φ = ½ α t² = ½ · 12,0 · 2,0² rad = 24,0 rad = 24,0 / (2π) = 3,82 omdreininger"
        }
       ],
       "svar": "ω = 24,0 rad/s = 229 rpm, 3,82 omdreininger",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Hvor stor rotasjonsenergi har trommelen da? Sammenlign med arbeidet motoren har gjort, τ · φ.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "E<sub>rot</sub> = ½ I ω² = ½ · 3,75 · 24,0² J = 1080 J"
        },
        {
         "t": "eq",
         "h": "W = τ · φ = 45 N·m · 24,0 rad = 1080 J"
        },
        {
         "t": "tx",
         "h": "Alt arbeidet motoren gjør, blir rotasjonsenergi når det ikke er friksjon. τ · φ for rotasjon svarer til F · s for rettlinjet bevegelse."
        }
       ],
       "svar": "E<sub>rot</sub> = 1080 J = τ · φ",
       "figur": null
      }
     ]
    },
    {
     "nr": 2,
     "tittel": "Treghetsmomentet til en propell",
     "niva": "Middels",
     "intro": "En propell har et nav som vi kan regne som en massiv sylinder med masse 40 kg og radius 0,20 m. Den har tre blader. Hvert blad regner vi som en tynn stav med masse 15 kg og lengde 0,60 m, som går fra r = 0,20 m til r = 0,80 m fra akselen.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn treghetsmomentet til navet.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "I<sub>nav</sub> = ½ m r² = ½ · 40 kg · (0,20 m)² = 0,800 kg·m²"
        }
       ],
       "svar": "I<sub>nav</sub> = 0,800 kg·m²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn treghetsmomentet til ett blad om akselen.",
       "hint": "Bruk parallellakseteoremet: I<sub>R</sub> = I<sub>cm</sub> + m R².",
       "steg": [
        {
         "t": "tx",
         "h": "Om sitt eget tyngdepunkt (midt på staven) er I<sub>cm</sub> = 1/12 m L²:"
        },
        {
         "t": "eq",
         "h": "I<sub>cm</sub> = 1/12 · 15 kg · (0,60 m)² = 0,450 kg·m²"
        },
        {
         "t": "tx",
         "h": "Tyngdepunktet ligger R = 0,20 + 0,30 = 0,50 m fra akselen. Parallellakseteoremet:"
        },
        {
         "t": "eq",
         "h": "I<sub>blad</sub> = I<sub>cm</sub> + m R² = 0,450 + 15 · 0,50² = 4,20 kg·m²"
        }
       ],
       "svar": "I<sub>blad</sub> = 4,20 kg·m²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hva blir treghetsmomentet til hele propellen?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "I = I<sub>nav</sub> + 3 I<sub>blad</sub> = 0,800 + 3 · 4,20 = 13,4 kg·m²"
        },
        {
         "t": "tx",
         "h": "Bladene gir nesten alt, selv om de til sammen veier like mye som navet. Massen langt ut teller mest, fordi I går som r²."
        }
       ],
       "svar": "I = 13,4 kg·m²",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Hvor stor rotasjonsenergi har propellen ved 180 omdreininger per minutt?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ω = 2π · 180 / 60 s = 18,8 rad/s"
        },
        {
         "t": "eq",
         "h": "E<sub>rot</sub> = ½ I ω² = ½ · 13,4 · 18,8² J = 2,38 kJ"
        }
       ],
       "svar": "E<sub>rot</sub> = 2,38 kJ",
       "figur": null
      }
     ]
    },
    {
     "nr": 3,
     "tittel": "Anker som firés ut fra trommelen",
     "niva": "Stjernenivå (*)",
     "intro": "Et anker på 60 kg henger i en kjetting som er viklet rundt en trommel med radius 0,30 m og treghetsmoment 8,0 kg·m². Bremsen slippes, og ankeret faller fra ro. Se bort fra friksjon, oppdrift og massen til kjettingen.",
     "figur": "trening/fig/r3.svg",
     "figurAlt": "Trommel med anker som henger i en kjetting",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Sett opp Newtons 2. lov for ankeret og for trommelen, og finn akselerasjonen til ankeret.",
       "hint": "Kjettingen kobler dem: a = α r. Bruk det til å eliminere α.",
       "steg": [
        {
         "t": "eq",
         "h": "Ankeret: m g − S = m a"
        },
        {
         "t": "eq",
         "h": "Trommelen: S r = I α,   og kjettingen ruller av uten å gli: a = α r ⇒ S = I a / r²"
        },
        {
         "t": "tx",
         "h": "Sett S inn i likningen for ankeret:"
        },
        {
         "t": "eq",
         "h": "m g − I a / r² = m a ⇒ a = m g / (m + I / r²) = 588,6 N / (60 + 88,9) kg = 3,95 m/s²"
        }
       ],
       "svar": "a = 3,95 m/s²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor stor er strekket i kjettingen?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "S = m (g − a) = 60 kg · (9,81 − 3,95) m/s² = 351 N"
        },
        {
         "t": "tx",
         "h": "Kontroll: S r = 105 N·m og I α = I a / r = 105 N·m."
        }
       ],
       "svar": "S = 351 N",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor fort går ankeret, og hvor langt har det falt etter 2,0 s? Hvor stor vinkelfart har trommelen?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "v = a t = 7,91 m/s,   s = ½ a t² = 7,91 m"
        },
        {
         "t": "eq",
         "h": "ω = v / r = 7,91 m/s / 0,30 m = 26,4 rad/s"
        }
       ],
       "svar": "v = 7,91 m/s, s = 7,91 m, ω = 26,4 rad/s",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Kontroller med energibevaring.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Tapt potensiell energi: m g s = 4654 J"
        },
        {
         "t": "eq",
         "h": "E<sub>k</sub> = ½ m v² = 1875 J,   E<sub>rot</sub> = ½ I ω² = 2778 J"
        },
        {
         "t": "eq",
         "h": "E<sub>k</sub> + E<sub>rot</sub> = 4654 J"
        },
        {
         "t": "tx",
         "h": "Et avvik på 1 J i siste siffer skyldes avrunding."
        },
        {
         "t": "tx",
         "h": "Det stemmer. Over halvparten av energien går med til å sette trommelen i rotasjon."
        }
       ],
       "svar": "m g s = 4654 J = E<sub>k</sub> + E<sub>rot</sub> = 1875 J + 2778 J",
       "figur": null
      }
     ]
    },
    {
     "nr": 4,
     "tittel": "Propellakselen stopper",
     "niva": "Grunnleggende",
     "intro": "En propellaksel med propell har treghetsmoment 45 kg·m² og roterer med 300 omdreininger per minutt. Motoren kobles fra, og et konstant friksjonsmoment på 18 N·m bremser akselen.",
     "figur": null,
     "figurAlt": "",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn vinkelfarten og rotasjonsenergien før motoren kobles fra.",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ω<sub>0</sub> = 2π · 300 / 60 s = 31,4 rad/s"
        },
        {
         "t": "eq",
         "h": "E<sub>rot</sub> = ½ I ω<sub>0</sub>² = ½ · 45 · 31,4² J = 22,2 kJ"
        }
       ],
       "svar": "ω<sub>0</sub> = 31,4 rad/s, E<sub>rot</sub> = 22,2 kJ",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor lang tid tar det før akselen står stille?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "α = −τ / I = −18 / 45 = −0,40 rad/s²"
        },
        {
         "t": "eq",
         "h": "ω = ω<sub>0</sub> + α t = 0 ⇒ t = ω<sub>0</sub> / |α| = 31,4 / 0,40 s = 78,5 s"
        }
       ],
       "svar": "t = 78,5 s",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor mange omdreininger går akselen før den stopper?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ω² = ω<sub>0</sub>² + 2 α φ ⇒ φ = ω<sub>0</sub>² / (2|α|) = 31,4² / (2 · 0,40) rad = 1230 rad"
        },
        {
         "t": "eq",
         "h": "φ / (2π) = 196 omdreininger"
        }
       ],
       "svar": "196 omdreininger (1230 rad)",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Vis at friksjonsarbeidet τ · φ er lik rotasjonsenergien fra a).",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "W = τ · φ = 18 N·m · 1230 rad = 22,2 kJ"
        },
        {
         "t": "tx",
         "h": "All rotasjonsenergien går tapt som varme i friksjonen. Det gir en rask kontroll av c): φ = E<sub>rot</sub> / τ."
        }
       ],
       "svar": "τ · φ = 22,2 kJ = E<sub>rot</sub>",
       "figur": null
      }
     ]
    },
    {
     "nr": 5,
     "tittel": "Vanntett dør med tau",
     "niva": "Middels",
     "intro": "En vanntett dør er 0,90 m bred og har masse 40 kg. Den henger på en loddrett hengselakse, så tyngden gir ikke dreiemoment. Vi regner døra som en tynn stav som roterer om enden. Et tau i ytterkanten trekker med 60 N i 60° vinkel med døra, som figuren viser. Se bort fra friksjon i hengslene.",
     "figur": "trening/fig/r5.svg",
     "figurAlt": "Vanntett dør sett ovenfra med et tau som trekker i ytterkanten",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Finn treghetsmomentet til døra om hengselaksen.",
       "hint": "Stav om enden: I = ⅓ m L².",
       "steg": [
        {
         "t": "eq",
         "h": "I = ⅓ m L² = ⅓ · 40 kg · (0,90 m)² = 10,8 kg·m²"
        }
       ],
       "svar": "I = 10,8 kg·m²",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Finn dreiemomentet fra tauet og vinkelakselerasjonen til døra.",
       "hint": "Bare kraftkomponenten vinkelrett på døra gir dreiemoment.",
       "steg": [
        {
         "t": "eq",
         "h": "τ = r F sin β = 0,90 m · 60 N · sin 60° = 46,8 N·m"
        },
        {
         "t": "eq",
         "h": "α = τ / I = 46,8 / 10,8 rad/s² = 4,33 rad/s²"
        }
       ],
       "svar": "τ = 46,8 N·m, α = 4,33 rad/s²",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor lang tid tar det å svinge døra 90° fra ro, hvis dreiemomentet holdes konstant?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "φ = ½ α t² med φ = 90° = π/2 rad"
        },
        {
         "t": "eq",
         "h": "t = √(2φ / α) = √(2 · 1,57 / 4,33) s = 0,852 s"
        }
       ],
       "svar": "t = 0,852 s",
       "figur": null
      },
      {
       "b": "d",
       "s": false,
       "q": "Hvor stor kraft må du bruke midt på døra, vinkelrett på den, for å gi samme vinkelakselerasjon?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "F · 0,45 m = 46,8 N·m ⇒ F = 104 N"
        },
        {
         "t": "tx",
         "h": "Halv arm krever dobbelt så stort vinkelrett kraftbidrag. Derfor sitter håndtaket ytterst på døra."
        }
       ],
       "svar": "F = 104 N",
       "figur": null
      }
     ]
    },
    {
     "nr": 6,
     "tittel": "Oljefat som ruller ned en rampe",
     "niva": "Stjernenivå (*)",
     "intro": "Et fullt oljefat med masse 90 kg og radius 0,30 m ruller uten å gli ned en rampe. Toppen av rampa er 1,2 m høyere enn bunnen. Vi regner det fulle fatet som en massiv sylinder. Fatet starter i ro.",
     "figur": "trening/fig/r6.svg",
     "figurAlt": "Oljefat som ruller ned en rampe",
     "deler": [
      {
       "b": "a",
       "s": false,
       "q": "Hvor stor fart har fatet nederst på rampa?",
       "hint": "E<sub>tot</sub> = E<sub>rot,cm</sub> + E<sub>kin,cm</sub>. Sett inn I = ½ m R² og ω = v / R.",
       "steg": [
        {
         "t": "tx",
         "h": "Energibevaring. Rullebevegelse har både translasjons- og rotasjonsenergi, og ω = v / R:"
        },
        {
         "t": "eq",
         "h": "m g h = ½ m v² + ½ I ω² = ½ m v² + ½ (½ m R²)(v / R)² = ¾ m v²"
        },
        {
         "t": "eq",
         "h": "v = √(4 g h / 3) = √(4 · 9,81 · 1,2 / 3) m/s = 3,96 m/s"
        }
       ],
       "svar": "v = 3,96 m/s",
       "figur": null
      },
      {
       "b": "b",
       "s": false,
       "q": "Hvor stor er vinkelfarten da?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "ω = v / R = 3,96 m/s / 0,30 m = 13,2 rad/s"
        }
       ],
       "svar": "ω = 13,2 rad/s",
       "figur": null
      },
      {
       "b": "c",
       "s": false,
       "q": "Hvor stor del av bevegelsesenergien er rotasjonsenergi?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "E<sub>rot</sub> / E<sub>tot</sub> = (¼ m v²) / (¾ m v²) = 1/3"
        },
        {
         "t": "eq",
         "h": "E<sub>rot</sub> = ⅓ m g h = ⅓ · 1060 J = 353 J"
        }
       ],
       "svar": "En tredjedel: E<sub>rot</sub> = 353 J av 1060 J",
       "figur": null
      },
      {
       "b": "d",
       "s": true,
       "q": "Hva blir farten nederst for et tomt fat (regn det som et tynt rør, I = m R²)? Og for en kasse som glir uten friksjon?",
       "hint": "",
       "steg": [
        {
         "t": "eq",
         "h": "Tynt rør: m g h = ½ m v² + ½ m R² (v/R)² = m v² ⇒ v = √(g h) = 3,43 m/s"
        },
        {
         "t": "eq",
         "h": "Glidning uten friksjon: m g h = ½ m v² ⇒ v = √(2 g h) = 4,85 m/s"
        },
        {
         "t": "tx",
         "h": "Jo mer av massen som ligger langt fra aksen, jo mer energi går til rotasjon, og jo saktere ruller legemet. Massen og radien faller bort i alle tre tilfellene."
        }
       ],
       "svar": "Tomt fat: 3,43 m/s. Kasse uten friksjon: 4,85 m/s",
       "figur": null
      }
     ]
    }
   ]
  }
 ]
};
