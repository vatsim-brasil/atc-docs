---
title: SBWE - Macaé
tags:
  - Terminal
  - SBCW
---

--8<-- "includes/abreviacoes.md"

## :material-information-outline: Dados gerais

| | |
| --- | --- |
| **TMA** | TMA Macaé |
| **Posição** | `SBWE_APP` |
| **Indicativo** | Controle Macaé |
| **Frequência** | **119.200** MHz[^pacote] |
| **Vigilância ATS** | Radar |
| **Aeródromos na TMA** | [SBME](../../aerodromos/sbcw-curitiba/twr/SBME.pt.md), [SBES](../../aerodromos/sbcw-curitiba/twr/SBES.pt.md), [SBCB](../../aerodromos/sbcw-curitiba/afis/SBCB.pt.md), [SBCP](../../aerodromos/sbcw-curitiba/afis/SBCP.pt.md), [SBFS](../../aerodromos/sbcw-curitiba/afis/SBFS.pt.md), [SBPW](../../aerodromos/sbcw-curitiba/afis/SBPW.pt.md) |

## :material-monitor-dashboard: Informações Úteis

=== ":material-monitor-dashboard: Painel"
    Use as abas acima: **Cartas Aeronáuticas** traz as cartas da TMA, **Carta Visual** traz a carta visual da AISWEB, **Meteorologia** mostra o mapa meteorológico da área e **Tráfego VATSIM** abre o tráfego no aeródromo principal (SBME).

=== ":material-file-document: Cartas Aeronáuticas"
    <iframe class="chart-iframe" src="https://api.chartfox.org/v2/interfaces/airport/SBWE?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI5YjAzYTg5Yi0yZTY1LTQ1MzAtOTRhMi1iNTE1OWU1NzE3M2EiLCJqdGkiOiI4MDgyNjZhYWZhZDg1ZDJmNzZmODMwOTM0MTI1YTU3M2UyMjExMDU2MDI4ODJhNGQwMDdjMmNlNDRmNDRiNDcxOTVhNzYyMzg0YTFjYTc5MiIsImlhdCI6MTc4MjY4Mjk4OS40MjEzODIsIm5iZiI6MTc4MjY4Mjk4OS40MjEzODcsImV4cCI6MjQxMzgzNDk4OS40MTQ2MzgsInN1YiI6ImNhOWU2ODJmLTk3MmUtNDQwMC1hZTk0LTIwMTNjNTI1MWQ5NiIsInNjb3BlcyI6WyJpbnRlcmZhY2U6YWlycG9ydENoYXJ0cyJdfQ.fpe9LYMNVLeGlOP91pNic8qD0vluZyJdKIuQVnSwLBrGKxf8WtLWXN37D51AuR1qKMIghQDJ2rhf3NYiuYF9DeSTU84vjEjL8rlyMcRrsa8KJxRxlmGxQ5HWwMgFTLbEN61_ocfha66bXnHW-6dfhsJ0iC86PxAnYhFdggo2eUeExWQ_oZF2cTMg2x6xIm37cBcYL9LZN8T43NAu0wlN3qjyJUIUmPU1KD96FgohPJIn8AqI-h8CoCISnOfOITqhK4EgOIIV9viiXcBqv1CzSpYypOJcFFf2XQTDvfK93XnUBJPTo-Y_meB8XqFYfkwdQXgs6O-JCef9pojnNKRNGtgnVuiOXvI2RD7IAPPEJxv8yZ7W1BIciyMGHbHV8ZF959M4XL6n2oKD-vsE-tJe3JBsbP6MPc14gCmPw_zQ-nCK3kGS0rhoZHPcmRl0Gb-OYgn9HWybnI9m4-BOOoqtWkaqQt1nwhIFVTcwaBXy1jndU3I-0uyyBY88_GQQBSZ85sOgSmDVJOkHOrnDV6nxrLYRtUQigNfJ-m7IFfOQoRjFmtoHcswhjfrrHEI1laNSsZg6I_9eO-S6ccyxSS5QJtEaOM-wOlM6rDsswny2Q5QxCAL9VlZT3YMzz5ZCpprK_YpNmQoT-iGAdI0w2CJssDAGGreggc5t8XpwpdSUsfo"></iframe>

=== ":material-map-legend: Carta Visual"
    [:material-open-in-new: Abrir em nova aba](https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wj1-cabo-frio_reh_20260319.pdf){ .md-button .md-button--primary target="_blank" }

    <div class="pdf-embed"><iframe class="pdf-iframe" src="https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wj1-cabo-frio_reh_20260319.pdf#view=FitH" loading="lazy" title="PDF"></iframe></div>

    Fonte: [AISWEB](https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wj1-cabo-frio_reh_20260319.pdf){ target="_blank" }.

=== ":material-weather-partly-cloudy: Meteorologia"
    <div class="tma-meteo" data-lat="-22.431" data-lon="-41.017" data-zoom="8" data-lang="pt"></div>

