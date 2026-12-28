/* Prata e petróleo em eupersonalfinance.eu: /nl/zilverprijs, /nl/olieprijs, /pl/kurs-srebra e /pl/cena-ropy.
   Mesmo aspeto da página do ouro (/nl/goudprijs): usa o CSS dos embeds dela (classes lfc-ouro-*).
   A página tem só três divs vazios (#lfc-ouro-hero, #pr-grafico, #lfc-ouro) e este ficheiro com
   data-pagina="nl-zilver" | "nl-olie" | "pl-srebro" | "pl-ropa".
   Dados em cada visita, sem chave:
   - prata: spot XAG/USD (api.gold-api.com) x taxa do BCE (api.frankfurter.dev); histórico prata-dados.json
   - petróleo: petroleo-dados.json (Brent e WTI, atualizado a cada 15 min nos dias de mercado)
   Os dois ficheiros são os mesmos das páginas da Literacia Financeira (repo tabelas-irs). */
(function () {
  "use strict";
  var OZ = 31.1034768, VAT = 158.987, NB = "\u00a0";
  var U_PRATA = "https://franklinsilvapt-arch.github.io/tabelas-irs/tabelas-irs/prata/prata-dados.json";
  var U_OLEO = "https://raw.githubusercontent.com/franklinsilvapt-arch/tabelas-irs/dados-petroleo/petroleo-dados.json";
  var U_XAG = "https://api.gold-api.com/price/XAG", U_BCE = "https://api.frankfurter.dev/v1/";
  var I_BAAR = '<svg viewBox="0 0 16 16" fill="none"><path d="M2.2 13.2 3.6 9h3.2l1.4 4.2H2.2ZM7.8 13.2 9.2 9h3.2l1.4 4.2H7.8ZM5 7.2 6.4 3h3.2L11 7.2H5Z" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var I_DRUP = '<svg viewBox="0 0 16 16" fill="none"><path d="M8 1.8c2.2 2.7 4.2 5 4.2 7.6a4.2 4.2 0 0 1-8.4 0C3.8 6.8 5.8 4.5 8 1.8Z" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></svg>';

  var NL = {
    lang: "nl", cur: "EUR", de: " ", sep: "-", dag: "Sinds vorige koers", ano: "Dit jaar", bij: "Bijgewerkt", laden: "Koers laden", grafiek: "Grafiek", tabel: "Tabel", datum: "Datum", verschil: "Verschil",
    r: ["1M", "3M", "1J"], kop: "Link gekopieerd", reserva: function (d) { return "Laatste beschikbare koers van " + d; }, erro: "De prijs kon niet worden geladen. Probeer het zo opnieuw.",
    m: ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"], mc: ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
  };
  var PL = {
    lang: "pl", cur: "PLN", de: " ", sep: ".", dag: "Od poprzedniego notowania", ano: "W tym roku", bij: "Aktualizacja", laden: "Ładowanie notowań", grafiek: "Wykres", tabel: "Tabela", datum: "Data", verschil: "Zmiana",
    r: ["1M", "3M", "1R"], kop: "Link skopiowany", reserva: function (d) { return "Ostatnie dostępne notowanie z " + d; }, erro: "Nie udało się pobrać ceny. Spróbuj ponownie za chwilę.",
    m: ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"], mc: ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]
  };

  var P = {
    "nl-zilver": {
      t: NL, tipo: "prata", file: "zilverprijs", pad: "925", h1: "Zilverprijs vandaag: prijs per gram en kilo", geenDatum: " in euro",
      c1: ["Fijn zilver (999)", "Prijs per gram vandaag"], c2: ["Fijn zilver (999)", "Prijs per kilo vandaag"], c2sub: function (v) { return "925 zilver: " + v + " per gram"; },
      zin: function (x) { return "Op <strong>" + x.datum + "</strong> kost een gram <strong>fijn zilver</strong> ongeveer <strong>" + x.g + "</strong>, oftewel <strong>" + x.kg + "</strong> per kilo" + (x.usd ? " (" + x.usd + " per troy ounce)" : "") + ". De afgelopen 12 maanden lag de prijs per gram tussen " + x.min + " en " + x.max + "."; },
      live: "Spotprijs en ECB-koers",
      bron: 'Zilver wordt internationaal verhandeld in dollar per troy ounce (31,1035 g). Deze pagina rekent de spotprijs om naar euro met de <a class="blue-link" target="_blank" rel="noopener" href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html">referentiekoers van de ECB</a> en ververst de waarden bij elk bezoek. De prijs is zonder btw en zonder de marge van een handelaar.',
      gt: "Zilverprijs (€ per gram fijn zilver)", gs: "Fijn zilver, € per gram", tt: " per gram", th: "€ per gram",
      gnoot: "Dagreeks: slotkoers van zilver, omgerekend naar euro met de ECB-koers. Kan iets afwijken van de live prijs bovenaan de pagina.",
      sub: "Kies het gehalte, vul het gewicht in en zie wat het zilver waard is tegen de actuele prijs.", lab: "Gewicht van het zilver", eenh: "g", q0: "100", leeg: "Vul het gewicht in gram in om de waarde te zien.",
      units: [{ id: "999", k: "fijn zilver", f: 0.999 }, { id: "925", k: "sterling", f: 0.925 }, { id: "835", k: "tweede gehalte", f: 0.835 }, { id: "800", k: "oud en Duits zilver", f: 0.8 }],
      uit: function (x) { return "<strong>" + x.q + "</strong> zilver met een gehalte van <strong>" + x.id + "</strong> bevat vandaag voor ongeveer <strong>" + x.v + "</strong> aan zilver (" + x.u + " per gram). Een opkoper betaalt minder, omdat die een marge rekent. Vraag 2 of 3 biedingen aan."; },
      tk: ["Gewicht of gehalte", "Soort", "Waarde"], rijen: [["1 gram", "999", 0.999], ["1 gram", "925", 0.925], ["1 gram", "835", 0.835], ["1 gram", "800", 0.8], ["1 troy ounce", "fijn", OZ], ["100 gram", "fijn", 100], ["1 kilo", "fijn", 1000]],
      nota: "Indicatieve waarden op basis van de internationale spotprijs, zonder btw en zonder marge. Deze pagina is alleen bedoeld als informatie en is geen beleggingsadvies."
    },
    "pl-srebro": {
      t: PL, tipo: "prata", file: "kurs-srebra", pad: "925", h1: "Kurs srebra dziś: cena za gram, uncję i kilogram", geenDatum: " w złotych",
      c1: ["Czyste srebro (999)", "Cena za gram dziś"], c2: ["Czyste srebro (999)", "Cena za kilogram dziś"], c2sub: function (v) { return "Srebro 925: " + v + " za gram"; },
      zin: function (x) { return "Dziś (<strong>" + x.datum + "</strong>) gram <strong>czystego srebra</strong> kosztuje około <strong>" + x.g + "</strong>, a kilogram <strong>" + x.kg + "</strong>" + (x.usd ? " (" + x.usd + " za uncję)" : "") + ". W ostatnich 12 miesiącach cena grama wahała się od " + x.min + " do " + x.max + "."; },
      live: "Cena spot i kurs EBC",
      bron: 'Srebro notuje się na świecie w dolarach za uncję trojańską (31,1035 g). Na tej stronie przeliczamy cenę spot na złote według <a class="blue-link" target="_blank" rel="noopener" href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html">kursu referencyjnego EBC</a> i odświeżamy ją przy każdej wizycie. Cena nie zawiera VAT ani marży sprzedawcy.',
      gt: "Kurs srebra (zł za gram czystego srebra)", gs: "Czyste srebro, zł za gram", tt: " za gram", th: "zł za gram",
      gnoot: "Seria dzienna: kurs zamknięcia srebra przeliczony na złote po kursie EBC z tego samego dnia. Może się nieco różnić od ceny na żywo na górze strony.",
      sub: "Wybierz próbę, wpisz wagę i sprawdź, ile jest warte srebro po dzisiejszej cenie.", lab: "Waga srebra", eenh: "g", q0: "100", leeg: "Wpisz wagę w gramach, aby zobaczyć wartość.",
      units: [{ id: "999", k: "czyste srebro", f: 0.999 }, { id: "925", k: "biżuteria", f: 0.925 }, { id: "830", k: "starsze wyroby", f: 0.83 }, { id: "800", k: "sztućce i zastawa", f: 0.8 }],
      uit: function (x) { return "W przedmiocie o wadze <strong>" + x.q + "</strong> i próbie <strong>" + x.id + "</strong> jest dziś srebro warte około <strong>" + x.v + "</strong> (" + x.u + " za gram). Skup zapłaci mniej, bo dolicza swoją marżę. Porównaj 2 lub 3 oferty."; },
      tk: ["Waga lub próba", "Rodzaj", "Wartość"], rijen: [["1 gram", "999", 0.999], ["1 gram", "925", 0.925], ["1 gram", "830", 0.83], ["1 gram", "800", 0.8], ["1 uncja", "czyste", OZ], ["100 gramów", "czyste", 100], ["1 kilogram", "czyste", 1000]],
      nota: "Wartości orientacyjne na podstawie światowej ceny spot, bez VAT i bez marży. Strona ma charakter informacyjny i nie jest poradą inwestycyjną."
    },
    "nl-olie": {
      t: NL, tipo: "oleo", file: "olieprijs", pad: "bv", h1: "Olieprijs vandaag: Brent en WTI per vat", geenDatum: "",
      c1: ["Brent", "Prijs per vat"], c2: ["WTI", "Prijs per vat"], c2sub: null,
      zin: function (x) { return "Op <strong>" + x.datum + "</strong> kost een vat <strong>Brent-olie</strong> ongeveer <strong>" + x.b + "</strong> (" + x.bl + ") en een vat <strong>WTI</strong> <strong>" + x.w + "</strong>. De afgelopen 12 maanden lag de slotkoers van Brent tussen " + x.min + " en " + x.max + "."; },
      live: "Termijnkoersen, ongeveer 15 minuten vertraagd",
      bron: "De prijzen zijn die van de eerstvolgende termijncontracten voor Brent en WTI in dollar per vat van 158,99 liter. Op handelsdagen worden ze ongeveer elk kwartier bijgewerkt. De omrekening naar euro gebruikt de wisselkoers van dat moment.",
      gt: "Brent-olie ($ per vat)", gs: "Brent, $ per vat", tt: " per vat", th: "Per vat Brent",
      gnoot: "Dagreeks: slotkoers van het eerstvolgende termijncontract voor Brent.",
      sub: "Kies de soort en de hoeveelheid en zie wat de ruwe olie in euro kost.", lab: "Hoeveelheid", eenh: "×", q0: "1", leeg: "Vul een hoeveelheid in om de waarde te zien.",
      units: [{ id: "bv", n: "Vat Brent", b: 1 }, { id: "wv", n: "Vat WTI", w: 1 }, { id: "bl", n: "Liter Brent", b: 1 / VAT }],
      uit: function (x) { return "<strong>" + x.q + " × " + x.id.toLowerCase().replace("brent", "Brent").replace("wti", "WTI") + "</strong> kost vandaag ongeveer <strong>" + x.v + "</strong> (" + x.usd + "). Dit is de prijs van ruwe olie, zonder raffinage, transport, accijns en btw."; },
      tk: ["Eenheid", "In dollar", "In euro"], nota: "Indicatieve waarden. Benzine en diesel kosten meer dan ruwe olie door raffinage, transport, accijns en btw. Deze pagina is alleen bedoeld als informatie en is geen beleggingsadvies."
    },
    "pl-ropa": {
      t: PL, tipo: "oleo", file: "cena-ropy", pad: "bv", h1: "Cena ropy dziś: kurs Brent i WTI za baryłkę", geenDatum: "",
      c1: ["Brent", "Cena za baryłkę"], c2: ["WTI", "Cena za baryłkę"], c2sub: null,
      zin: function (x) { return "Dziś (<strong>" + x.datum + "</strong>) baryłka ropy <strong>Brent</strong> kosztuje około <strong>" + x.b + "</strong> (" + x.bl + "), a baryłka <strong>WTI</strong> <strong>" + x.w + "</strong>. W ostatnich 12 miesiącach kurs zamknięcia Brent wahał się od " + x.min + " do " + x.max + "."; },
      live: "Kontrakty terminowe, opóźnienie ok. 15 minut",
      bron: "Pokazujemy ceny najbliższych kontraktów terminowych na ropę Brent i WTI w dolarach za baryłkę (158,99 litra). W dni handlowe aktualizujemy je mniej więcej co kwadrans. Na złote przeliczamy po ostatnim kursie referencyjnym EBC.",
      gt: "Ropa Brent (USD za baryłkę)", gs: "Brent, USD za baryłkę", tt: " za baryłkę", th: "Baryłka Brent",
      gnoot: "Seria dzienna: kurs zamknięcia najbliższego kontraktu terminowego na ropę Brent.",
      sub: "Wybierz rodzaj i ilość, a zobaczysz, ile kosztuje surowa ropa w złotych.", lab: "Ilość", eenh: "×", q0: "1", leeg: "Wpisz ilość, aby zobaczyć wartość.",
      units: [{ id: "bv", n: "Baryłka Brent", b: 1 }, { id: "wv", n: "Baryłka WTI", w: 1 }, { id: "bl", n: "Litr Brent", b: 1 / VAT }],
      uit: function (x) { return "<strong>" + x.q + " × " + x.id.charAt(0).toLowerCase() + x.id.slice(1) + "</strong> kosztuje dziś około <strong>" + x.v + "</strong> (" + x.usd + "). To cena surowej ropy, bez rafinacji, transportu, akcyzy i VAT."; },
      tk: ["Jednostka", "W dolarach", "W złotych"], nota: "Wartości orientacyjne. Benzyna i olej napędowy kosztują więcej niż ropa przez rafinację, transport, akcyzę, opłatę paliwową i VAT. Strona ma charakter informacyjny i nie jest poradą inwestycyjną."
    }
  };

  var tag = document.currentScript, C = P[tag && tag.getAttribute("data-pagina")];
  if (!C) return;
  var T = C.t, prata = C.tipo === "prata", D = null, dias = 92, chart = null;
  function $(id) { return document.getElementById(id); }
  function num(v, d) { var p = Math.abs(v).toFixed(d).split("."); return (v < 0 ? "-" : "") + p[0].replace(/\B(?=(\d{3})+(?!\d))/g, T.lang === "pl" ? NB : ".") + (d ? "," + p[1] : ""); }
  function geld(v, d) { d = d == null ? 2 : d; return T.lang === "pl" ? num(v, d) + NB + "zł" : "€" + num(v, d); }
  function usd(v, d) { d = d == null ? 2 : d; return T.lang === "pl" ? num(v, d) + NB + "USD" : "$" + num(v, d); }
  function hoofd(v, d) { return prata ? geld(v, d) : usd(v, d); }
  function pct(v) { return Math.abs(v) < 5e-4 ? "0,0%" : (v > 0 ? "+" : "-") + Math.abs(v * 100).toFixed(1).replace(".", ",") + "%"; }
  function kl(v) { return v >= 5e-4 ? "is-up" : v <= -5e-4 ? "is-down" : "is-flat"; }
  function iso(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function lang(s) { var p = s.split("-"); return +p[2] + " " + T.m[+p[1] - 1] + " " + p[0]; }
  function kort(s) { var p = s.split("-"); return +p[2] + " " + T.mc[+p[1] - 1]; }
  function tab(s) { var p = s.split("-"); return p[2] + T.sep + p[1] + T.sep + p[0]; }
  function variant(l, v) { return typeof v === "number" && isFinite(v) ? "<span>" + l + ": <span class=\"lfc-ouro-var " + kl(v) + "\">" + pct(v) + "</span></span>" : ""; }
  function join(a) { return a.filter(Boolean).join('<span class="lfc-ouro-prices-sep">·</span>'); }

  function kaart(c, i, icon) {
    return '<div class="lfc-ouro-card"><div class="lfc-ouro-card-top"><span class="lfc-ouro-metal-ico pr-ico' + i + '">' + icon + '</span><span class="lfc-ouro-metal-name">' + c[0] + '</span></div><div class="lfc-ouro-card-label">' + c[1] + '</div><div class="lfc-ouro-card-delta" id="pr-v' + i + '">-</div><div class="lfc-ouro-card-prices" id="pr-s' + i + '">&nbsp;</div></div>';
  }
  function skelet() {
    var css = document.createElement("style");
    css.textContent = "#lfc-ouro .lfc-ouro-seg-btn{height:auto;min-height:38px;line-height:1.25;padding-top:6px;padding-bottom:6px}#lfc-ouro-hero .pr-ico1{background:" + (prata ? "#697386" : "#202432") + ";color:#fff}#lfc-ouro-hero .pr-ico2{background:" + (prata ? "#EEF1F5" : "#E9ECF1") + ";color:#3A4454}.graph-image-export .pr-dot{background:" + kleur() + "}";
    document.head.appendChild(css);
    var ic = prata ? I_BAAR : I_DRUP;
    $("lfc-ouro-hero").innerHTML = '<div class="lfc-ouro-cards">' + kaart(C.c1, 1, ic) + kaart(C.c2, 2, ic) + '</div><p class="lfc-ouro-headline" id="pr-zin">' + T.laden + '...</p><div class="lfc-ouro-status"><span class="lfc-ouro-dot is-off" id="pr-dot"></span><span class="lfc-ouro-status-text">' + T.bij + ': <span id="pr-data">-</span></span><span class="lfc-ouro-status-sep">·</span><span class="lfc-ouro-status-text is-muted" id="pr-bron">' + T.laden + '</span></div><div class="lfc-ouro-fonte">' + C.bron + "</div>";
    $("pr-grafico").innerHTML = '<div class="lfc-ouro-toggle" role="tablist"><button type="button" class="lfc-ouro-toggle-btn is-active" graphic-button="">' + T.grafiek + '</button><button type="button" class="lfc-ouro-toggle-btn" table-button="">' + T.tabel + '</button></div><div class="graph-image-export" id="lfc-ouro-chart-panel"><div class="lfc-ouro-chart-head"><div class="lfc-ouro-chart-title">' + C.gt + '</div><div class="lfc-ouro-range">' + [31, 92, 366].map(function (d, i) { return '<button type="button" class="lfc-ouro-range-btn' + (i === 1 ? " is-active" : "") + '" data-dias="' + d + '">' + T.r[i] + "</button>"; }).join("") + '</div></div><div class="lfc-ouro-chart-canvas-wrap"><canvas id="lfc-ouro-chart"></canvas></div><div class="lfc-ouro-legend"><span class="lfc-ouro-legend-item"><span class="lfc-ouro-legend-dot pr-dot"></span><span class="lfc-ouro-legend-text">' + C.gs + '</span></span></div></div><div id="lfc-ouro-tabela-panel"><div class="lfc-ouro-tabela-wrap"><div class="lfc-ouro-tabela-head-row">' + [T.datum, C.th, T.verschil].map(function (h) { return '<div class="lfc-ouro-tabela-head-cell">' + h + "</div>"; }).join("") + '</div><div class="lfc-ouro-tabela-body" id="pr-dagen"></div></div></div><p class="lfc-ouro-graph-disclaimer">' + C.gnoot + "</p>";
    $("lfc-ouro").innerHTML = '<p class="lfc-ouro-calc-sub">' + C.sub + '</p><div class="lfc-ouro-seg" id="pr-seg">' + C.units.map(function (u) { return '<button type="button" class="lfc-ouro-seg-btn' + (u.id === C.pad ? " is-active" : "") + '" data-u="' + u.id + '">' + (u.n || u.id) + "</button>"; }).join("") + '</div><div class="lfc-ouro-inputs"><div class="lfc-ouro-field"><label for="pr-q" class="form_label">' + C.lab + '</label><div class="input-text_wrapper"><input id="pr-q" class="form_input is-normal" value="' + C.q0 + '" inputmode="decimal" maxlength="8" autocomplete="off"><div class="input-text-position"><div class="text-size-medium"><div class="text-color-placeholder"><div>' + C.eenh + '</div></div></div></div></div></div></div><div class="lfc-ouro-result" id="pr-uit">' + T.laden + '...</div><div class="lfc-ouro-toques"><div class="lfc-ouro-tq-head-row">' + C.tk.map(function (h) { return '<div class="lfc-ouro-tq-head-cell">' + h + "</div>"; }).join("") + '</div><div id="pr-rijen"></div></div><div class="lfc-ouro-disclaimer">' + C.nota + "</div>";
  }
  function kleur() { return prata ? "#697386" : "#2E90FA"; }

  function reeks12() { var van = iso(new Date(Date.now() - 366 * 864e5)); return D.hist.filter(function (h) { return h.d >= van; }).map(function (h) { return h.v; }); }
  function render() {
    var datum = lang(D.data), h1 = document.querySelector("h1"), s = reeks12();
    if (h1) { h1.textContent = C.h1; var sp = document.createElement("span"); sp.className = "lfc-ouro-h1-data"; sp.textContent = "(" + datum + ")"; h1.appendChild(sp); }
    document.title = C.h1 + " (" + datum + ")";
    var min = s.length ? hoofd(Math.min.apply(null, s)) : "-", max = s.length ? hoofd(Math.max.apply(null, s)) : "-";
    if (prata) {
      $("pr-v1").textContent = geld(D.g); $("pr-v2").textContent = geld(D.g * 1000, 0);
      $("pr-s1").innerHTML = join([variant(T.dag, D.dag), variant(T.ano, D.ano)]) || "&nbsp;";
      $("pr-s2").textContent = C.c2sub(geld(D.g * 0.925));
      $("pr-zin").innerHTML = C.zin({ datum: datum, g: geld(D.g), kg: geld(D.g * 1000, 0), usd: D.xag ? usd(D.xag) : null, min: min, max: max });
      $("pr-rijen").innerHTML = C.rijen.map(function (r) { return rij(r[0], r[1], geld(D.g * r[2], r[2] >= 1000 ? 0 : 2)); }).join("");
    } else {
      $("pr-v1").textContent = usd(D.b); $("pr-v2").textContent = usd(D.w);
      $("pr-s1").innerHTML = join(["<span>" + geld(D.b * D.fx) + "</span>", variant(T.dag, D.dag), variant(T.ano, D.ano)]);
      $("pr-s2").innerHTML = join(["<span>" + geld(D.w * D.fx) + "</span>", variant(T.dag, D.dagW)]);
      $("pr-zin").innerHTML = C.zin({ datum: datum, b: usd(D.b), bl: geld(D.b * D.fx), w: usd(D.w), min: min, max: max });
      $("pr-rijen").innerHTML = C.units.map(function (u) { var x = basis(u), l = x < 5; return rij(u.n, usd(x, l ? 3 : 2), geld(x * D.fx, l ? 3 : 2)); }).join("");
    }
    $("pr-data").textContent = datum + (D.uur ? ", " + D.uur : "");
    $("pr-bron").textContent = D.live ? C.live : T.reserva(datum);
    $("pr-dot").classList.toggle("is-off", !D.live);
    uit(); grafiek(); dagen();
  }
  function rij(a, b, c) { return '<div class="lfc-ouro-tq-row"><div class="lfc-ouro-tq-cell">' + a + '</div><div class="lfc-ouro-tq-cell">' + b + '</div><div class="lfc-ouro-tq-cell is-valor">' + c + "</div></div>"; }
  function basis(u) { return u.w ? D.w * u.w : D.b * u.b; }
  function uit() {
    if (!D) return;
    var q = parseFloat($("pr-q").value.replace(",", ".")) || 0, id = document.querySelector("#pr-seg .is-active").getAttribute("data-u"), u = C.units.filter(function (x) { return x.id === id; })[0];
    if (q <= 0) { $("pr-uit").textContent = C.leeg; return; }
    var qt = num(q, q % 1 ? 2 : 0).replace(/(,\d)0$/, "$1");
    if (prata) $("pr-uit").innerHTML = C.uit({ q: qt + NB + "g", id: u.id, v: geld(q * u.f * D.g), u: geld(u.f * D.g) });
    else { var x = q * basis(u); $("pr-uit").innerHTML = C.uit({ q: qt, id: u.n, v: geld(x * D.fx, x < 5 ? 3 : 2), usd: usd(x, x < 5 ? 3 : 2) }); }
  }
  function grafiek() {
    if (D.hist.length < 2) { $("pr-grafico").style.display = "none"; return; }
    if (!window.Chart) { setTimeout(grafiek, 300); return; }
    var van = iso(new Date(Date.now() - dias * 864e5)), s = D.hist.filter(function (h) { return h.d >= van; });
    if (chart) chart.destroy();
    chart = new Chart($("lfc-ouro-chart").getContext("2d"), {
      type: "line",
      data: { labels: s.map(function (h) { return kort(h.d); }), datasets: [{ label: C.gs, data: s.map(function (h) { return Math.round(h.v * 1000) / 1000; }), borderColor: kleur(), backgroundColor: prata ? "rgba(105,115,134,0.08)" : "rgba(46,144,250,0.06)", borderWidth: 2.5, pointRadius: 0, pointHoverRadius: 4, pointBackgroundColor: kleur(), fill: true, tension: 0.25 }] },
      options: {
        responsive: true, maintainAspectRatio: false, animation: false, interaction: { mode: "index", intersect: false },
        plugins: { legend: { display: false }, tooltip: { backgroundColor: "#121721", cornerRadius: 8, padding: 12, displayColors: false, callbacks: { title: function (t) { return lang(s[t[0].dataIndex].d); }, label: function (c) { return hoofd(s[c.dataIndex].v) + C.tt; } } } },
        scales: { x: { grid: { display: false }, ticks: { color: "#4F5969", font: { family: "Inter", size: 10, weight: "500" }, maxRotation: 0, autoSkip: true, maxTicksLimit: 8 } }, y: { grid: { color: "#E5E7EB" }, ticks: { color: "#4F5969", font: { family: "Inter", size: 10, weight: "500" }, maxTicksLimit: 7, callback: function (v) { return hoofd(v, prata ? 2 : 0); } } } }
      }
    });
  }
  function dagen() {
    var s = D.hist.slice(-16), h = "";
    for (var i = s.length - 1; i > 0; i--) {
      var v = s[i].v / s[i - 1].v - 1;
      h += '<div class="lfc-ouro-tabela-row"><div class="lfc-ouro-tabela-cell">' + tab(s[i].d) + '</div><div class="lfc-ouro-tabela-cell">' + hoofd(s[i].v) + '</div><div class="lfc-ouro-tabela-cell"><span class="lfc-ouro-tabela-var ' + kl(v) + '">' + pct(v) + "</span></div></div>";
    }
    $("pr-dagen").innerHTML = h;
  }

  function capture(sel, naam) {
    var gaan = function () { html2canvas(document.querySelector(sel), { backgroundColor: "#ffffff", scale: 2 }).then(function (c) { var a = document.createElement("a"); a.download = naam; a.href = c.toDataURL("image/png"); a.click(); }); };
    if (window.html2canvas) return gaan();
    var s = document.createElement("script"); s.src = "https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"; s.onload = gaan; document.head.appendChild(s);
  }
  function paneel(tabel) {
    document.querySelectorAll("[graphic-button]").forEach(function (b) { b.classList.toggle("is-active", !tabel); });
    document.querySelectorAll("[table-button]").forEach(function (b) { b.classList.toggle("is-active", tabel); });
    $("lfc-ouro-chart-panel").style.display = tabel ? "none" : "block"; $("lfc-ouro-tabela-panel").style.display = tabel ? "block" : "none";
    if (!tabel && chart) chart.resize();
  }
  function knoppen() {
    $("pr-seg").addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; this.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-active", x === b); }); uit(); });
    $("pr-q").addEventListener("input", function () { var c = this.value.replace(/\./g, ",").replace(/[^\d,]/g, ""), p = c.split(","); if (p.length > 2) c = p[0] + "," + p.slice(1).join(""); if (this.value !== c) this.value = c; uit(); });
    document.querySelector(".lfc-ouro-range").addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; dias = +b.getAttribute("data-dias"); this.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-active", x === b); }); if (D) grafiek(); });
    document.addEventListener("click", function (e) {
      var q = function (s) { return e.target.closest(s); }, b;
      if (q("[graphic-button]") || q("[table-button]")) paneel(!!q("[table-button]"));
      else if (q("[download-graph-image-button]")) { paneel(false); capture("#lfc-ouro-chart-panel", C.file + ".png"); }
      else if (q("[download-table-image-button]")) { paneel(true); capture("#lfc-ouro-tabela-panel", C.file + "-tabel.png"); }
      else if ((b = q("[share-url]"))) {
        navigator.clipboard.writeText(location.origin + location.pathname).then(function () {
          var ci = b.querySelector("[copied-icon]"), si = b.querySelector("[share-icon]"), ct = b.querySelector("[copied-text]") || b.querySelector(".text-weight-medium"), was = ct ? ct.textContent : "";
          if (was === T.kop) return;
          if (ci) ci.style.display = "block"; if (si) si.style.display = "none"; if (ct) ct.textContent = T.kop;
          setTimeout(function () { if (ci) ci.style.display = "none"; if (si) si.style.display = "block"; if (ct) ct.textContent = was; }, 2000);
        });
      } else return;
      e.preventDefault(); e.stopImmediatePropagation();
    }, true);
  }

  function json(u) {
    return new Promise(function (ok) {
      var ctl = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (ctl) ctl.abort(); ok(null); }, 9000);
      fetch(u, { cache: "no-store", signal: ctl ? ctl.signal : undefined }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { clearTimeout(t); ok(j); }, function () { clearTimeout(t); ok(null); });
    });
  }
  /* O valor em euros de cada dia passa à moeda da página pela taxa do BCE desse dia (ou a última anterior) */
  function naar(hist, fx) {
    if (T.cur === "EUR") return hist;
    if (!fx || !fx.rates) return [];
    var ds = Object.keys(fx.rates).sort(), j = 0, r = null;
    return hist.map(function (h) { while (j < ds.length && ds[j] <= h.d) r = fx.rates[ds[j++]].PLN; return r ? { d: h.d, v: h.v * r } : null; }).filter(Boolean);
  }
  function jaar(hist, nu) { var y = nu.slice(0, 4), l = null; hist.forEach(function (h) { if (h.d.slice(0, 4) < y) l = h; }); return l && l.d.slice(0, 4) === String(y - 1) ? l.v : null; }
  function klok(d) { return ("0" + d.getHours()).slice(-2) + ":" + ("0" + d.getMinutes()).slice(-2); }
  function goed(v, a, b) { return typeof v === "number" && v > a && v < b; }

  function boot() {
    skelet(); knoppen();
    var ini = iso(new Date(Date.now() - 420 * 864e5)), nu = new Date(), hoje = iso(nu);
    var fxH = T.cur === "PLN" && prata ? json(U_BCE + ini + "..?base=EUR&symbols=PLN") : Promise.resolve(null);
    Promise.all([json((prata ? U_PRATA : U_OLEO) + "?t=" + Math.floor(Date.now() / 3e5)), json(U_BCE + "latest?base=USD&symbols=EUR,PLN"), prata ? json(U_XAG) : Promise.resolve(null), fxH]).then(function (r) {
      var j = r[0], fx = r[1] && r[1].rates ? r[1].rates[T.cur] : null, spot = j && j.spot;
      if (prata) {
        var hist = j && Array.isArray(j.hist) ? naar(j.hist.map(function (h) { return { d: h.d, v: h.eur }; }).filter(function (h) { return h.v > 0; }), r[3]) : [];
        var xag = r[2] && goed(r[2].price, 5, 1000) ? r[2].price : null;
        if (xag && fx) D = { g: xag * fx / OZ, xag: xag, live: true, data: hoje, uur: klok(nu) };
        else if (hist.length) D = { g: hist[hist.length - 1].v, live: false, data: hist[hist.length - 1].d };
        else return fout();
        D.hist = hist;
        var eerder = hist.filter(function (h) { return h.d < D.data; }), y0 = jaar(hist, D.data);
        if (eerder.length) D.dag = D.g / eerder[eerder.length - 1].v - 1;
        if (y0) D.ano = D.g / y0 - 1;
      } else {
        if (!spot || !goed(spot.brentUsd, 5, 1000) || !goed(spot.wtiUsd, 5, 1000)) return fout();
        var k = T.cur === "EUR" && goed(spot.usdEur, 0.4, 2) ? spot.usdEur : fx;
        if (!k) return fout();
        var m = new Date(spot.mercadoEm || spot.atualizadoEm);
        D = { b: spot.brentUsd, w: spot.wtiUsd, fx: k, live: Date.now() - m < 4 * 864e5, data: iso(m), uur: klok(m), hist: (j.hist || []).filter(function (h) { return h.brent > 0; }).map(function (h) { return { d: h.d, v: h.brent }; }) };
        if (goed(spot.prevBrent, 5, 1000)) D.dag = D.b / spot.prevBrent - 1;
        if (goed(spot.prevWti, 5, 1000)) D.dagW = D.w / spot.prevWti - 1;
        var y1 = jaar(D.hist, D.data);
        if (y1) D.ano = D.b / y1 - 1;
      }
      render();
    });
  }
  function fout() { $("pr-zin").textContent = T.erro; $("pr-bron").textContent = ""; $("pr-uit").textContent = T.erro; }
  /* Dados estruturados (FAQPage) feitos a partir das perguntas da página, para nunca ficarem diferentes do texto */
  function faq() {
    var els = [].slice.call(document.querySelectorAll("h2,h3,h4,p")), q = [];
    els.forEach(function (e, i) {
      var a = els[i + 1], n = e.textContent.trim();
      if (e.tagName !== "P" && /\?$/.test(n) && a && a.tagName === "P") q.push({ "@type": "Question", name: n, acceptedAnswer: { "@type": "Answer", text: a.textContent.trim() } });
    });
    if (!q.length || document.querySelector('script[type="application/ld+json"][data-pr]')) return;
    var s = document.createElement("script");
    s.type = "application/ld+json"; s.setAttribute("data-pr", ""); s.textContent = JSON.stringify({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: q });
    document.head.appendChild(s);
  }
  boot();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", faq); else faq();
})();
