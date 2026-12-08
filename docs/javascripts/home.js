// Painel operacional da página inicial: relógio UTC e ciclo AIRAC.
// Usa document$ do Material para funcionar com navigation.instant.
(function () {
  var timer = null;
  var DIA = 86400000;
  var CICLO = 28 * DIA;
  // AIRAC 2401 entrou em vigor em 25 JAN 2024; os ciclos seguem a cada 28 dias.
  var EPOCA = Date.UTC(2024, 0, 25);

  function doisDigitos(n) {
    return n < 10 ? "0" + n : "" + n;
  }

  function dataCurta(ms, meses) {
    var d = new Date(ms);
    return doisDigitos(d.getUTCDate()) + " " + meses[d.getUTCMonth()] + " " + d.getUTCFullYear();
  }

  // Número do ciclo (AANN) cuja vigência começa em `inicio`
  function numeroCiclo(inicio) {
    var ano = new Date(inicio).getUTCFullYear();
    var primeiro = EPOCA + Math.ceil((Date.UTC(ano, 0, 1) - EPOCA) / CICLO) * CICLO;
    var ordem = Math.round((inicio - primeiro) / CICLO) + 1;
    return doisDigitos(ano % 100) + doisDigitos(ordem);
  }

  function preencher(seletor, texto) {
    var el = document.querySelector(seletor);
    if (el) el.textContent = texto;
  }

  function iniciar() {
    if (timer) {
      clearInterval(timer);
      timer = null;
    }

    var hora = document.querySelector("[data-vb-utc]");
    if (!hora) return;
    var data = document.querySelector("[data-vb-data]");

    var en = (document.documentElement.lang || "pt").indexOf("en") === 0;
    var meses = en
      ? ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
      : ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"];

    var cicloAtual = null;

    function atualizar() {
      var agora = Date.now();
      var d = new Date(agora);
      hora.textContent =
        doisDigitos(d.getUTCHours()) + ":" +
        doisDigitos(d.getUTCMinutes()) + ":" +
        doisDigitos(d.getUTCSeconds()) + "Z";
      if (data) data.textContent = dataCurta(agora, meses);

      var inicio = EPOCA + Math.floor((agora - EPOCA) / CICLO) * CICLO;
      if (inicio !== cicloAtual) {
        cicloAtual = inicio;
        var proximo = inicio + CICLO;
        preencher("[data-vb-airac]", numeroCiclo(inicio));
        preencher("[data-vb-airac-vigencia]", (en ? "since " : "desde ") + dataCurta(inicio, meses));
        preencher("[data-vb-airac-proximo]", numeroCiclo(proximo));
        preencher("[data-vb-airac-proximo-data]", dataCurta(proximo, meses));
      }
    }

    atualizar();
    timer = setInterval(atualizar, 1000);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(iniciar);
  } else {
    document.addEventListener("DOMContentLoaded", iniciar);
  }
})();

// Campo de busca do hero: abre a busca do Material ali mesmo, sobre o campo,
// em vez de no cabeçalho. A busca aberta pelo cabeçalho continua igual.
(function () {
  var CLASSE = "vb-busca-local";
  var quadro = null;

  function toggle() {
    return document.getElementById("__search");
  }

  // Põe a caixa da busca sobre o campo do hero. Ela fica dentro do cabeçalho,
  // que é o bloco de contenção do position: fixed (por causa do backdrop-filter),
  // então as coordenadas são relativas a ele.
  function posicionar() {
    quadro = null;
    var campo = document.querySelector(".vb-busca");
    var busca = document.querySelector(".md-header .md-search");
    if (!campo || !busca || !document.body.classList.contains(CLASSE)) return;
    var cabecalho = document.querySelector(".md-header").getBoundingClientRect();
    var r = campo.getBoundingClientRect();
    busca.style.setProperty("--vb-busca-top", r.top - cabecalho.top + "px");
    busca.style.setProperty("--vb-busca-left", r.left - cabecalho.left + "px");
    busca.style.setProperty("--vb-busca-width", r.width + "px");
    busca.style.setProperty("--vb-busca-height", r.height + "px");
  }

  function agendar() {
    if (!quadro) quadro = requestAnimationFrame(posicionar);
  }

  function encerrar() {
    var t = toggle();
    if (t && !t.checked) document.body.classList.remove(CLASSE);
  }

  function abrir(evento) {
    var t = toggle();
    // Telas estreitas: a busca do Material já ocupa a tela inteira
    if (!t || !window.matchMedia("(min-width: 60em)").matches) return;
    evento.preventDefault();
    document.body.classList.add(CLASSE);
    posicionar();
    if (!t.checked) t.click();
    var entrada = document.querySelector(".md-search__input");
    if (entrada) entrada.focus({ preventScroll: true });
  }

  document.addEventListener("click", function (evento) {
    var campo = evento.target.closest && evento.target.closest(".vb-busca");
    if (campo) abrir(evento);
    else setTimeout(encerrar, 0);
  });

  document.addEventListener("keydown", function (evento) {
    var campo = evento.target.closest && evento.target.closest(".vb-busca");
    if (campo && (evento.key === "Enter" || evento.key === " ")) abrir(evento);
  });

  document.addEventListener("keyup", function () {
    setTimeout(encerrar, 0);
  });
  document.addEventListener("change", function (evento) {
    if (evento.target && evento.target.id === "__search") encerrar();
  });

  window.addEventListener("scroll", agendar, { passive: true });
  window.addEventListener("resize", agendar);
})();