=== ":material-radar: Tráfego VATSIM"
    [:material-radar: Tráfego](https://vatsim-radar.com/?airport=SBME){ .md-button .btn-vatsim-custom target="_blank" }

## :material-map-outline: Mapa

Clique em um volume para ver os limites e a classe. Use o controle de camadas para trocar o mapa de fundo e ligar ou desligar os volumes.

A camada **Corredores visuais** mostra as REA e REH da AIC N 30/26 na região dos Lagos e os portões da CTR Aldeia. Linha cheia: trecho controlado; tracejada: classe G. Clique em um trecho para ver as altitudes e o contato.

<div class="fir-map-top">
    <div id="mapa-tma" class="mapa"></div>
</div>

## :material-layers-outline: Volumes

| Volume | Limites | Classe |
| --- | --- | :---: |
| Macaé 1 | 500 FT – FL145 | <span class="classe-badge classe-c">C</span> |
| Macaé 2 (sobre o mar) | 500 FT – FL105 | <span class="classe-badge classe-c">C</span> |
| CTR Macaé | GND – 500 FT | <span class="classe-badge classe-c">C</span> |
| CTR Aldeia 2 | GND – 2000 FT | <span class="classe-badge classe-d">D</span> |
| CTR Aldeia 1 | 2000 FT – 6500 FT | <span class="classe-badge classe-d">D</span> |

## :material-view-grid-outline: Setorização do APP

O APP é dividido em oito setores, cada um com posição e frequência próprias no pacote. T1 e T2 formam a Macaé 1 (até FL145), em terra e no litoral; T3 a T8 formam a Macaé 2 (até FL105), sobre o mar, na Bacia de Campos. Ligue a camada **Setores do APP** no mapa para vê-los, ou a camada de uma posição combinada para ver a área consolidada que ela assume. Quem assume um setor fechado está em [Posições combinadas](#posicoes-combinadas) e no diagrama de [cobertura](#cobertura-top-down).

Escolha a área na lista: o setor total (uma posição para toda a TMA), uma posição combinada ou um setor elementar. A área está preenchida, com os limites verticais abaixo do nome; o resto da TMA aparece em cinza.

<div class="setor-viewer" data-lang="pt" markdown="block">
<figure data-grupo="total" data-titulo="SBWE_APP" data-info="119.200 · assume SBWE_W_APP, SBWE_E_APP" markdown="span">
  ![Posição combinada SBWE_APP: toda a TMA](img/sbwe-comb-app.svg){ loading=lazy }
</figure>

<figure data-grupo="comb" data-titulo="SBWE_W_APP" data-info="124.225 · assume SBWE_T1_APP, SBWE_T2_APP" markdown="span">
  ![Posição combinada SBWE_W_APP: setores T1 e T2, em terra e no litoral](img/sbwe-comb-w.svg){ loading=lazy }
</figure>

<figure data-grupo="comb" data-titulo="SBWE_E_APP" data-info="120.000 · assume SBWE_T3_APP a SBWE_T8_APP" markdown="span">
  ![Posição combinada SBWE_E_APP: setores T3 a T8, sobre o mar](img/sbwe-comb-e.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T1" data-info="SBWE_T1_APP · 129.300 · 500 FT – FL145" markdown="span">
  ![Setor T1 do APP Macaé, em volta de SBME, de 500 FT – FL145](img/sbwe-setor-t1.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T2" data-info="SBWE_T2_APP · 126.775 · 500 FT – FL145" markdown="span">
  ![Setor T2 do APP Macaé, ao norte, sobre SBCP e SBFS, de 500 FT – FL145](img/sbwe-setor-t2.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T3" data-info="SBWE_T3_APP · 129.550 · 500 FT – FL105" markdown="span">
  ![Setor T3 do APP Macaé, sobre o mar a leste de Macaé, de 500 FT – FL105](img/sbwe-setor-t3.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T4" data-info="SBWE_T4_APP · 128.950 · 500 FT – FL105" markdown="span">
  ![Setor T4 do APP Macaé, sobre o mar a leste de São Tomé, de 500 FT – FL105](img/sbwe-setor-t4.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T5" data-info="SBWE_T5_APP · 130.300 · 500 FT – FL105" markdown="span">
  ![Setor T5 do APP Macaé, sobre o mar ao sul, de 500 FT – FL105](img/sbwe-setor-t5.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T6" data-info="SBWE_T6_APP · 126.900 · 500 FT – FL105" markdown="span">
  ![Setor T6 do APP Macaé, sobre o mar no centro da bacia, de 500 FT – FL105](img/sbwe-setor-t6.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T7" data-info="SBWE_T7_APP · 131.975 · 500 FT – FL105" markdown="span">
  ![Setor T7 do APP Macaé, sobre o mar a nordeste, de 500 FT – FL105](img/sbwe-setor-t7.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T8" data-info="SBWE_T8_APP · 130.850 · 500 FT – FL105" markdown="span">
  ![Setor T8 do APP Macaé, sobre o mar no extremo leste, de 500 FT – FL105](img/sbwe-setor-t8.svg){ loading=lazy }
</figure>
</div>

| Setor | Posição | Frequência | Limites | Área | Cobertura |
| :---: | --- | --- | --- | --- | --- |
| **T1** | `SBWE_T1_APP` | **129.300** | 500 FT – FL145 | Macaé (SBME) e o litoral até o mar | `SBWE_W_APP` |
| **T2** | `SBWE_T2_APP` | **126.775** | 500 FT – FL145 | Ao norte: Campos (SBCP) e São Tomé (SBFS) | `SBWE_W_APP` |
| **T3** | `SBWE_T3_APP` | **129.550** | 500 FT – FL105 | Sobre o mar, a leste de Macaé | `SBWE_E_APP` |
| **T4** | `SBWE_T4_APP` | **128.950** | 500 FT – FL105 | Sobre o mar, a leste de São Tomé | `SBWE_E_APP` |
| **T5** | `SBWE_T5_APP` | **130.300** | 500 FT – FL105 | Sobre o mar, ao sul | `SBWE_E_APP` |
| **T6** | `SBWE_T6_APP` | **126.900** | 500 FT – FL105 | Sobre o mar, no centro da bacia | `SBWE_E_APP` |
| **T7** | `SBWE_T7_APP` | **131.975** | 500 FT – FL105 | Sobre o mar, a nordeste | `SBWE_E_APP` |
| **T8** | `SBWE_T8_APP` | **130.850** | 500 FT – FL105 | Sobre o mar, no extremo leste | `SBWE_E_APP` |

- **Setores em terra (T1, T2):** cobrem os aeródromos da TMA e vão até o FL145. A CTR Macaé, fechada a Torre, fica com o T1; a FIZ São Tomé, fechada a Rádio, com o T2.
- **Setores sobre o mar (T3 a T8):** dividem a Bacia de Campos até o FL105, onde ficam as plataformas e as rotas dos helicópteros offshore.

### Posições combinadas

| Posição | Frequência | Assume |
| --- | --- | --- |
| `SBWE_APP` | **119.200** | `SBWE_W_APP`, `SBWE_E_APP` |
| `SBWE_W_APP` | **124.225** | `SBWE_T1_APP`, `SBWE_T2_APP` |
| `SBWE_E_APP` | **120.000** | `SBWE_T3_APP`, `SBWE_T4_APP`, `SBWE_T5_APP`, `SBWE_T6_APP`, `SBWE_T7_APP`, `SBWE_T8_APP` |

As CTR Aldeia 1 e 2 não fazem parte do APP Macaé: são do `SBES_APP`, subordinado ao [APP Rio](SBWJ.pt.md#controle-aldeia-sbes_app).

## :material-headset: Órgãos ATC

| Código | Abrev. | Indicativo de Chamada | Frequência | Observações |
| --- | --- | --- | --- | --- |
| **SBWE_APP** | `WE` | Controle Macaé | **119.200** | Setores e combinadas em [Setorização do APP](#setorizacao-do-app) |
| **SBME_TWR** | `TME` | Torre Macaé | **118.450** |  |
| **SBES_TWR** | `TES` | Torre Aldeia | **118.300** |  |
| **SBFS_R_TWR** | `RFS` | Rádio São Tomé | **131.300** |  |
| **SBES_APP** | `XES` | Controle Aldeia | **119.450** | Subordinado ao APP Rio |

## :material-arrow-down-bold-box-outline: Cobertura top-down

Leia de baixo para cima: com a posição desconectada, o espaço aéreo passa para a próxima posição on-line acima. Os setores T elementares não aparecem: cada um passa para a posição combinada da tabela [Setorização do APP](#setorizacao-do-app).

??? info "Ver diagrama de cobertura"
    ```mermaid
    ---
    config:
      flowchart:
        wrappingWidth: 1000
    ---
    flowchart BT
        p0["SBCW_CTR"]:::ctr
        g0["<span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBCW_CSE_CTR</span><span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBCW_CWE_CTR</span>"]:::grpctr
        g1["<span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBCW_CE_CTR</span><span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBCW_SE_CTR</span>"]:::grpctr
        p1["SBCW_E_CTR"]:::ctr
        p2["SBWE_APP"]:::app
        p3["SBWE_W_APP"]:::app
        p4["SBWE_E_APP"]:::app
        p5["SBME_TWR"]:::twr
        p6["SBFS_R_TWR"]:::twr
        p7["SBWJ_APP"]:::app
        p8["SBWJ_NE_APP"]:::app
        p9["SBWJ_E_APP"]:::app
        p10["SBES_APP"]:::app
        p11["SBES_TWR"]:::twr
        a0(["Macaé 1 (T1 e T2)"]):::esp --> p3
        a1(["Macaé 2 (T3 a T8)"]):::esp --> p4
        a2(["CTR Macaé"]):::esp --> p5
        a3(["FIZ São Tomé"]):::esp --> p6
        a4(["CTR Aldeia 2"]):::esp --> p11
        a5(["CTR Aldeia 1"]):::esp --> p10
        g0 --> p0
        g1 --> g0
        p1 --> g1
        p2 --> p1
        p3 --> p2
        p4 --> p2
        p5 --> p3
        p6 --> p3
        p7 --> p1
        p8 --> p7
        p9 --> p8
        p10 --> p9
        p11 --> p10
        classDef esp stroke-dasharray:4 3
        classDef twr stroke:#2e9e5b,stroke-width:2px
        classDef app stroke:#2f7fd1,stroke-width:2px
        classDef ctr stroke:#8a56c9,stroke-width:2px
        classDef grpctr fill:none,stroke:#8a56c9,stroke-dasharray:4 3
    ```

## :material-airplane: Circulação VFR

!!! abstract "Documentos de navegação visual"
    - **Circular:** [AIC N 30/26 – Circulação VFR nas TMA-RJ e suas projeções](https://publicacoes.decea.mil.br/publicacao/aic-n-3026){ target="_blank" } (inclui as CTR Aldeia 1 e 2)
    - **Carta visual – Rotas de aeronaves (REA):** [CCV REA WJ1-Rio de Janeiro](https://aisweb.decea.mil.br/cartas/visuais/rea/ccv-rea-wj1-rio-de-janeiro_rea_20260319.pdf){ target="_blank" }
    - **Carta visual – Rotas de helicópteros (REH):** [CCV REH WJ1-Cabo Frio](https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wj1-cabo-frio_reh_20260319.pdf){ target="_blank" }

    A carta de helicópteros está embutida na aba **Carta Visual** em **Informações Úteis**. A circulação VFR da TMA Rio, de onde vêm os corredores, está na página da [TMA Rio de Janeiro](SBWJ.pt.md#circulacao-vfr).

A AIC N 30/26 trata a CTR Aldeia junto com a TMA Rio[^aic3026]. Na região dos Lagos chegam os dois corredores de aviões que vêm do Rio e a rota de helicópteros que segue o litoral até Búzios. A camada **Corredores visuais** no mapa mostra esses trechos e os portões.

| Rota | Trecho | Rumos | Altitudes (máx. / mín.) | Espaço · contato |
| :---: | :--- | :---: | :--- | :--- |
| **REA ECHO** | BONITO ⇄ OASIS | 116° / 296° | 3500 / 2500 | G · FCA Leste 122.150 |
| | OASIS ⇄ LAGOS | 121° / 301° | 2500 / 1100 | G · FCA Leste 122.150 |
| **REA FOXTROT** | PRAIA DE JACONÉ ⇄ SAQUA | 102° / 282° | 3500 / 1500 | G · FCA Leste 122.150 |
| | SAQUA ⇄ LAGOS ⇄ RIO SÃO JOÃO ⇄ MORRO | 064° / 244° | 2000 / 1500, depois 1100 | G · FCA Leste 122.150 |
| **REH LITORAL** | JACONÉ ⇄ IGREJA ⇄ SECA | — | 1000 / 800 | G · FCA Leste 122.150 |
| **REH ALDEIA** | SECA ⇄ CISNE ⇄ ARMAÇÃO | — | 700 | D · APP-ES 119.450 |
| | ARMAÇÃO ⇄ CAMPO | — | 1000 / 900 | D · APP-ES 119.450 |
| | CAMPO ⇄ FOZ | — | 1000 / 800 | D · APP-ES 119.450 |

- **Portões da CTR Aldeia:** **IGUABA** e **TAMOIOS**. A entrada e a saída são sempre por eles, salvo instrução diferente do ATC. Quem vem pela **ECHO** chama o `SBES_APP` e entra por IGUABA; pela **FOXTROT**, por IGUABA ou TAMOIOS.
- **Helicópteros** pela REH LITORAL chamam o `SBES_APP` em **SECA** para entrar na CTR Aldeia. A REH ALDEIA (250 m de semilargura) passa por Araruama, Cabo Frio e Búzios até a foz do Rio São João: atenção aos militares de SBES e ao tráfego de SBCB.
- Nas CTR Aldeia 1 e 2, o VFR **voa nas rotas publicadas**, com os rumos e as altitudes previstos, salvo instrução diferente do APP. Velocidade máxima de **200 kt** IAS.
- **VFR especial** em SBES pode ser autorizado pelo `SBES_APP`, que fixa as condições.
- Sob a CTR Aldeia 1, na classe G, o APP Aldeia presta **informação de voo e alerta** a quem pede (no mundo real, 119.450 ou 120.300).
- **Transponder** ligado em toda a área, inclusive na classe G: avião usa **2000** e helicóptero **0100** entre localidades sem órgão ATS, salvo código do ATC. Na VATSIM, sem ATC on-line, a coordenação na FCA Leste vira **UNICOM 122.800**.
- Não é aceito plano de voo por radiotelefonia.
- SBME: altitude mínima do circuito de 600 FT para helicópteros e 1500 FT para aviões.
- Não é aceito plano AFIL na ATZ e na CTR Aldeia.

## :material-note-text-outline: Observações

- Macaé concentra a operação de helicópteros offshore da Bacia de Campos: há diversos helipontos em plataformas designados "Macaé" na AIP (GEN 2.4).
- No mundo real, a torre de SBME funciona das 0915 às 2100 UTC; fora desse horário há AFIS em 119.200. As pistas 05/23 e 06/24 não operam simultaneamente, e jatos não usam a 06/24.
- As CTRs Aldeia 1 e 2 são do APP São Pedro da Aldeia (`SBES_APP`, Controle Aldeia). SBES é base da Marinha; aeronaves civis dependem de autorização do Comando da Força Aeronaval.
- SBCP (Campos) e SBFS (São Tomé) ficam em FIZs classe G, atendidas pelas rádios locais.

---

Voltar para a [visão geral das terminais](index.pt.md) da FIR Curitiba.

[^pacote]: Frequência no pacote de setores da VATSIM Brasil.
[^aic3026]: [AIC N 30/26](https://publicacoes.decea.mil.br/publicacao/aic-n-3026){ target="_blank" }, itens 3 a 6 e Anexos A, B e D; cartas CCV REA WJ1-Rio de Janeiro e CCV REH WJ1-Cabo Frio.

<!--
Daqui pra baixo, é o mapa. Contornos extraídos do pacote SBCW (setores TMA_* e CTR_*), em [longitude, latitude].
-->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
   integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY="
   crossorigin=""/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"
   integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo="
   crossorigin=""></script>

<style>
    .mapa { height: 550px }
    .mapa-legenda .rea-linha { display: inline-block; width: 18px; height: 0; border-top: 3px solid #475569; vertical-align: middle; margin-right: 6px }
    .mapa-legenda .rea-linha.g { border-top-style: dashed }
</style>

<script>
// Escopo isolado: com a navegação instantânea, o script é reexecutado a cada troca de página
(function () {

const cores = {"A": "#f87171", "C": "#fbbf24", "D": "#2dd4bf", "\u2014": "#94a3b8"};

const volumes = [
    {"tipo": "tma", "id": "SBWE", "nome": "Macaé 2 (sobre o mar)", "posicao": "SBWE_APP", "freq": "119.200", "lim": "500 FT – FL105", "classe": "C", "link": "", "contorno": [[-41.25889, -22.2], [-41.18611, -22.15639], [-41.02361, -22.05833], [-40.87722, -21.81861], [-40.575, -21.62528], [-40.61556, -21.54917], [-40.25111, -21.44278], [-39.57417, -21.46028], [-39.54417, -22.07583], [-39.68722, -22.36611], [-39.92361, -22.84194], [-40.255, -23.50222], [-41.31111, -23.11], [-41.43694, -23.0625]]},
    {"tipo": "tma", "id": "SBWE", "nome": "Macaé 1", "posicao": "SBWE_APP", "freq": "119.200", "lim": "500 FT – FL145", "classe": "C", "link": "", "contorno": [[-42.2339, -22.3978], [-41.83472, -21.83583], [-41.565, -21.45556], [-41.11417, -21.41639], [-40.61556, -21.54917], [-40.575, -21.62528], [-40.87722, -21.81861], [-41.02361, -22.05833], [-41.18611, -22.15639], [-41.25889, -22.2], [-41.43694, -23.0625], [-41.935, -22.87389], [-41.99444, -22.66861]]},
    {"tipo": "ctr", "id": "SBWE", "nome": "CTR Aldeia 1", "posicao": "SBES_APP", "freq": "119.450", "lim": "2000 FT – 6500 FT", "classe": "D", "link": "", "contorno": [[-41.791389, -22.694167], [-41.899167, -22.651944], [-41.9622, -22.6275], [-41.9681, -22.624], [-41.9743, -22.62], [-41.9804, -22.616], [-41.9865, -22.6118], [-41.9924, -22.6075], [-41.9983, -22.6031], [-42.004, -22.5985], [-42.0097, -22.5939], [-42.0152, -22.5891], [-42.0207, -22.5843], [-42.026, -22.5793], [-42.0312, -22.5743], [-42.0363, -22.5691], [-42.0413, -22.5638], [-42.0461, -22.5585], [-42.0509, -22.553], [-42.0555, -22.5475], [-42.06, -22.5418], [-42.0643, -22.5361], [-42.0686, -22.5303], [-42.0727, -22.5244], [-42.0766, -22.5185], [-42.0804, -22.5124], [-42.0841, -22.5063], [-42.0877, -22.5002], [-42.0911, -22.4939], [-42.0944, -22.4876], [-42.0975, -22.4812], [-42.1005, -22.4748], [-42.1033, -22.4683], [-42.106, -22.4617], [-42.1085, -22.4551], [-42.1109, -22.4485], [-42.1131, -22.4418], [-42.1152, -22.4351], [-42.1172, -22.4283], [-42.1189, -22.4215], [-42.1206, -22.4147], [-42.122, -22.4078], [-42.1233, -22.4009], [-42.1245, -22.394], [-42.1255, -22.387], [-42.1264, -22.3801], [-42.1271, -22.3731], [-42.1272, -22.3672], [-42.4003, -22.6505], [-42.5005, -23.0005], [-42.5005, -23.5005], [-42.0003, -23.5005], [-41.542, -22.7922], [-41.791389, -22.694167]]},
    {"tipo": "ctr", "id": "SBWE", "nome": "CTR Macaé", "posicao": "SBME_TWR", "freq": "118.450", "lim": "GND – 500 FT", "classe": "C", "link": "", "contorno": [[-41.7688, -22.0948], [-41.815654, -22.098591], [-41.861092, -22.109851], [-41.903739, -22.128238], [-41.942305, -22.153197], [-41.975621, -22.183972], [-42.002673, -22.219632], [-42.022639, -22.259097], [-42.034906, -22.301171], [-42.039096, -22.344576], [-42.035072, -22.387994], [-42.022951, -22.430107], [-42.003093, -22.469631], [-41.976098, -22.505365], [-41.942782, -22.536218], [-41.904159, -22.56125], [-41.861403, -22.579697], [-41.81582, -22.590995], [-41.7688, -22.5948], [-41.72178, -22.590995], [-41.676197, -22.579697], [-41.633441, -22.56125], [-41.594818, -22.536218], [-41.561502, -22.505365], [-41.534507, -22.469631], [-41.514649, -22.430107], [-41.502528, -22.387994], [-41.498504, -22.344576], [-41.502694, -22.301171], [-41.514961, -22.259097], [-41.534927, -22.219632], [-41.561979, -22.183972], [-41.595295, -22.153197], [-41.633861, -22.128238], [-41.676508, -22.109851], [-41.721946, -22.098591], [-41.7688, -22.0948]]},
    {"tipo": "ctr", "id": "SBWE", "nome": "CTR Aldeia 2", "posicao": "SBES_TWR", "freq": "118.300", "lim": "GND – 2000 FT", "classe": "D", "link": "", "contorno": [[-41.791389, -22.694167], [-41.899167, -22.651944], [-42.123611, -22.623889], [-42.222778, -22.744444], [-42.349444, -22.946111], [-42.245833, -23.088333], [-41.822778, -23.006111], [-41.791389, -22.694167]]}
];

const limiteFir = [[-50.3972, -34.0], [-53.0, -34.0], [-53.383333, -33.883333], [-53.387237, -33.74664], [-53.424893, -33.735434], [-53.420159, -33.701367], [-53.526028, -33.685803], [-53.527608, -33.566477], [-53.503906, -33.384895], [-53.521288, -33.196827], [-53.451761, -33.064532], [-53.248621, -32.932626], [-53.2915, -32.923992], [-53.295545, -32.909383], [-53.191989, -32.857585], [-53.150728, -32.787858], [-53.080342, -32.772584], [-53.069825, -32.751998], [-53.174412, -32.656452], [-53.236546, -32.622982], [-53.241076, -32.603326], [-53.277321, -32.618733], [-53.333629, -32.584732], [-53.400143, -32.575655], [-53.454753, -32.485175], [-53.531611, -32.480194], [-53.591277, -32.430389], [-53.635774, -32.378093], [-53.628538, -32.344116], [-53.648421, -32.314522], [-53.638082, -32.290151], [-53.732091, -32.15263], [-53.722771, -32.101204], [-53.738822, -32.083354], [-53.827004, -32.056419], [-53.841584, -32.030089], [-53.861202, -32.030959], [-53.860937, -31.999842], [-53.954598, -31.959268], [-53.970599, -31.917193], [-54.008624, -31.914536], [-54.03694, -31.887974], [-54.099236, -31.902583], [-54.451958, -31.672975], [-54.457653, -31.644499], [-54.430211, -31.630899], [-54.515127, -31.505523], [-54.610544, -31.464337], [-54.733776, -31.437136], [-54.860114, -31.435861], [-54.887039, -31.404836], [-54.952884, -31.386675], [-55.013076, -31.283611], [-55.048673, -31.313361], [-55.09851, -31.323986], [-55.191063, -31.26661], [-55.242194, -31.255454], [-55.286205, -31.164077], [-55.34575, -31.118921], [-55.350599, -31.073114], [-55.375879, -31.033523], [-55.439954, -30.993147], [-55.591405, -30.844926], [-55.638653, -30.85927], [-55.645772, -30.944803], [-55.706473, -30.960963], [-55.858164, -31.073581], [-55.932747, -31.090182], [-56.006065, -31.064242], [-56.017581, -30.943866], [-55.985978, -30.840105], [-56.013789, -30.81624], [-56.012525, -30.799638], [-56.031486, -30.795488], [-56.070674, -30.742569], [-56.123767, -30.734268], [-56.185104, -30.602327], [-56.212443, -30.601647], [-56.232739, -30.573087], [-56.25635, -30.575807], [-56.294045, -30.523446], [-56.322212, -30.528546], [-56.359544, -30.487783], [-56.365369, -30.497878], [-56.389963, -30.48619], [-56.415765, -30.427856], [-56.451389, -30.418336], [-56.459259, -30.388415], [-56.48784, -30.391815], [-56.545417, -30.350334], [-56.541275, -30.314294], [-56.581869, -30.294234], [-56.610451, -30.300354], [-56.606933, -30.269545], [-56.635917, -30.261401], [-56.626144, -30.238784], [-56.661886, -30.22135], [-56.643317, -30.204594], [-56.694896, -30.202187], [-56.707023, -30.180267], [-56.76899, -30.162782], [-56.782764, -30.132932], [-56.838966, -30.092023], [-56.902061, -30.108125], [-57.001475, -30.082448], [-57.048972, -30.099345], [-57.091952, -30.088969], [-57.091952, -30.112834], [-57.113442, -30.108684], [-57.11597, -30.135662], [-57.172855, -30.192731], [-57.165271, -30.234235], [-57.201364, -30.277255], [-57.250076, -30.283783], [-57.268634, -30.265015], [-57.29647, -30.283783], [-57.320329, -30.259574], [-57.350484, -30.277527], [-57.377989, -30.271543], [-57.404499, -30.297111], [-57.475188, -30.26349], [-57.51103, -30.279331], [-57.554295, -30.270976], [-57.566808, -30.203954], [-57.40212, -30.033623], [-57.319688, -29.975245], [-57.317634, -29.874918], [-57.295632, -29.823581], [-57.227868, -29.780458], [-57.110526, -29.76667], [-56.972943, -29.637301], [-56.967956, -29.600338], [-56.809251, -29.448967], [-56.773755, -29.383256], [-56.720951, -29.362134], [-56.6702, -29.294368], [-56.655239, -29.234231], [-56.611237, -29.15884], [-56.529978, -29.099876], [-56.425682, -29.068517], [-56.407356, -28.966986], [-56.311775, -28.909934], [-56.281506, -28.778359], [-56.191446, -28.758704], [-56.015141, -28.591198], [-56.018367, -28.507886], [-55.895159, -28.46975], [-55.890066, -28.365916], [-55.847636, -28.352702], [-55.756695, -28.361503], [-55.726774, -28.36825], [-55.702424, -28.41372], [-55.69245, -28.409026], [-55.676316, -28.306938], [-55.768722, -28.255602], [-55.756402, -28.220106], [-55.694211, -28.201918], [-55.607085, -28.119779], [-55.565135, -28.152047], [-55.490916, -28.072255], [-55.465395, -28.090736], [-55.381789, -28.027958], [-55.374161, -27.973687], [-55.336026, -27.963127], [-55.326051, -27.924403], [-55.224257, -27.892136], [-55.17292, -27.855466], [-55.139185, -27.887148], [-55.110729, -27.852533], [-55.019441, -27.849691], [-55.082804, -27.782513], [-55.054497, -27.770565], [-55.003655, -27.791808], [-54.912127, -27.737244], [-54.904207, -27.629583], [-54.847365, -27.610051], [-54.806227, -27.530136], [-54.787093, -27.566102], [-54.68023, -27.55202], [-54.673925, -27.506961], [-54.633148, -27.531602], [-54.586211, -27.448584], [-54.547737, -27.489662], [-54.450974, -27.469118], [-54.465935, -27.415141], [-54.417533, -27.408101], [-54.357982, -27.457091], [-54.345954, -27.3993], [-54.234186, -27.381406], [-54.190477, -27.261717], [-54.176446, -27.253055], [-54.140348, -27.292916], [-54.010064, -27.197766], [-53.970754, -27.199231], [-53.961366, -27.159042], [-53.69852, -26.88945], [-53.712601, -26.360532], [-53.65041, -26.243777], [-53.730203, -26.113528], [-53.732578, -26.047428], [-53.82701, -25.95277], [-53.8238, -25.817216], [-53.873947, -25.7307], [-53.862072, -25.689946], [-53.886855, -25.635653], [-53.939659, -25.655601], [-53.967234, -25.587837], [-54.027178, -25.557681], [-54.039378, -25.568899], [-54.06756, -25.550581], [-54.080468, -25.598397], [-54.114203, -25.567302], [-54.109804, -25.495723], [-54.156153, -25.53562], [-54.203384, -25.531219], [-54.176102, -25.573756], [-54.241814, -25.596637], [-54.27819, -25.548821], [-54.340381, -25.585783], [-54.377978, -25.57757], [-54.421346, -25.674963], [-54.529008, -25.607492], [-54.531413, -25.570443], [-54.601758, -25.576103], [-54.616944, -25.444722], [-54.524722, -25.316111], [-54.433889, -25.135556], [-54.466667, -25.062222], [-54.461111, -25.032222], [-54.338333, -24.670833], [-54.326111, -24.476667], [-54.256111, -24.358056], [-54.278056, -24.285278], [-54.3275, -24.237778], [-54.3275, -24.123889], [-54.279444, -24.08], [-54.316389, -24.011944], [-54.375556, -23.993056], [-54.422222, -23.916667], [-54.516389, -23.873611], [-54.571389, -23.882222], [-54.564444, -23.854722], [-54.642778, -23.837222], [-54.664722, -23.818333], [-54.710556, -23.864167], [-54.76, -23.861667], [-54.858889, -23.901944], [-54.905278, -23.902222], [-54.923056, -23.959722], [-55.002778, -23.962222], [-55.052222, -23.99], [-55.086389, -23.986944], [-55.109722, -23.964444], [-55.192222, -23.986944], [-55.215556, -24.014444], [-55.32, -23.959444], [-55.336389, -23.993333], [-55.416111, -23.954444], [-55.443611, -23.894167], [-55.435556, -23.770556], [-55.446667, -23.726389], [-55.482222, -23.638611], [-55.537222, -23.618333], [-55.5275, -23.575556], [-55.548056, -23.503333], [-55.542778, -23.449167], [-55.520833, -23.431389], [-55.502778, -23.378333], [-55.556389, -23.315556], [-55.548056, -23.278889], [-55.523333, -23.2625], [-55.54, -23.228333], [-55.520833, -23.198056], [-55.552222, -23.154444], [-55.598889, -23.143056], [-55.622222, -23.091389], [-55.623611, -23.035833], [-55.65, -23.022778], [-55.656944, -22.996389], [-55.688333, -22.9975], [-55.651389, -22.941944], [-55.652778, -22.893889], [-55.6725, -22.866944], [-55.619167, -22.72], [-55.623056, -22.623611], [-55.671111, -22.598333], [-55.744722, -22.524167], [-55.747222, -22.393333], [-55.784444, -22.389444], [-55.861944, -22.278056], [-56.179167, -22.289444], [-56.345278, -22.205], [-56.389444, -22.153056], [-56.404444, -22.080556], [-56.4525, -22.075278], [-56.504722, -22.090556], [-56.559722, -22.183611], [-56.605, -22.224167], [-56.651667, -22.245833], [-56.683333, -22.224167], [-56.710556, -22.248333], [-56.783333, -22.247222], [-56.834722, -22.303056], [-57.005, -22.226667], [-57.105278, -22.239444], [-57.117778, -22.219167], [-57.1575, -22.231944], [-57.200833, -22.215556], [-57.240833, -22.238611], [-57.373889, -22.228333], [-57.406944, -22.200556], [-57.58, -22.168333], [-57.633056, -22.098056], [-57.697778, -22.092778], [-57.811667, -22.141389], [-57.830833, -22.117222], [-57.869444, -22.131111], [-57.9175, -22.120833], [-57.953056, -22.086667], [-57.983333, -22.090556], [-58.015, -22.033333], [-57.971111, -22.007778], [-57.924444, -21.886667], [-57.973889, -21.838333], [-57.928333, -21.810278], [-57.916111, -21.771944], [-57.951667, -21.753056], [-57.945, -21.7325], [-57.895556, -21.699444], [-57.941667, -21.632222], [-57.925833, -21.585833], [-57.958611, -21.565556], [-57.968056, -21.512222], [-57.853333, -21.319722], [-57.893056, -21.305833], [-57.926667, -21.270833], [-57.870278, -21.249722], [-57.853333, -21.197222], [-57.864722, -21.135833], [-57.853333, -21.098889], [-57.870278, -21.035278], [-57.8275, -20.980278], [-57.8275, -20.931389], [-57.862778, -20.943889], [-57.894722, -20.905], [-57.933056, -20.886944], [-57.856111, -20.840833], [-57.874167, -20.808611], [-57.908333, -20.789444], [-57.945556, -20.799722], [-57.968889, -20.783056], [-57.957778, -20.757222], [-57.874167, -20.733056], [-57.940833, -20.662778], [-57.960278, -20.7025], [-57.994444, -20.685833], [-57.975278, -20.643333], [-58.020556, -20.604722], [-58.005556, -20.561111], [-58.019444, -20.481667], [-58.003056, -20.443056], [-58.084167, -20.378889], [-58.100556, -20.311944], [-58.085556, -20.275833], [-58.108889, -20.255278], [-58.168611, -20.258611], [-58.138333, -20.1925], [-58.175556, -20.173056], [-57.918611, -20.014722], [-57.879167, -19.966944], [-58.001389, -19.8875], [-58.133056, -19.7725], [-58.141111, -19.749722], [-57.789167, -19.033333], [-57.714722, -19.044722], [-57.705278, -19.000556], [-57.724444, -18.908611], [-57.777778, -18.908889], [-57.698056, -18.645], [-57.559444, -18.247222], [-57.464722, -18.234167], [-57.578056, -18.137222], [-57.609444, -18.035278], [-57.714167, -17.832222], [-56.980278, -17.788056], [-54.691, -17.571333], [-54.1235, -17.4059], [-52.7536, -18.9223], [-52.0114, -19.7046], [-51.3619, -20.4271], [-49.9178, -22.3302], [-47.573, -23.1164], [-46.655, -23.6273], [-45.86, -23.2332], [-45.7749, -22.7993], [-43.965, -20.5375], [-43.3928, -20.1562], [-42.7521, -20.4117], [-42.319444, -20.549722], [-42.000004, -20.61667], [-40.975556, -20.406111], [-40.8205, -20.694833], [-40.5675, -20.901667], [-40.251833, -20.947333], [-40.007222, -20.866389], [-39.8122, -20.745], [-38.1472, -22.4338], [-39.5692, -23.5814], [-40.9592, -24.6653], [-43.75, -26.75], [-45.396, -28.7836], [-46.8336, -30.4004]];

const elemento = document.getElementById('mapa-tma');
if (!elemento || elemento._leaflet_id) return;

function paraLatLng(c) {
    return [c[1], c[0]];
}

var tileMapaClaro = camadaMapbox('claro', { minZoom: 3, maxZoom: 13 });
var tileMapaEscuro = camadaMapbox('escuro', { minZoom: 3, maxZoom: 13 });
var tileMapaSatelite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
    minZoom: 3,
    maxZoom: 13,
    attribution: '&copy; Esri'
});

var grupoFir = L.layerGroup([
    L.polygon(limiteFir.map(paraLatLng), { color: '#94a3b8', weight: 2, dashArray: '6 6', fill: false, interactive: false })
]);
var grupoTma = L.featureGroup();
var grupoCtr = L.featureGroup();

// Setores do APP (só nas TMAs setorizadas), agrupados por posição
const setores = [{"posicao": "SBWE_T1_APP", "freq": "129.300", "lim": "500 FT – FL145", "contorno": [[-42.2339, -22.3978], [-41.83472, -21.83583], [-41.34806, -22.12139], [-41.25889, -22.2], [-41.43694, -23.0625], [-41.935, -22.87389], [-41.99444, -22.66861]]}, {"posicao": "SBWE_T2_APP", "freq": "126.775", "lim": "500 FT – FL145", "contorno": [[-40.61556, -21.54917], [-40.575, -21.62528], [-40.87722, -21.81861], [-41.02361, -22.05833], [-41.18611, -22.15639], [-41.25889, -22.2], [-41.34806, -22.12139], [-41.83472, -21.83583], [-41.565, -21.45556], [-41.11417, -21.41639]]}, {"posicao": "SBWE_T3_APP", "freq": "129.550", "lim": "500 FT – FL105", "contorno": [[-41.25889, -22.2], [-41.18611, -22.15639], [-41.07306, -22.19722], [-40.75972, -22.3175], [-40.55861, -22.34278], [-40.65194, -22.52806], [-41.00056, -22.82278], [-41.31111, -23.11], [-41.43694, -23.0625]]}, {"posicao": "SBWE_T4_APP", "freq": "128.950", "lim": "500 FT – FL105", "contorno": [[-40.575, -21.62528], [-40.38028, -21.98778], [-40.42083, -22.06861], [-40.55861, -22.34278], [-40.75972, -22.3175], [-41.07306, -22.19722], [-41.18611, -22.15639], [-41.02361, -22.05833], [-40.87722, -21.81861]]}, {"posicao": "SBWE_T5_APP", "freq": "130.300", "lim": "500 FT – FL105", "contorno": [[-40.65194, -22.52806], [-41.00056, -22.82278], [-41.31111, -23.11], [-40.255, -23.50222], [-39.92361, -22.84194], [-40.32611, -22.66917]]}, {"posicao": "SBWE_T6_APP", "freq": "126.900", "lim": "500 FT – FL105", "contorno": [[-40.42083, -22.06861], [-40.09278, -22.2025], [-40.32611, -22.66917], [-40.65194, -22.52806], [-40.55861, -22.34278]]}, {"posicao": "SBWE_T7_APP", "freq": "131.975", "lim": "500 FT – FL105", "contorno": [[-40.61556, -21.54917], [-40.575, -21.62528], [-40.38028, -21.98778], [-40.42083, -22.06861], [-40.09278, -22.2025], [-39.68722, -22.36611], [-39.54417, -22.07583], [-39.57417, -21.46028], [-40.25111, -21.44278]]}, {"posicao": "SBWE_T8_APP", "freq": "130.850", "lim": "500 FT – FL105", "contorno": [[-39.92361, -22.84194], [-39.68722, -22.36611], [-40.09278, -22.2025], [-40.32611, -22.66917]]}];
const paletaSetores = ['#60a5fa', '#f472b6', '#a3e635', '#fb923c', '#a78bfa', '#2dd4bf', '#fbbf24', '#f87171', '#34d399', '#e879f9', '#38bdf8', '#fda4af', '#818cf8'];
var grupoSetores = L.featureGroup();
setores.forEach(function (s, k) {
    var cor = paletaSetores[k % paletaSetores.length];
    L.polygon(s.contorno.map(paraLatLng), { color: cor, fillColor: cor, weight: 2, fillOpacity: 0.2 })
        .bindPopup('<b>' + s.posicao + '</b><br>' + s.freq + ' MHz<br>' + s.lim)
        .addTo(grupoSetores);
});

// Posições combinadas (tabela "Posições combinadas"): cada uma vira uma camada com a área consolidada
const combinadas = {
    "SBWE_APP": { "freq": "119.200", "assume": ["SBWE_W_APP", "SBWE_E_APP"], "cor": "#38bdf8" },
    "SBWE_W_APP": { "freq": "124.225", "assume": ["SBWE_T1_APP", "SBWE_T2_APP"], "cor": "#60a5fa" },
    "SBWE_E_APP": { "freq": "120.000", "assume": ["SBWE_T3_APP", "SBWE_T4_APP", "SBWE_T5_APP", "SBWE_T6_APP", "SBWE_T7_APP", "SBWE_T8_APP"], "cor": "#34d399" }
};
function expandir(posicao) {
    if (!combinadas[posicao]) return [posicao];
    return combinadas[posicao].assume.reduce(function (r, p) { return r.concat(expandir(p)); }, []);
}
function pes(t) {
    return t.indexOf('FL') === 0 ? 100 * parseInt(t.slice(2), 10) : parseInt(t, 10);
}
function nivel(ft) {
    return ft >= 10000 ? 'FL' + String(ft / 100).padStart(3, '0') : ft + ' FT';
}
var gruposCombinados = {};
Object.keys(combinadas).forEach(function (nome) {
    var c = combinadas[nome];
    var membros = setores.filter(function (s) { return expandir(nome).indexOf(s.posicao) >= 0; });
    var lim = membros.map(function (s) { return s.lim.split(' – ').map(pes); });
    var texto = nivel(Math.min.apply(null, lim.map(function (l) { return l[0]; }))) + ' – ' +
        nivel(Math.max.apply(null, lim.map(function (l) { return l[1]; })));
    // Polígonos opacos da mesma cor num painel próprio, com a transparência no painel: as divisas internas somem
    var grupo = L.featureGroup();
    membros.forEach(function (s) {
        L.polygon(s.contorno.map(paraLatLng), { pane: 'comb-' + nome, color: c.cor, fillColor: c.cor, weight: 2, fillOpacity: 1 })
            .bindPopup('<b>' + nome + '</b><br>' + c.freq + ' MHz<br>' + texto + '<br>Assume ' +
                membros.map(function (m) { return m.posicao; }).join(', '))
            .addTo(grupo);
    });
    gruposCombinados[nome] = grupo;
});

volumes.forEach(function (v) {
    // A cor segue a classe do volume inferior (ex.: A/C é desenhado como C)
    var cor = cores[v.classe.split('/').pop()];
    var ctr = v.tipo === 'ctr';
    var poligono = L.polygon(v.contorno.map(paraLatLng), {
        color: cor,
        fillColor: cor,
        weight: ctr ? 2 : 2.5,
        dashArray: ctr ? '4 4' : null,
        fillOpacity: ctr ? 0.3 : 0.12
    });
    poligono.bindPopup(
        '<b>' + v.nome + '</b><br>' +
        '<code>' + v.posicao + '</code> · ' + v.freq + ' MHz<br>' +
        v.lim + ' · Classe ' + v.classe 
    );
    poligono.on('mouseover', function () { this.setStyle({ weight: 4 }); });
    poligono.on('mouseout', function () { this.setStyle({ weight: ctr ? 2 : 2.5 }); });
    poligono.addTo(ctr ? grupoCtr : grupoTma);
});

// Corredores da AIC N 30/26 na região dos Lagos e na CTR Aldeia (Anexos A, B e D); gerado de we.py
const reaTrechos = [{"rota": "REA ECHO", "pontos": ["BONITO", "OASIS"], "rumos": "116° / 296°", "alt": "3500 / 2500", "esp": "G · FCA Leste 122.150"}, {"rota": "REA ECHO", "pontos": ["OASIS", "LAGOS"], "rumos": "121° / 301°", "alt": "2500 / 1100", "esp": "G · FCA Leste 122.150"}, {"rota": "REA FOXTROT", "pontos": ["PRAIA DE JACONÉ", "SAQUA"], "rumos": "102° / 282°", "alt": "3500 / 1500", "esp": "G · FCA Leste 122.150"}, {"rota": "REA FOXTROT", "pontos": ["SAQUA", "LAGOS", "RIO SÃO JOÃO", "MORRO"], "rumos": "064° / 244°", "alt": "2000 / 1500, depois 1100", "esp": "G · FCA Leste 122.150"}, {"rota": "REH LITORAL", "pontos": ["JACONÉ", "IGREJA", "SECA"], "rumos": "", "alt": "1000 / 800", "esp": "G · FCA Leste 122.150"}, {"rota": "REH ALDEIA", "pontos": ["SECA", "CISNE", "ARMAÇÃO"], "rumos": "", "alt": "700", "esp": "D · APP-ES 119.450"}, {"rota": "REH ALDEIA", "pontos": ["ARMAÇÃO", "CAMPO"], "rumos": "", "alt": "1000 / 900", "esp": "D · APP-ES 119.450"}, {"rota": "REH ALDEIA", "pontos": ["CAMPO", "FOZ"], "rumos": "", "alt": "1000 / 800", "esp": "D · APP-ES 119.450"}];
const reaPontos = {"BONITO": [-42.63278, -22.78583], "OASIS": [-42.45278, -22.79444], "LAGOS": [-42.35444, -22.8075], "PRAIA DE JACONÉ": [-42.64222, -22.985], "SAQUA": [-42.49889, -22.9575], "RIO SÃO JOÃO": [-42.11306, -22.55806], "MORRO": [-42.08194, -22.52361], "JACONÉ": [-42.62722, -22.95444], "IGREJA": [-42.49306, -22.94722], "SECA": [-42.34944, -22.94611], "CISNE": [-42.07222, -22.87778], "ARMAÇÃO": [-41.95694, -22.79444], "CAMPO": [-41.93556, -22.77889], "FOZ": [-41.98889, -22.60778]};
const portoes = {"IGUABA": [-42.26944, -22.81944], "TAMOIOS": [-42.04694, -22.63333]};
var coresRota = {"REA ECHO": "#f97316", "REA FOXTROT": "#6366f1", "REH LITORAL": "#0d9488", "REH ALDEIA": "#be123c"};
var grupoRea = L.featureGroup();
reaTrechos.forEach(function (t) {
    var linha = t.pontos.map(function (n) { return paraLatLng(reaPontos[n]); });
    var reh = t.rota.indexOf('REH') === 0;
    L.polyline(linha, { color: coresRota[t.rota], weight: reh ? 3 : 4, opacity: 0.9, dashArray: t.esp.charAt(0) === 'D' ? null : '8 6' })
        .bindPopup('<b>' + t.rota + '</b><br>' + t.pontos.join(' ⇄ ') + (t.rumos ? '<br>Rumos: ' + t.rumos : '') +
            '<br>Máx. / mín. (ft): ' + t.alt + '<br>' + t.esp)
        .addTo(grupoRea);
});
Object.keys(reaPontos).forEach(function (n) {
    L.circleMarker(paraLatLng(reaPontos[n]), { radius: 3.5, color: '#334155', weight: 1.5, fillColor: '#ffffff', fillOpacity: 1 })
        .bindTooltip(n).addTo(grupoRea);
});
Object.keys(portoes).forEach(function (n) {
    L.circleMarker(paraLatLng(portoes[n]), { radius: 5, color: '#0f172a', weight: 2, fillColor: '#facc15', fillOpacity: 1 })
        .bindTooltip('Portão ' + n + ' (CTR Aldeia)').addTo(grupoRea);
});

var mapa = L.map('mapa-tma', {
    minZoom: 3,
    maxZoom: 13,
    layers: [tileMapaClaro, grupoFir, grupoTma, grupoCtr, grupoRea]
});

mapa.fitBounds(grupoTma.getBounds().extend(grupoCtr.getBounds()).extend(grupoRea.getBounds()), { padding: [20, 20] });

var camadas = {
    "TMAs": grupoTma,
    "CTRs": grupoCtr,
    "Limite da FIR": grupoFir,
    "Corredores visuais": grupoRea,
    "Setores do APP": grupoSetores
};
Object.keys(gruposCombinados).forEach(function (nome) {
    // Dentro do overlayPane, que o CSS do Leaflet protege do max-width do tema
    var painel = mapa.createPane('comb-' + nome, mapa.getPane('overlayPane'));
    painel.style.opacity = 0.35;
    camadas['Combinada ' + nome] = gruposCombinados[nome];
});

L.control.layers({
    "Claro": tileMapaClaro,
    "Escuro": tileMapaEscuro,
    "Arcgis Satélite": tileMapaSatelite
}, camadas).addTo(mapa);

// Legenda das classes
var legenda = L.control({ position: 'bottomleft' });
legenda.onAdd = function () {
    var div = L.DomUtil.create('div', 'mapa-legenda');
    div.innerHTML = '<b>Classe</b>' + ['A', 'C', 'D'].map(function (c) {
        return '<div><span style="background:' + cores[c] + '"></span>' + c + '</div>';
    }).join('') +
        '<div><span class="rea-linha"></span>Rota controlada</div>' +
        '<div><span class="rea-linha g"></span>Rota classe G</div>' +
        '<div><span style="background:#facc15;border-radius:50%"></span>Portão</div>';
    return div;
};
legenda.addTo(mapa);

})();
</script>
