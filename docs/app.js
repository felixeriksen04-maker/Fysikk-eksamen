/*
 * Prøveeksamener i fysikk (ING2321) – en liten nettapp for å navigere i de fem øvingssettene.
 * Ingen avhengigheter og ingen nettverkskall: alt innhold kommer fra data/eksamener.js,
 * som lages fra LaTeX-kildene med verktoy/build_data.py.
 *
 * Adresser (kan bokmerkes og deles):
 *   #/eksamen/2      Prøveeksamen 2
 *   #/eksamen/2/5    Prøveeksamen 2, oppgave 5
 *   #/tema/4         alle oppgaver som bygger på uke 4
 *   #/trening/hydro    treningsoppgaver i hydrodynamikk (data/trening.js, lages med verktoy/lag_trening.py)
 *   #/trening/hydro/3  treningsoppgave 3 i hydrodynamikk
 */
(function () {
  'use strict';

  var D = window.EKSAMENER;
  var TR = window.TRENING || { temaer: [] };
  var NOKKEL = 'proveeksamener-fysikk-v1';
  var FULL_TID = 5 * 60 * 60;
  var smal = window.matchMedia('(max-width: 860px)');

  var IKON = {
    pdf: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
    hake: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    bilde: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
    venstre: '<path d="M15 6l-6 6 6 6"/>',
    hoyre: '<path d="M9 6l6 6-6 6"/>',
    oye: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    hint: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.5 1.1 1.3 1.1 2.2h5c0-.9.4-1.7 1.1-2.2A6 6 0 0 0 12 3z"/>',
    liste: '<path d="M9 6h12M9 12h12M9 18h12"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>'
  };

  // ---------- små hjelpere ----------
  function $(id) { return document.getElementById(id); }

  function el(tag, attrs, barn) {
    var n = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        var v = attrs[k];
        if (v === null || v === undefined || v === false) return;
        if (k === 'class') n.className = v;
        else if (k === 'text') n.textContent = v;
        else if (k === 'html') n.innerHTML = v; // bare for felt som build_data.py har escapet
        else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), v);
        else n.setAttribute(k, v === true ? '' : v);
      });
    }
    (barn || []).forEach(function (b) {
      if (b === null || b === undefined || b === false) return;
      n.appendChild(typeof b === 'string' ? document.createTextNode(b) : b);
    });
    return n;
  }

  function ikon(navn, str) {
    var s = str || 18;
    var span = el('span', { class: 'ikon', 'aria-hidden': 'true' });
    span.innerHTML = '<svg width="' + s + '" height="' + s + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" ' +
      'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block">' + IKON[navn] + '</svg>';
    return span;
  }

  function stor(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function ukeTekst(uker) { return 'Uke ' + uker.join(', '); }
  function lenke(e, o) { return '#/eksamen/' + e + (o ? '/' + o : ''); }

  function alleOppgaver() {
    var ut = [];
    D.eksamener.forEach(function (e) { e.oppgaver.forEach(function (o) { ut.push({ e: e, o: o }); }); });
    return ut;
  }
  var TOTALT = alleOppgaver().length;

  // ---------- lagring (bare i denne nettleseren) ----------
  function les() {
    try { return JSON.parse(window.localStorage.getItem(NOKKEL)) || {}; } catch (feil) { return {}; }
  }
  var lagret = les();
  var S = {
    modus: 'eksamen', eks: 1, opp: 1, uke: 1, tr: null, trNr: 1,
    bareStjerne: !!lagret.bareStjerne,
    ferdig: lagret.ferdig || {},
    vist: {},        // åpne fasitsvar, nøkkel "eksamen-oppgave-bokstav"
    temaApen: null   // null = automatisk: åpen på store skjermer
  };
  var K = lagret.klokke || { gaar: false, slutt: 0, igjen: FULL_TID };

  function lagre() {
    try {
      window.localStorage.setItem(NOKKEL, JSON.stringify({ ferdig: S.ferdig, bareStjerne: S.bareStjerne, klokke: K }));
    } catch (feil) { /* privat modus o.l.: appen virker, men husker ingenting */ }
  }

  function erFerdig(e, o) { return !!S.ferdig[e + '-' + o]; }
  function antallFerdig() {
    return alleOppgaver().filter(function (x) { return erFerdig(x.e.nr, x.o.nr); }).length;
  }

  // ---------- eksamensklokke (5 timer, teller videre selv om fanen lukkes) ----------
  function igjen() {
    return K.gaar ? Math.max(0, Math.round((K.slutt - Date.now()) / 1000)) : K.igjen;
  }
  function tidTekst(s) {
    var t = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sek = s % 60;
    return t + ':' + (m < 10 ? '0' : '') + m + ':' + (sek < 10 ? '0' : '') + sek;
  }
  function oppdaterKlokke() {
    var r = igjen();
    if (K.gaar && r === 0) {
      K = { gaar: false, slutt: 0, igjen: 0 };
      lagre();
      $('klokke-melding').textContent = 'Tiden er ute! Legg fra deg blyanten og rett med fasiten.';
    }
    $('klokke-tid').textContent = tidTekst(r);
    var knapp = $('klokke-start');
    knapp.textContent = K.gaar ? 'Pause' : (r > 0 && r < FULL_TID ? 'Fortsett' : 'Start');
    knapp.disabled = !K.gaar && r === 0;
    $('klokke').classList.toggle('lite-igjen', r > 0 && r <= 15 * 60);
  }
  function startPause() {
    var r = igjen();
    if (K.gaar) K = { gaar: false, slutt: 0, igjen: r };
    else if (r > 0) K = { gaar: true, slutt: Date.now() + r * 1000, igjen: r };
    lagre();
    oppdaterKlokke();
  }
  function nullstillKlokke() {
    K = { gaar: false, slutt: 0, igjen: FULL_TID };
    lagre();
    $('klokke-melding').textContent = '';
    oppdaterKlokke();
  }

  // ---------- adresse ----------
  function lesAdresse() {
    var h = window.location.hash.replace(/^#\/?/, '').split('/');
    var a = parseInt(h[1], 10), b = parseInt(h[2], 10);
    if (h[0] === 'tema' && D.uker[String(a)]) {
      S.modus = 'tema';
      S.uke = a;
    } else if (h[0] === 'trening' && trTema(h[1])) {
      S.modus = 'trening';
      S.tr = h[1];
      var m = trTema(h[1]).oppgaver.length;
      S.trNr = b >= 1 && b <= m ? b : 1;
    } else if (h[0] === 'eksamen' && a >= 1 && a <= D.eksamener.length) {
      S.modus = 'eksamen';
      S.eks = a;
      var n = D.eksamener[a - 1].oppgaver.length;
      S.opp = b >= 1 && b <= n ? b : 1;
    } else {
      S.modus = 'eksamen';
    }
  }

  function naboOppgave(retning) {
    var e = S.eks, o = S.opp + retning;
    if (o > D.eksamener[e - 1].oppgaver.length) {
      if (e < D.eksamener.length) { e += 1; o = 1; } else return null;
    }
    if (o < 1) {
      if (e > 1) { e -= 1; o = D.eksamener[e - 1].oppgaver.length; } else return null;
    }
    return { e: e, o: o };
  }

  // ---------- treningsoppgaver: hjelpere ----------
  function trTema(id) { return TR.temaer.filter(function (t) { return t.id === id; })[0]; }
  function trLenke(id, nr) { return '#/trening/' + id + (nr ? '/' + nr : ''); }
  function trNokkel(id, nr) { return 't-' + id + '-' + nr; }
  function trStjerne(o) { return o.niva.indexOf('(*)') >= 0 || o.deler.some(function (p) { return p.s; }); }
  function trAntallFerdig(t) { return t.oppgaver.filter(function (o) { return S.ferdig[trNokkel(t.id, o.nr)]; }).length; }
  function naboTrening(retning) {
    var i = TR.temaer.indexOf(trTema(S.tr)), o = S.trNr + retning;
    if (o > TR.temaer[i].oppgaver.length) {
      if (i < TR.temaer.length - 1) { i += 1; o = 1; } else return null;
    }
    if (o < 1) {
      if (i > 0) { i -= 1; o = TR.temaer[i].oppgaver.length; } else return null;
    }
    return { t: TR.temaer[i], o: o };
  }
  function nivaBrikke(o) {
    var k = /^Grunn/.test(o.niva) ? 'niva-grunn' : /^Middels/.test(o.niva) ? 'niva-middels' : /eksamen/.test(o.niva) ? 'niva-eks' : 'brikke-stj';
    return el('span', { class: 'brikke ' + k, text: o.niva });
  }

  // ---------- meny ----------
  function tegnMeny() {
    var m = $('meny');
    m.textContent = '';

    var eksListe = el('ul', { class: 'valg-liste eks-liste' });
    D.eksamener.forEach(function (e) {
      var valgt = S.modus === 'eksamen' && S.eks === e.nr;
      var n = e.oppgaver.filter(function (o) { return erFerdig(e.nr, o.nr); }).length;
      eksListe.appendChild(el('li', null, [
        el('a', { class: 'valg', href: lenke(e.nr), 'aria-current': valgt ? 'page' : null }, [
          el('span', { class: 'valg-tekst' }, [
            el('span', { class: 'valg-tittel', text: 'Prøveeksamen ' + e.nr }),
            e.fokusKort ? el('span', { class: 'valg-under', text: e.fokusKort }) : null
          ]),
          el('span', { class: 'valg-meta', text: n + '/' + e.oppgaver.length + ' ferdig' })
        ])
      ]));
    });
    m.appendChild(el('section', { class: 'kort meny-del', 'aria-labelledby': 'meny-eks' }, [
      el('h2', { id: 'meny-eks', class: 'meny-overskrift', text: 'Eksamener' }),
      eksListe
    ]));

    if (TR.temaer.length) {
      var trListe = el('ul', { class: 'valg-liste' });
      TR.temaer.forEach(function (t) {
        var valgt = S.modus === 'trening' && S.tr === t.id;
        trListe.appendChild(el('li', null, [
          el('a', { class: 'valg', href: trLenke(t.id), 'aria-current': valgt ? 'page' : null }, [
            el('span', { class: 'valg-tekst' }, [
              el('span', { class: 'valg-tittel', text: t.tittel }),
              el('span', { class: 'valg-under', text: t.kort })
            ]),
            el('span', { class: 'valg-meta' }, [trAntallFerdig(t) + '/' + t.oppgaver.length, el('span', { class: 'skjult', text: ' ferdig' })])
          ])
        ]));
      });
      m.appendChild(el('section', { class: 'kort meny-del', 'aria-labelledby': 'meny-tr' }, [
        el('h2', { id: 'meny-tr', class: 'meny-overskrift', text: 'Treningsoppgaver' }),
        trListe
      ]));
    }

    var ukeListe = el('ul', { class: 'valg-liste' });
    Object.keys(D.uker).forEach(function (k) {
      var nr = parseInt(k, 10);
      var antall = alleOppgaver().filter(function (x) {
        return x.o.uker.indexOf(nr) >= 0 && (!S.bareStjerne || x.o.stjerne);
      }).length;
      var valgt = S.modus === 'tema' && S.uke === nr;
      ukeListe.appendChild(el('li', null, [
        el('a', { class: 'valg', href: '#/tema/' + nr, 'aria-current': valgt ? 'page' : null }, [
          el('span', { class: 'uke-nr', text: 'Uke ' + nr }),
          el('span', { class: 'uke-navn', text: D.uker[k] }),
          el('span', { class: 'valg-meta', text: String(antall), title: antall + ' oppgaver' })
        ])
      ]));
    });
    var apen = S.temaApen !== null ? S.temaApen : (!smal.matches || S.modus === 'tema');
    var tema = el('details', { class: 'kort meny-del', open: apen }, [
      el('summary', { class: 'meny-overskrift' }, ['Øv på tema']),
      ukeListe
    ]);
    tema.addEventListener('toggle', function () { S.temaApen = tema.open; });
    m.appendChild(tema);

    var boks = el('input', { type: 'checkbox', id: 'bare-stjerne' });
    boks.checked = S.bareStjerne;
    boks.addEventListener('change', function () {
      S.bareStjerne = boks.checked;
      lagre();
      tegn();
      $('bare-stjerne').focus();
    });
    var ferdig = antallFerdig();
    var pst = Math.round((ferdig / TOTALT) * 100);
    m.appendChild(el('section', { class: 'kort meny-del', 'aria-label': 'Filter og fremdrift' }, [
      el('label', { class: 'filter', for: 'bare-stjerne' }, [
        boks,
        el('span', null, ['Vis bare oppgaver med ', el('strong', { class: 'stj', text: '(*)' })])
      ]),
      el('span', { class: 'fremdrift-tekst', id: 'fremdrift-tekst' }, [
        'Fremdrift: ', el('strong', { text: String(ferdig) }), ' av ' + TOTALT + ' oppgaver ferdig'
      ]),
      el('div', {
        class: 'fremdrift', role: 'progressbar', 'aria-labelledby': 'fremdrift-tekst',
        'aria-valuemin': '0', 'aria-valuemax': String(TOTALT), 'aria-valuenow': String(ferdig)
      }, [el('div', { class: 'fremdrift-fyll', style: 'width:' + pst + '%' })]),
      Object.keys(S.ferdig).length > 0 ? el('button', {
        type: 'button', class: 'lenke-knapp',
        onclick: function () {
          if (window.confirm('Vil du fjerne alle ferdig-markeringer?')) { S.ferdig = {}; lagre(); tegn(); }
        }
      }, ['Nullstill fremdriften']) : null
    ]));
  }

  // ---------- eksamen ----------
  function konstanter() {
    var ting = [
      'Konstantene oppgis i oppgaveteksten, slik som på eksamen 2024 og 2025.',
      'g = 9.81 m/s<sup>2</sup>',
      'ρ<sub>sjø</sub> = 1030 kg/m<sup>3</sup>',
      'ρ<sub>ferskvann</sub> = 1000 kg/m<sup>3</sup>',
      'ρ<sub>luft</sub> = 1.24 kg/m<sup>3</sup>',
      'p<sub>0</sub> = 101.3 kPa',
      '1 nautisk mil = 1852 m, 1 knop = 0.514 m/s',
      'Tid: 5 timer. Hjelpemidler: godkjent kalkulator og formelsamling.'
    ];
    return el('details', { class: 'konstanter' }, [
      el('summary', null, ['Konstanter og hjelpemidler']),
      el('ul', null, ting.map(function (t) { return el('li', { html: t }); }))
    ]);
  }

  function tegnEksamen(main) {
    var e = D.eksamener[S.eks - 1];
    var o = e.oppgaver[S.opp - 1];
    var pdf = 'pdf/' + e.pdf, pdfLf = 'pdf/' + e.pdfLf;
    var stjerner = e.oppgaver.filter(function (x) { return x.stjerne; }).length;

    main.appendChild(el('section', { class: 'kort eks-hode', 'aria-labelledby': 'side-tittel' }, [
      el('div', null, [
        el('h2', { id: 'side-tittel', tabindex: '-1', text: 'Prøveeksamen ' + e.nr }),
        el('p', { class: 'dempet', text: '5 timer · ' + e.oppgaver.length + ' oppgaver · ' + stjerner + ' med stjernenivå (*)' }),
        e.fokus ? el('p', { class: 'fokus' }, [el('strong', { text: e.fokusKort + '. ' }), e.fokus]) : null
      ]),
      el('div', { class: 'knapperad' }, [
        el('a', { class: 'knapp knapp-omriss', href: pdf, target: '_blank', rel: 'noopener' }, [ikon('pdf'), 'Oppgavesett (PDF)']),
        el('a', { class: 'knapp knapp-fylt', href: pdfLf + '#page=' + e.lfStartSide, target: '_blank', rel: 'noopener' },
          [ikon('pdf'), 'Løsningsforslag (PDF)'])
      ]),
      konstanter()
    ]));

    // oversiktstabell
    var tbody = el('tbody');
    e.oppgaver.filter(function (x) { return !S.bareStjerne || x.stjerne || x.nr === S.opp; }).forEach(function (x) {
      var valgt = x.nr === S.opp, ferdig = erFerdig(e.nr, x.nr);
      tbody.appendChild(el('tr', { class: valgt ? 'valgt' : null }, [
        el('th', { scope: 'row' }, [el('span', { class: 'nr', text: String(x.nr) })]),
        el('td', null, [
          el('a', { href: lenke(e.nr, x.nr), 'aria-current': valgt ? 'true' : null, text: x.tittel }),
          x.stjerne ? el('span', { class: 'stj', text: ' (*)' }) : null,
          x.kilde ? el('span', { class: 'kilde-linje', text: 'Variant av ' + x.kilde }) : null
        ]),
        el('td', { class: 'kol-tema', text: stor(x.tema) }),
        el('td', { class: 'kol-uke', text: x.uker.join(', ') }),
        el('td', { text: x.vekt + ' %' }),
        el('td', null, [ferdig
          ? el('span', { class: 'status ferdig' }, [ikon('hake', 16), 'Ferdig'])
          : el('span', { class: 'status', text: valgt ? 'Åpen' : '–' })])
      ]));
    });
    main.appendChild(el('div', { class: 'tabell-boks' }, [
      el('table', { class: 'tabell' }, [
        el('caption', { text: S.bareStjerne ? 'Oppgaver med (*)' : 'Alle oppgaver' }),
        el('thead', null, [el('tr', null, [
          el('th', { scope: 'col', style: 'width:8%', text: 'Nr.' }),
          el('th', { scope: 'col', style: 'width:34%', text: 'Oppgave' }),
          el('th', { scope: 'col', class: 'kol-tema', style: 'width:24%', text: 'Tema' }),
          el('th', { scope: 'col', class: 'kol-uke', style: 'width:12%', text: 'Uke' }),
          el('th', { scope: 'col', style: 'width:10%', text: 'Vekt' }),
          el('th', { scope: 'col', style: 'width:12%', text: 'Status' })
        ])]),
        tbody
      ])
    ]));

    main.appendChild(tegnOppgave(e, o, pdf, pdfLf));
  }

  function tegnOppgave(e, o, pdf, pdfLf) {
    var nokkelDel = function (p) { return e.nr + '-' + o.nr + '-' + p.bokstav; };
    var fasitKnapper = [];

    function settVist(p, knapp, boks, vis) {
      S.vist[nokkelDel(p)] = vis;
      knapp.setAttribute('aria-expanded', vis ? 'true' : 'false');
      knapp.lastChild.textContent = vis ? 'Skjul fasit' : 'Vis fasit';
      boks.hidden = !vis;
    }

    var deler = el('ol', { class: 'deler' }, o.deler.map(function (p) {
      var id = 'fasit-' + nokkelDel(p);
      var vis = !!S.vist[nokkelDel(p)];
      var boks = el('div', { id: id, class: 'fasit', hidden: !vis }, [
        el('span', { text: 'Fasit: ' }), el('span', { html: p.fasitHtml })
      ]);
      var knapp = el('button', { type: 'button', class: 'knapp knapp-omriss', 'aria-expanded': vis ? 'true' : 'false', 'aria-controls': id },
        [ikon('oye'), el('span', { text: vis ? 'Skjul fasit' : 'Vis fasit' })]);
      knapp.addEventListener('click', function () { settVist(p, knapp, boks, boks.hidden); });
      fasitKnapper.push({ p: p, knapp: knapp, boks: boks });
      return el('li', { class: 'del' }, [
        p.forHtml ? el('p', { class: 'for-tekst', html: p.forHtml }) : null,
        el('div', { class: 'del-hode' }, [
          el('span', { class: 'bokstav', 'aria-hidden': 'true', text: p.bokstav }),
          el('div', { class: 'del-tekst' }, [
            el('span', { class: 'skjult', text: p.bokstav + ')' }),
            p.stjerne ? el('span', { class: 'merke-stj', text: '(*) stjernenivå' }) : null,
            el('p', { html: p.html })
          ])
        ]),
        el('div', { class: 'del-fasit' }, [knapp, boks])
      ]);
    }));

    var forrige = naboOppgave(-1), neste = naboOppgave(1);
    var ferdig = erFerdig(e.nr, o.nr);
    var ferdigKnapp = el('button', { type: 'button', id: 'ferdig-knapp', class: 'knapp knapp-omriss', 'aria-pressed': ferdig ? 'true' : 'false' },
      [ferdig ? ikon('hake') : null, ferdig ? 'Ferdig' : 'Marker som ferdig']);
    ferdigKnapp.addEventListener('click', function () {
      if (ferdig) delete S.ferdig[e.nr + '-' + o.nr]; else S.ferdig[e.nr + '-' + o.nr] = true;
      lagre();
      tegn();
      $('ferdig-knapp').focus();
    });
    var alleKnapp = el('button', { type: 'button', class: 'knapp knapp-noytral' }, ['Vis alle fasitsvar']);
    alleKnapp.addEventListener('click', function () {
      var vis = fasitKnapper.some(function (f) { return f.boks.hidden; });
      fasitKnapper.forEach(function (f) { settVist(f.p, f.knapp, f.boks, vis); });
      alleKnapp.textContent = vis ? 'Skjul alle fasitsvar' : 'Vis alle fasitsvar';
    });
    if (fasitKnapper.every(function (f) { return !f.boks.hidden; })) alleKnapp.textContent = 'Skjul alle fasitsvar';

    function navLenke(nabo, tekst, ikonNavn, foran) {
      if (!nabo) return el('span', { class: 'knapp deaktivert', 'aria-disabled': 'true' }, foran ? [ikon(ikonNavn), tekst] : [tekst, ikon(ikonNavn)]);
      var hint = nabo.e !== e.nr ? ' (Prøveeksamen ' + nabo.e + ')' : '';
      return el('a', { class: 'knapp knapp-noytral', href: lenke(nabo.e, nabo.o) },
        foran ? [ikon(ikonNavn), tekst + hint] : [tekst + hint, ikon(ikonNavn)]);
    }

    return el('article', { class: 'kort oppgave', id: 'oppgave', 'aria-labelledby': 'oppgave-tittel' }, [
      el('div', { class: 'oppgave-hode' }, [
        el('div', null, [
          el('p', { class: 'kicker', text: 'Prøveeksamen ' + e.nr + ' · Oppgave ' + o.nr + ' av ' + e.oppgaver.length }),
          el('h3', { id: 'oppgave-tittel', tabindex: '-1', text: o.tittel })
        ]),
        el('div', { class: 'brikker' }, [
          el('span', { class: 'brikke', text: 'Vekt ' + o.vekt + ' %' }),
          el('span', { class: 'brikke', text: ukeTekst(o.uker) }),
          el('span', { class: 'brikke', text: stor(o.tema) }),
          o.stjerne ? el('span', { class: 'brikke brikke-stj', text: o.helStjerne ? '(*) hele oppgaven' : '(*) noen deloppgaver' }) : null,
          o.kilde ? el('span', { class: 'brikke brikke-kilde', text: 'Variant av ' + o.kilde }) : null
        ])
      ]),
      el('p', { class: 'intro', html: o.introHtml }),
      o.figur ? el('p', { class: 'figur-merknad' }, [
        ikon('bilde'), 'Oppgaven har en figur.',
        el('a', { href: pdf + '#page=' + o.side, target: '_blank', rel: 'noopener', text: 'Se figuren i oppgavesettet, side ' + o.side })
      ]) : null,
      deler,
      el('div', { class: 'oppgave-bunn' }, [
        el('div', { class: 'oppgave-verktoy' }, [navLenke(forrige, 'Forrige', 'venstre', true), navLenke(neste, 'Neste', 'hoyre', false)]),
        el('div', { class: 'oppgave-verktoy' }, [
          alleKnapp,
          el('a', { class: 'knapp knapp-noytral', href: pdfLf + '#page=' + o.sideLf, target: '_blank', rel: 'noopener' },
            [ikon('pdf'), 'Løsning, side ' + o.sideLf]),
          ferdigKnapp
        ])
      ])
    ]);
  }

  // ---------- tema ----------
  function tegnTema(main) {
    var liste = alleOppgaver().filter(function (x) {
      return x.o.uker.indexOf(S.uke) >= 0 && (!S.bareStjerne || x.o.stjerne);
    });
    main.appendChild(el('section', { class: 'kort', 'aria-labelledby': 'side-tittel' }, [
      el('p', { class: 'kicker', text: 'Øv på tema' }),
      el('h2', { id: 'side-tittel', tabindex: '-1', style: 'margin:2px 0 0;font-size:28px', text: 'Uke ' + S.uke + ' · ' + D.uker[String(S.uke)] }),
      el('p', { class: 'dempet', style: 'margin:4px 0 0', text: liste.length + ' oppgaver fra de fem prøveeksamenene bygger på denne uka' +
        (S.bareStjerne ? ' (bare de med (*)).' : '.') + ' Velg en for å åpne den.' })
    ]));
    if (!liste.length) {
      main.appendChild(el('p', { class: 'kort', text: 'Ingen oppgaver med (*) bygger på denne uka. Slå av filteret for å se alle.' }));
      return;
    }
    main.appendChild(el('ul', { class: 'tema-rutenett' }, liste.map(function (x) {
      var ferdig = erFerdig(x.e.nr, x.o.nr);
      return el('li', null, [
        el('a', { class: 'tema-kort', href: lenke(x.e.nr, x.o.nr) }, [
          el('span', { class: 'kicker', text: 'Prøveeksamen ' + x.e.nr + ' · Oppgave ' + x.o.nr }),
          el('span', { class: 'tema-kort-tittel', text: x.o.tittel }),
          el('span', { class: 'dempet', text: stor(x.o.tema) + ' · vekt ' + x.o.vekt + ' %' + (x.o.stjerne ? ' · (*)' : '') }),
          x.o.kilde ? el('span', { class: 'kilde-linje', text: 'Variant av ' + x.o.kilde }) : null,
          ferdig ? el('span', { class: 'status ferdig' }, [ikon('hake', 16), 'Ferdig']) : el('span', { class: 'status', text: 'Ikke gjort ennå' })
        ])
      ]);
    })));
  }

  // ---------- treningsoppgaver ----------
  function tegnTrening(main) {
    var t = trTema(S.tr);
    var o = t.oppgaver[S.trNr - 1];
    main.appendChild(el('section', { class: 'kort eks-hode', 'aria-labelledby': 'side-tittel' }, [
      el('div', null, [
        el('p', { class: 'kicker', text: 'Treningsoppgaver · ' + t.kort }),
        el('h2', { id: 'side-tittel', tabindex: '-1', text: t.tittel }),
        el('p', { class: 'dempet', text: t.intro + ' Prøv selv først, og bruk hint, fasit og løsning når du trenger det.' })
      ]),
      el('details', { class: 'konstanter formler' }, [
        el('summary', null, ['Formler og fremgangsmåte']),
        el('div', { class: 'formel-rad' }, [
          el('div', null, [
            el('h3', { class: 'liten-overskrift', text: 'Formler' }),
            el('ul', null, t.formler.map(function (f) { return el('li', { html: f }); }))
          ]),
          el('div', null, [
            el('h3', { class: 'liten-overskrift', text: 'Slik går du fram' }),
            el('ol', null, t.metode.map(function (f) { return el('li', { html: f }); }))
          ])
        ])
      ])
    ]));

    var tbody = el('tbody');
    t.oppgaver.filter(function (x) { return !S.bareStjerne || trStjerne(x) || x.nr === S.trNr; }).forEach(function (x) {
      var valgt = x.nr === S.trNr, ferdig = !!S.ferdig[trNokkel(t.id, x.nr)];
      tbody.appendChild(el('tr', { class: valgt ? 'valgt' : null }, [
        el('th', { scope: 'row' }, [el('span', { class: 'nr', text: String(x.nr) })]),
        el('td', null, [
          el('a', { href: trLenke(t.id, x.nr), 'aria-current': valgt ? 'true' : null, text: x.tittel }),
          trStjerne(x) ? el('span', { class: 'stj', text: ' (*)' }) : null
        ]),
        el('td', { class: 'kol-tema' }, [nivaBrikke(x)]),
        el('td', null, [ferdig
          ? el('span', { class: 'status ferdig' }, [ikon('hake', 16), 'Ferdig'])
          : el('span', { class: 'status', text: valgt ? 'Åpen' : '–' })])
      ]));
    });
    main.appendChild(el('div', { class: 'tabell-boks' }, [
      el('table', { class: 'tabell' }, [
        el('caption', { text: S.bareStjerne ? 'Oppgaver med (*)' : 'Alle oppgaver i temaet' }),
        el('thead', null, [el('tr', null, [
          el('th', { scope: 'col', style: 'width:8%', text: 'Nr.' }),
          el('th', { scope: 'col', style: 'width:50%', text: 'Oppgave' }),
          el('th', { scope: 'col', class: 'kol-tema', style: 'width:26%', text: 'Nivå' }),
          el('th', { scope: 'col', style: 'width:16%', text: 'Status' })
        ])]),
        tbody
      ])
    ]));

    main.appendChild(tegnTreningOppgave(t, o));
  }

  function tegnTreningOppgave(t, o) {
    var alle = [];

    function bryter(nokkel, etikett, ikonNavn, klasse, innhold) {
      var id = 'tr-' + nokkel;
      var apen = !!S.vist[nokkel];
      var boks = el('div', { id: id, class: klasse, hidden: !apen }, innhold);
      var knapp = el('button', { type: 'button', class: 'knapp knapp-omriss', 'aria-expanded': apen ? 'true' : 'false', 'aria-controls': id },
        [ikon(ikonNavn), el('span', { text: (apen ? 'Skjul ' : 'Vis ') + etikett })]);
      function sett(vis) {
        S.vist[nokkel] = vis;
        boks.hidden = !vis;
        knapp.setAttribute('aria-expanded', vis ? 'true' : 'false');
        knapp.lastChild.textContent = (vis ? 'Skjul ' : 'Vis ') + etikett;
      }
      knapp.addEventListener('click', function () { sett(boks.hidden); });
      var b = { knapp: knapp, boks: boks, sett: sett };
      alle.push(b);
      return b;
    }

    var deler = el('ol', { class: 'deler' }, o.deler.map(function (p) {
      var grunn = t.id + '-' + o.nr + '-' + p.b;
      var hint = p.hint ? bryter('h-' + grunn, 'hint', 'hint', 'hint', [el('strong', { text: 'Hint: ' }), el('span', { html: p.hint })]) : null;
      var fasit = bryter('f-' + grunn, 'fasit', 'oye', 'fasit', [el('span', { text: 'Fasit: ' }), el('span', { html: p.svar })]);
      var steg = p.steg.map(function (st) { return el('p', { class: st.t === 'eq' ? 'ligning' : null, html: st.h }); });
      if (p.figur) steg.unshift(el('img', { src: p.figur, alt: 'Figur der kreftene er tegnet inn', loading: 'lazy' }));
      steg.unshift(el('p', { class: 'kicker', text: 'Løsningsforslag ' + p.b + ')' }));
      steg.push(el('p', { class: 'svar-linje' }, [el('strong', { text: 'Svar: ' }), el('span', { html: p.svar })]));
      var losning = bryter('l-' + grunn, 'løsning', 'liste', 'losning', steg);
      return el('li', { class: 'del' }, [
        el('div', { class: 'del-hode' }, [
          el('span', { class: 'bokstav', 'aria-hidden': 'true', text: p.b }),
          el('div', { class: 'del-tekst' }, [
            el('span', { class: 'skjult', text: p.b + ')' }),
            p.s ? el('span', { class: 'merke-stj', text: '(*) stjernenivå' }) : null,
            el('p', { html: p.q })
          ])
        ]),
        el('div', { class: 'del-knapper' }, [hint ? hint.knapp : null, fasit.knapp, losning.knapp]),
        hint ? hint.boks : null, fasit.boks, losning.boks
      ]);
    }));

    var forrige = naboTrening(-1), neste = naboTrening(1);
    var nokkel = trNokkel(t.id, o.nr);
    var ferdig = !!S.ferdig[nokkel];
    var ferdigKnapp = el('button', { type: 'button', id: 'ferdig-knapp', class: 'knapp knapp-omriss', 'aria-pressed': ferdig ? 'true' : 'false' },
      [ferdig ? ikon('hake') : null, ferdig ? 'Ferdig' : 'Marker som ferdig']);
    ferdigKnapp.addEventListener('click', function () {
      if (ferdig) delete S.ferdig[nokkel]; else S.ferdig[nokkel] = true;
      lagre();
      tegn();
      $('ferdig-knapp').focus();
    });
    var losninger = alle.filter(function (b) { return /^tr-l-/.test(b.boks.id); });
    var alleKnapp = el('button', { type: 'button', class: 'knapp knapp-noytral' }, ['Vis alle løsninger']);
    alleKnapp.addEventListener('click', function () {
      var vis = losninger.some(function (b) { return b.boks.hidden; });
      losninger.forEach(function (b) { b.sett(vis); });
      alleKnapp.textContent = vis ? 'Skjul alle løsninger' : 'Vis alle løsninger';
    });
    if (losninger.every(function (b) { return !b.boks.hidden; })) alleKnapp.textContent = 'Skjul alle løsninger';

    function navLenke(nabo, tekst, ikonNavn, foran) {
      if (!nabo) return el('span', { class: 'knapp deaktivert', 'aria-disabled': 'true' }, foran ? [ikon(ikonNavn), tekst] : [tekst, ikon(ikonNavn)]);
      var hint = nabo.t.id !== t.id ? ' (' + nabo.t.tittel + ')' : '';
      return el('a', { class: 'knapp knapp-noytral', href: trLenke(nabo.t.id, nabo.o) },
        foran ? [ikon(ikonNavn), tekst + hint] : [tekst + hint, ikon(ikonNavn)]);
    }

    return el('article', { class: 'kort oppgave', id: 'oppgave', 'aria-labelledby': 'oppgave-tittel' }, [
      el('div', { class: 'oppgave-hode' }, [
        el('div', null, [
          el('p', { class: 'kicker', text: t.tittel + ' · Oppgave ' + o.nr + ' av ' + t.oppgaver.length }),
          el('h3', { id: 'oppgave-tittel', tabindex: '-1', text: o.tittel })
        ]),
        el('div', { class: 'brikker' }, [nivaBrikke(o), el('span', { class: 'brikke', text: o.deler.length + ' deloppgaver' })])
      ]),
      el('p', { class: 'intro', html: o.intro }),
      o.figur ? el('figure', { class: 'trening-fig' }, [el('img', { src: o.figur, alt: o.figurAlt })]) : null,
      deler,
      el('div', { class: 'oppgave-bunn' }, [
        el('div', { class: 'oppgave-verktoy' }, [navLenke(forrige, 'Forrige', 'venstre', true), navLenke(neste, 'Neste', 'hoyre', false)]),
        el('div', { class: 'oppgave-verktoy' }, [alleKnapp, ferdigKnapp])
      ])
    ]);
  }

  // ---------- alt sammen ----------
  function tegn() {
    tegnMeny();
    var main = $('innhold');
    main.textContent = '';
    if (S.modus === 'tema') tegnTema(main);
    else if (S.modus === 'trening') tegnTrening(main);
    else tegnEksamen(main);
    document.title = (S.modus === 'tema' ? 'Uke ' + S.uke + ' – '
      : S.modus === 'trening' ? trTema(S.tr).tittel + ', trening ' + S.trNr + ' – '
      : 'Prøveeksamen ' + S.eks + ', oppgave ' + S.opp + ' – ') + 'Prøveeksamener i fysikk';
  }

  function flyttFokus() {
    var h = window.location.hash.split('/');
    var dyp = (S.modus === 'eksamen' || S.modus === 'trening') && h.length > 3;
    var mal = dyp ? $('oppgave-tittel') : $('side-tittel');
    if (mal) {
      mal.focus({ preventScroll: true });
      (dyp ? $('oppgave') : mal).scrollIntoView({ block: 'start' });
    }
  }

  function gaa(retning) {
    if (S.modus === 'trening') {
      var t = naboTrening(retning);
      if (t) window.location.hash = trLenke(t.t.id, t.o);
      return;
    }
    var n = naboOppgave(retning);
    if (n) window.location.hash = lenke(n.e, n.o);
  }

  if (!D) {
    $('innhold').appendChild(el('p', { class: 'kort', text: 'Fant ikke data/eksamener.js. Kjør verktoy/build_data.py.' }));
    return;
  }

  $('klokke-start').addEventListener('click', startPause);
  $('klokke-null').addEventListener('click', nullstillKlokke);
  window.addEventListener('hashchange', function () { lesAdresse(); tegn(); flyttFokus(); });
  document.addEventListener('keydown', function (ev) {
    if (S.modus === 'tema' || ev.altKey || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    var t = ev.target;
    if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
    if (ev.key === 'ArrowRight') { ev.preventDefault(); gaa(1); }
    if (ev.key === 'ArrowLeft') { ev.preventDefault(); gaa(-1); }
  });
  window.addEventListener('storage', function (ev) {
    if (ev.key !== NOKKEL) return;
    lagret = les();
    S.ferdig = lagret.ferdig || {};
    K = lagret.klokke || K;
    tegn();
    oppdaterKlokke();
  });

  lesAdresse();
  tegn();
  oppdaterKlokke();
  if (K.igjen === 0 && !K.gaar) $('klokke-melding').textContent = 'Tiden er ute! Trykk Nullstill for å starte på nytt.';
  window.setInterval(oppdaterKlokke, 1000);
})();
