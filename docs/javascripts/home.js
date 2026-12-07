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
