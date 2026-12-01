---
title: SBWH - Belo Horizonte
tags:
  - Terminal
  - SBBS
---

--8<-- "includes/abreviacoes.md"

## :material-information-outline: General data

| | |
| --- | --- |
| **TMA** | Belo Horizonte TMA |
| **Position** | `SBWH_APP` |
| **Callsign** | Belo Horizonte Control |
| **Frequency** | **129.100** MHz[^pacote] |
| **ATS surveillance** | Radar |
| **Transition altitude** | **10000 ft** throughout the TMA[^cartas] |
| **Aerodromes in the TMA** | [SBCF](../../aerodromos/sbbs-brasilia/twr/SBCF.en.md), [SBBH](../../aerodromos/sbbs-brasilia/twr/SBBH.en.md), [SBLS](../../aerodromos/sbbs-brasilia/afis/SBLS.en.md) |

## :material-monitor-dashboard: Useful Information

=== ":material-monitor-dashboard: Dashboard"
    Use the tabs above: **Aeronautical Charts** shows the TMA charts, **Visual Charts** shows the visual charts (REA/REH) from AISWEB, **Weather** shows a weather map of the area and **VATSIM Traffic** opens the traffic at the main aerodrome (SBCF).

=== ":material-file-document: Aeronautical Charts"
    <iframe class="chart-iframe" src="https://api.chartfox.org/v2/interfaces/airport/SBWH?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI5YjAzYTg5Yi0yZTY1LTQ1MzAtOTRhMi1iNTE1OWU1NzE3M2EiLCJqdGkiOiI4MDgyNjZhYWZhZDg1ZDJmNzZmODMwOTM0MTI1YTU3M2UyMjExMDU2MDI4ODJhNGQwMDdjMmNlNDRmNDRiNDcxOTVhNzYyMzg0YTFjYTc5MiIsImlhdCI6MTc4MjY4Mjk4OS40MjEzODIsIm5iZiI6MTc4MjY4Mjk4OS40MjEzODcsImV4cCI6MjQxMzgzNDk4OS40MTQ2MzgsInN1YiI6ImNhOWU2ODJmLTk3MmUtNDQwMC1hZTk0LTIwMTNjNTI1MWQ5NiIsInNjb3BlcyI6WyJpbnRlcmZhY2U6YWlycG9ydENoYXJ0cyJdfQ.fpe9LYMNVLeGlOP91pNic8qD0vluZyJdKIuQVnSwLBrGKxf8WtLWXN37D51AuR1qKMIghQDJ2rhf3NYiuYF9DeSTU84vjEjL8rlyMcRrsa8KJxRxlmGxQ5HWwMgFTLbEN61_ocfha66bXnHW-6dfhsJ0iC86PxAnYhFdggo2eUeExWQ_oZF2cTMg2x6xIm37cBcYL9LZN8T43NAu0wlN3qjyJUIUmPU1KD96FgohPJIn8AqI-h8CoCISnOfOITqhK4EgOIIV9viiXcBqv1CzSpYypOJcFFf2XQTDvfK93XnUBJPTo-Y_meB8XqFYfkwdQXgs6O-JCef9pojnNKRNGtgnVuiOXvI2RD7IAPPEJxv8yZ7W1BIciyMGHbHV8ZF959M4XL6n2oKD-vsE-tJe3JBsbP6MPc14gCmPw_zQ-nCK3kGS0rhoZHPcmRl0Gb-OYgn9HWybnI9m4-BOOoqtWkaqQt1nwhIFVTcwaBXy1jndU3I-0uyyBY88_GQQBSZ85sOgSmDVJOkHOrnDV6nxrLYRtUQigNfJ-m7IFfOQoRjFmtoHcswhjfrrHEI1laNSsZg6I_9eO-S6ccyxSS5QJtEaOM-wOlM6rDsswny2Q5QxCAL9VlZT3YMzz5ZCpprK_YpNmQoT-iGAdI0w2CJssDAGGreggc5t8XpwpdSUsfo"></iframe>

=== ":material-map-legend: Visual Charts"
    <div class="ccv-viewer" data-lang="en">
    <ul class="ccv-lista">
    <li><a href="https://aisweb.decea.mil.br/cartas/visuais/rea/ccv-rea-wh1-belo-horizonte_rea_20261126.pdf" target="_blank" rel="noopener">CCV REA WH1-Belo Horizonte</a></li>
    <li><a href="https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wh2-belo-horizonte_reh_20261126.pdf" target="_blank" rel="noopener">CCV REH WH2-Belo Horizonte</a></li>
    </ul>
    </div>

    Source: [AISWEB](https://aisweb.decea.mil.br/?i=cartas){ target="_blank" }.

=== ":material-weather-partly-cloudy: Weather"
    <div class="tma-meteo" data-lat="-19.750" data-lon="-43.946" data-zoom="8" data-lang="en"></div>

=== ":material-radar: VATSIM Traffic"
    [:material-radar: Traffic](https://vatsim-radar.com/?airport=SBCF){ .md-button .btn-vatsim-custom target="_blank" }

## :material-map-outline: Map

Click a volume to see its limits and class. Use the layer control to change the base map and toggle the volumes.

The **Visual corridors (REA)** layer shows the 25 REAs and the aerodrome gates. Solid magenta: **recommended** route (class D, APP clearance before entering); dashed blue: **mandatory** route in class G, with coordination on an FCA. Click a segment to see the tracks, altitudes and contact. Details in [Visual corridors (REA)](#visual-corridors-rea).

The **Helicopter routes (REH)** layer (23 routes) is off by default. Solid lines are class D segments, dashed lines class G, and orange segments are recommended; names show up when zoomed in. See [Helicopters (REH)](#helicopters-reh).

<div class="fir-map-top">
    <div id="mapa-tma" class="mapa"></div>
</div>

## :material-layers-outline: Volumes

| Volume | Limits | Class |
| --- | --- | :---: |
| [Belo Horizonte 2](#vfr-circulation) (Visual sector) | 4100 FT – 5500 FT | <span class="classe-badge classe-c">C</span> |
| Belo Horizonte 1 | 5500 FT – FL195 | <span class="classe-badge classe-a">A</span> <span class="classe-badge classe-c">C</span> |
| Belo Horizonte CTR | GND – 5500 FT | <span class="classe-badge classe-c">C</span> |
| Confins CTR | GND – 5500 FT | <span class="classe-badge classe-d">D</span> |
| Belo Horizonte ATZ (Pampulha) | GND – 4500 FT | — |
| Confins ATZ | GND – 4500 FT | — |
| Lagoa Santa ATZ | GND – 4500 FT | — |

## :material-view-grid-outline: APP Sectorization

The APP is split into sectors, each with its own position and frequency in the package. The split is the same as in the AIP after the TMA-BH Project[^amdt]: sectors T1 to T4 are sectors 01 to 04, the Confins final joins sectors 05 and 06, and the Pampulha final joins sectors 07 and 08. Turn on the **APP sectors (elementary)** layer on the map to see them, or the layer of a combined position to see the consolidated area it covers. Who takes over a closed sector is shown under [Combined positions](#combined-positions) and in the [coverage](#top-down-coverage) diagram.

Pick an area in the list: the whole TMA (one position for everything), a combined position or an elementary sector. The area is filled, with its vertical limits below the name; the rest of the TMA is grey. Hatched: the part of the sector that belongs to a final below the final's ceiling (FL090 at SBBH, FL110 at SBCF).

<div class="setor-viewer" data-lang="en" markdown="block">
<figure data-grupo="total" data-titulo="SBWH_APP" data-info="129.100 · takes over SBWH_N_APP, SBWH_S_APP, SBWH_V_APP" markdown="span">
  ![Combined position SBWH_APP: the whole Belo Horizonte TMA](img/sbwh-comb-app.svg){ loading=lazy }
</figure>

<figure data-grupo="comb" data-titulo="SBWH_N_APP" data-info="119.650 · takes over SBWH_T1_APP, SBWH_T2_APP, SBWH_T3A_APP" markdown="span">
  ![Combined position SBWH_N_APP: sectors T1, T2 and T3A, to the west, north and northeast](img/sbwh-comb-n.svg){ loading=lazy }
</figure>

<figure data-grupo="comb" data-titulo="SBWH_S_APP" data-info="128.550 · takes over SBWH_T3B_APP, SBWH_T4_APP" markdown="span">
  ![Combined position SBWH_S_APP: sectors T3B and T4, to the east and south](img/sbwh-comb-s.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T1" data-info="SBWH_T1_APP · 119.300 · 5500 FT – FL195" markdown="span">
  ![Sector T1 of Belo Horizonte APP, to the west, 5500 ft – FL195](img/sbwh-setor-t1.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T2" data-info="SBWH_T2_APP · 119.325 · 5500 FT – FL195" markdown="span">
  ![Sector T2 of Belo Horizonte APP, to the north and northwest, 5500 ft – FL195](img/sbwh-setor-t2.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T3A" data-info="SBWH_T3A_APP · 119.675 · 5500 FT – FL195" markdown="span">
  ![Sector T3A of Belo Horizonte APP, to the northeast, 5500 ft – FL195](img/sbwh-setor-t3a.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T3B" data-info="SBWH_T3B_APP · 120.225 · 5500 FT – FL195" markdown="span">
  ![Sector T3B of Belo Horizonte APP, to the east, 5500 ft – FL195](img/sbwh-setor-t3b.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="T4" data-info="SBWH_T4_APP · 128.575 · 5500 FT – FL195" markdown="span">
  ![Sector T4 of Belo Horizonte APP, to the south, 5500 ft – FL195](img/sbwh-setor-t4.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="FCF" data-info="SBCF_F_APP · 119.100 · 5500 FT – FL110" markdown="span">
  ![Sector FCF, Confins final, of Belo Horizonte APP, 5500 ft – FL110](img/sbwh-setor-fcf.svg){ loading=lazy }
</figure>

<figure data-grupo="elem" data-titulo="FBH" data-info="SBBH_F_APP · 120.200 · 5500 FT – FL090" markdown="span">
  ![Sector FBH, Pampulha final, of Belo Horizonte APP, 5500 ft – FL090](img/sbwh-setor-fbh.svg){ loading=lazy }
</figure>
</div>

| Sector | Position | Frequency | Limits | Role |
| :---: | --- | --- | --- | --- |
| **T1** | `SBWH_T1_APP` | **119.300** | 5500 FT – FL195 | **West feeder**: SBBH arrivals from the northwest (UMGIV) and departures to the west and southwest (DEUCA, MIMIP, OLEAR) |
| **T2** | `SBWH_T2_APP` | **119.325** | 5500 FT – FL195 | **North feeder**: SBCF arrivals from the northwest and northeast (BOGUP, KUBLU) and departures to the north (GIMPO, PABES, RORIP) |
| **T3A** | `SBWH_T3A_APP` | **119.675** | 5500 FT – FL195 | **Northeast sector**: departures to the northeast and east (ANSEM, EGBIG, KADOR, TILTA) |
| **T3B** | `SBWH_T3B_APP` | **120.225** | 5500 FT – FL195 | **East feeder**: arrivals from the east via NIPDA (SBCF and SBBH) and departures to the east (MEXUS, UGULO, PANAS) |
| **T4** | `SBWH_T4_APP` | **128.575** | 5500 FT – FL195 | **South feeder**: arrivals from the south and southeast (APORT, ILMEP, CF036, BH163) and departures to the south (GAZAR, MAVGU) |
| **FCF** | `SBCF_F_APP` | **119.100** | 5500 FT – FL110 | **Final** for SBCF (and SBLS), along the 16/34 axis |
| **FBH** | `SBBH_F_APP` | **120.200** | 5500 FT – FL090 | **Final** for SBBH, along the 13/31 axis |
| **V** | `SBWH_V_APP` | **120.225** | 4100 FT – 5500 FT | **Visual sector**: Belo Horizonte TMA 2 and the VFR corridors |

- **Feeder:** receives arrivals from the ACC, builds the sequence and hands the aircraft to the final already spaced and descending. It also handles the departures that cross it. In the TMA-BH all T sectors go from 5500 ft to FL195; there is no separate high layer.
- **Final:** receives from the feeders, adjusts the spacing on final and transfers to the Tower. The Confins final goes up to **FL110** and the Pampulha final up to **FL090**; above that, the area belongs to the sector below.
- **Final closed:** the part of the final inside each T sector goes to that sector and, with it closed, to its combined position (FBH, for example, is split between T1, under `SBWH_N_APP`, and T3B and T4, under `SBWH_S_APP`).
- **Visual sector:** controls VFR traffic on the REAs and REHs of Belo Horizonte TMA 2 (4100 to 5500 ft), below the other sectors. It doesn't show in the selector above because it is on another layer; see [VFR circulation](#vfr-circulation) and the **Visual corridors (REA)** layer on the map.

### Combined positions

| Position | Frequency | Takes over |
| --- | --- | --- |
| `SBWH_APP` | **129.100** | `SBWH_N_APP`, `SBWH_S_APP`, `SBWH_V_APP` |
| `SBWH_N_APP` | **119.650** | `SBWH_T1_APP`, `SBWH_T2_APP`, `SBWH_T3A_APP` |
| `SBWH_S_APP` | **128.550** | `SBWH_T3B_APP`, `SBWH_T4_APP` |

The finals (`SBCF_F_APP` and `SBBH_F_APP`) are not part of any combination: when closed, each part goes to the T sector below it, or to the combined position covering it.

## :material-headset: ATC Units

| Code | Abbr. | Callsign | Frequency | Remarks |
| --- | --- | --- | --- | --- |
| **SBWH_APP** | `WH` | Belo Horizonte Control | **129.100** |  |
| **SBBH_TWR** | `TBH` | Belo Horizonte Tower | **118.000** |  |
| **SBCF_TWR** | `TCF` | Confins Tower | **118.200** |  |
| **SBLS_R_TWR** | `RLS` | Lagoa Santa Radio | **122.850** |  |

## :material-arrow-down-bold-box-outline: Top-down coverage

Read from bottom to top: when a position is offline, the airspace falls to the next online position above.

??? info "Show coverage diagram"
    ```mermaid
    ---
    config:
      flowchart:
        wrappingWidth: 1000
    ---
    flowchart BT
        p0["SBBS_CTR"]:::ctr
        g0["<span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBBS_NE_CTR</span><span style='display:inline-block;margin:0 6px;padding:8px 14px;border:2px solid rgb(138,86,201);background:var(--md-mermaid-node-bg-color);color:var(--md-mermaid-label-fg-color)'>SBBS_SE_CTR</span>"]:::grpctr
        p1["SBBS_E_CTR"]:::ctr
        p2["SBWH_APP"]:::app
        p3["SBBH_TWR"]:::twr
        p4["SBCF_TWR"]:::twr
        p5["SBLS_R_TWR"]:::twr
        a0(["Belo Horizonte TMA"]):::esp --> p2
        a1(["Belo Horizonte CTR<br>Belo Horizonte ATZ (Pampulha)"]):::esp --> p3
        a2(["Confins CTR<br>Confins ATZ"]):::esp --> p4
        a3(["Lagoa Santa ATZ"]):::esp --> p5
        g0 --> p0
        p1 --> g0
        p2 --> p1
        p3 --> p2
        p4 --> p2
        p5 --> p2
        classDef esp stroke-dasharray:4 3
        classDef twr stroke:#2e9e5b,stroke-width:2px
        classDef app stroke:#2f7fd1,stroke-width:2px
        classDef ctr stroke:#8a56c9,stroke-width:2px
        classDef grpctr fill:none,stroke:#8a56c9,stroke-dasharray:4 3
    ```

---

## :material-account-group-outline: Opening positions

The package splits the TMA into seven sectors and a visual sector, but on the network there is almost always a single controller, on `SBWH_APP`. Opening sectors follows the VATSIM Brasil [ATC Sector Opening Policy](https://vatsim.com.br/documentos/politica-de-abertura-de-setores-atc){ target="_blank" }.

!!! warning "There is no formal opening sequence"
    The sectors to open are set by the **Operations Department**, under the policy. Do not open a sector or a combined position on your own just because traffic has picked up.

With any combination open, each position takes over the sectors of the closed positions below it: `SBWH_N_APP` the west, north and northeast (T1, T2, T3A), `SBWH_S_APP` the east and south (T3B, T4), `SBWH_V_APP` Belo Horizonte TMA 2, and `SBWH_APP` everything (see [APP Sectorization](#app-sectorization), [Combined positions](#combined-positions) and the [coverage](#top-down-coverage) diagram).

### Lagoa Santa inside the TMA

SBLS is 5 NM from SBCF, inside the Confins CTR, and has only a Radio position in the package. With the Radio offline, the APP (or the position covering it) provides flight information service in the ATZ.

| Aerodrome | Limits | Position | Callsign | Frequency |
| :--- | :--- | :--- | :--- | :---: |
| **SBLS** (Lagoa Santa) | ATZ GND – 4500 FT | `SBLS_R_TWR` | Rádio Lagoa Santa | **122.850** |

- SBLS is a military aerodrome (PAMALS). The package has RNP approaches to both runways (the one to runway 13 from AKPUV, OSOMI and TISLO, the same IAFs as SBCF 16) and only the OMNI for departures.
- Coordinate IFR departures and arrivals with the Radio, and any SBLS traffic on the SBCF axis with Confins Tower.

---

## :material-cog-outline: TMA configuration

The TMA works with the runways in use at its two main aerodromes. Each Tower picks the runway from the wind and the rules on the aerodrome page. The APP needs to know the combination, because it sets the STARs, SIDs and approaches in use.

| Aerodrome | Configurations | Preferential | Details |
| :---: | :--- | :--- | :--- |
| **SBCF** | **16** or **34** | 16, with a tailwind up to 7 kt and a dry runway | [SBCF](../../aerodromos/sbbs-brasilia/twr/SBCF.en.md#preferential-runway-system) |
| **SBBH** | **13** or **31** | None: follows the wind | [SBBH](../../aerodromos/sbbs-brasilia/twr/SBBH.en.md) |

The two runways are nearly parallel (16/34 and 13/31), so in practice both aerodromes operate together to the **south** (**SBCF 16 · SBBH 13**) or to the **north** (**SBCF 34 · SBBH 31**).

!!! warning "SBBH 31 has no straight-in approach"
    The only IAC for SBBH runway 31 is the **RNP A**, which ends in a circling or in the **visual prescribed track** (visual landmarks down to the runway). There are no straight-in minima. With ceiling or visibility below the circling minima (**MDA 3390 ft**, **3700 m** for CAT C), runway 31 takes no IFR arrivals: agree with the Tower on using runway 13.

---

## :material-airplane-landing: Arrivals

STARs change often, so this page doesn't list them one by one. Always check the current chart in the **Aeronautical Charts** tab under [Useful Information](#useful-information). The charts below are from the 26 NOV 2026 AIRAC, which brought the TMA-BH Project STARs[^cartas].

- All STARs are **RNAV 1** (GNSS or DME/DME/IRU); the SBBH **NELOD** STARs require **GNSS**. Aircraft without GNSS fly the STAR only with ATS surveillance.
- **Aircraft without RNAV, or not flying the STAR:** handle case by case. Usually give **direct headings** to the IAF or **vector** to final, with explicit level and speed.
- The STAR depends on the **runway in use**: letter **A** is for 16 (SBCF) or 13 (SBBH), letter **B** for 34 or 31. If the runway changes, clear the STAR for the new runway again.
- **SBBH** STARs are for **CAT A, B and C** aircraft only.
- Follow the chart's level restrictions. Once vectored off the STAR, the aircraft no longer has to meet them: give level and speed explicitly.
- STARs end at the **IAF** of the approach procedure. From there, clear the approach or vector to final.

| Entry | SBCF 16 | SBCF 34 | SBBH 13 | SBBH 31 |
| :--- | :--- | :--- | :--- | :--- |
| **Northwest** (VULAD, REINA, NITGI, GEVMI, LUVSU) | BOGUP 1A → OSOMI | BOGUP 1B → CF199 | UMGIV 1A → EGUXA | UMGIV 1B → GERBO |
| **Northeast** (USVOL, ISNEM, OPTEB) | KUBLU 1A → AKPUV | KUBLU 1B → CF199 | — | — |
| **South** (AROVA, KIBAP) | APORT 1A → CF153 | KIMUS 2B → VADON | ILMEP 1A → TEDIP | ILMEP 1B → GERBO |
| **East and southeast** (NIPDA, PULKU, TOKUR, DAKDA) | KUGUT 2A → CF172 | KIMUS 2B → VADON | NELOD 1A → TEDIP | NELOD 1B → TIDPA |

There is no STAR from the northeast to SBBH: those arrivals are vectored or join the NELOD (NIPDA).

### Holdings

Holdings published on the STARs (inbound course and turn direction):

| Aerodrome | Fix | STAR | Course | Turns |
| :---: | :---: | :--- | :---: | :---: |
| SBCF | **CF161** | BOGUP 1A | 146° | Left |
| SBCF | **CF137** | BOGUP 1B | 146° | Left |
| SBCF | **CF167** | KUBLU 1A | 242° | Right |
| SBCF | **CF141** | KUBLU 1B | 242° | Right |
| SBCF | **CF119** | APORT 1A | 044° | Right |
| SBCF | **CF151**, **CF036**, **CF142** | KIMUS 2B | 082°, 359°, 271° | Left, left, right |
| SBCF | **KUGUT** | KUGUT 2A | 342° | Right |
| SBBH | **BH156** | UMGIV 1A, 1B | 164° | Left |
| SBBH | **BH137** | ILMEP 1A | 052° | Left |
| SBBH | **BH152** | ILMEP 1B | 081° | Left |
| SBBH | **BH142**, **BH163** | NELOD 1A | 255°, 360° | Left |
| SBBH | **BH128**, **BH163** | NELOD 1B | 229°, 360° | Right, left |

Missed approaches end in a hold at **VADON** (SBCF 16, 8000 ft), **OSOMI** (SBCF 34, 7000 ft) and **PUMAT** (SBBH 31, 7000 ft). On SBBH 13, the missed approach climbs to 8000 ft on heading 134 and expects instructions.

### Most used approaches

The normal instrument approach procedure (IAC) for each runway, the RNP alternative and the special-use ones. The **IAF** is where the STAR ends; the approach starts there.

=== "SBCF"
    | Runway | Standard | IAF | RNP alternative | Others |
    | :---: | :--- | :---: | :--- | :--- |
    | **16** | **ILS X** (GNSS, RNP 1 or RNAV 1) | OSOMI, AKPUV, TISLO | RNP Z | **From the APORT and KUGUT STARs:** ILS Y, RNP Y or RNP X, from CF153 or CF172 (RF required). Without GNSS: ILS Z or LOC Z (DME arc from AKPUV and TISLO) and VOR |
    | **34** | **ILS X** (GNSS, RNP 1 or RNAV 1) | KUGUT, VADON | RNP Z | **From the BOGUP and KUBLU STARs:** ILS Y or RNP Y, from CF199 (RF required). Without GNSS: ILS Z or LOC Z and VOR (from KUGUT only) |

    - Both runways have CAT I ILS (DA 200 ft). The runway 16 missed approach climbs to **8000 ft** towards VADON; runway 34 climbs to **7000 ft** towards OSOMI.
    - The RNP X charts use a 2.8° path; Y and Z use 3.0°. The charts don't say when to prefer one or the other.
    - **NAV APV 16 and 34:** F-39 only (CAT E). Don't clear other aircraft for it.

=== "SBBH"
    | Runway | Standard | IAF | Alternative | Others |
    | :---: | :--- | :---: | :--- | :--- |
    | **13** | **RNP Z** (LNAV, 3.5° path) | EGUXA, TEDIP | — | Without GNSS: **LOC** (DME arc from TEDIP). There is no ILS |
    | **31** | **RNP A** (circling or visual prescribed track) | GERBO, TIDPA | — | Circling only (MDA 3390 ft); no straight-in approach |

    - All SBBH IACs are for **CAT A, B and C** only.
    - On the **RNP A 31**, an aircraft going around from the visual track flies direct to BH037 (at least 3500 ft), climbs to 7000 ft and holds at PUMAT.

- **Without GNSS:** the conventional versions use VOR, LOC and DME and serve aircraft that cannot fly RNAV.

<small>Source: SBCF and SBBH IAC charts on AISWEB (AIRAC AMDT 2612A2). The charts don't say which procedure is standard; the criterion here is CAT I ILS from the IAF where the STAR ends, or RNP where there is no ILS.</small>

---

## :material-airplane-takeoff: Departures

SIDs also change often and are not listed one by one. Check the current chart in the **Aeronautical Charts** tab.

- All SIDs are **RNAV 1**, except each aerodrome's **OMNI**. SBBH's NICAR 1A and EROGA 1B require **GNSS**. On the OMNI the aircraft climbs on the runway heading to the chart altitude and **expects instructions**: vector it as soon as it calls.
    - **SBCF OMNI:** heading 162 (runway 16) or 342 (runway 34). On 16, right turn from 3300 ft and left turn only from 4700 ft.
    - **SBBH OMNI:** heading 134 up to 5000 ft (runway 13) or 314 up to 3600 ft (runway 31), then a turn to either side.
- The SID depends on the **runway in use** and the **exit fix** in the flight plan.
- **SBBH** SIDs are for **CAT A, B and C** aircraft only and require initial climb gradients of 6.1 to 6.5%.
- Pilots who cannot meet the SID altitude restrictions or gradient tell ATC **before takeoff**.
- Climb departures to **cruise level** whenever possible: release the climb above the SID restrictions as soon as there is no conflict with arrivals.

| Exit | SBCF 16 | SBCF 34 | SBBH 13 | SBBH 31 |
| :--- | :--- | :--- | :--- | :--- |
| **West and southwest** (DEUCA, MIMIP, OLEAR) | BIXEM 1A; EKUBA 1C | MUKAN 1B | OPTUK 1A; UTMEB 1C (DEUCA, KONPO) | SIBON 1B |
| **North** (GIMPO, PABES, RORIP) | ENLUN 1A (PABES, RORIP); BIXEM 1A (GIMPO); BUSUP 1C | ARSEB 1D; ISRUG 1B; ISLEX 1B (PABES) | ARMOM 1A | TRIVI 1B |
| **Northeast** (ANSEM, EGBIG, KADOR, TILTA) | ENLUN 1A | ISLEX 1B | ASBEG 1A | EROGA 1B |
| **East** (MEXUS, UGULO, PANAS) | ENLUN 1A (MEXUS); NEBUS 1A (UGULO) | ISLEX 1B (MEXUS); OPTIV 1B (UGULO) | NICAR 1A | EROGA 1B |
| **South** (GAZAR, MAVGU) | NEBUS 1A; KUGUT 1C | OPTIV 1B | OPTUK 1A; UTMEB 1C (GAZAR) | IVROD 1B |

- **"Low" SIDs** (BUSUP 1C, EKUBA 1C and KUGUT 1C at SBCF, UTMEB 1C at SBBH): cap the aircraft at **8000 or 9000 ft** early in the departure; above that, the climb depends on APP instructions. The charts don't say when to use them instead of the normal SID: it's ATC's choice.

**Next unit by departure direction:**

- **West, north, northeast and east:** Brasília ACC.
- **South and southeast** (GAZAR, MAVGU, PANAS): Curitiba ACC. The FIR boundary runs across the south of the TMA: part of sector T4 is already in the Curitiba FIR.

!!! question "To review"
    No chart says how to choose between the normal SID and the "low" one (suffix C) to the same fix. The text above assumes it is at the APP's discretion; confirm with the Operations Department.

---

## :material-call-split: TMA circulation

The TMA's STARs and SIDs cross at several points. The charts separate most of these crossings **vertically**: the arrival passes above or below the departure thanks to the level restrictions. This separation depends on both aircraft meeting the restrictions. With a **direct**, a **vector** or a **cancelled restriction**, it may be lost.

The maps below show arrivals (solid line) and departures (dashed) in both configurations, with the **potential conflict points**: crossings where the levels expected from the charts are less than 4000 ft apart.

- :material-circle:{ style="color:#dc2626" } **Red:** less than 2000 ft. The chart's vertical separation is small; treat it as a conflict.
- :material-circle:{ style="color:#ea580c" } **Orange:** 2000 to 4000 ft. Separated by the charts, but the margin goes away with a direct or a released climb.

=== "SBCF 16 · SBBH 13"
    <figure markdown="span">
      ![Belo Horizonte TMA circulation with SBCF 16 and SBBH 13: arrivals and departures of both aerodromes and seven potential conflict points](img/sbwh-circulacao-16-13.svg){ loading=lazy }
    </figure>

    | Point | Arrival | Departure | Expected level (arrival / departure) |
    | :---: | :--- | :--- | :--- |
    | **1** | SBCF KUBLU 1A | SBCF BUSUP 1C | FL120 / FL120 |
    | **2** | SBBH UMGIV 1A | SBCF EKUBA 1C | FL110 / FL125 |
    | **3** | SBBH ILMEP 1A | SBBH OPTUK 1A | FL105 / FL125 |
    | **4** | SBBH NELOD 1A | SBBH OPTUK 1A | 9000 FT / 9000 FT |
    | **5** | SBBH NELOD 1A | SBBH UTMEB 1C, SBCF KUGUT 1C | 9500 FT / 7500 FT–FL110 |
    | **6** | SBBH NELOD 1A | SBBH NICAR 1A | FL100 / FL105 |
    | **7** | SBBH ILMEP 1A | SBBH UTMEB 1C | FL120 / 9000 FT |

=== "SBCF 34 · SBBH 31"
    <figure markdown="span">
      ![Belo Horizonte TMA circulation with SBCF 34 and SBBH 31: arrivals and departures of both aerodromes and two potential conflict points](img/sbwh-circulacao-34-31.svg){ loading=lazy }
    </figure>

    | Point | Arrival | Departure | Expected level (arrival / departure) |
    | :---: | :--- | :--- | :--- |
    | **1** | SBBH ILMEP 1B, UMGIV 1B | SBBH EROGA 1B | 8000 FT / FL110 |
    | **2** | SBBH NELOD 1B | SBBH EROGA 1B | FL100 / FL125 |

!!! tip "At the conflict points"
    - Before giving a **direct** or **cancelling a restriction** for an aircraft that passes a marked point, check the traffic on the other flow.
    - Prefer keeping the chart restrictions near these points and release the climb or descent **after** the crossing.
    - With split positions, points on the boundary between two sectors call for **coordination** between them.
    - With SBCF 16 and SBBH 13, the southeast of the TMA (points 4 to 6) concentrates the SBBH NELOD arrivals and both aerodromes' departures to the south and east.

<small>How the maps are made: routes come from the sector package SIDs and STARs. The expected level at each crossing is an **estimate**: the arrival descends at 3° to the threshold and the departure climbs at 500 ft per NM, always held to the chart restrictions (AIRAC AMDT 2612A2). Crossings within 5 NM of the threshold belong to the Tower and are not shown.</small>

---

## :material-swap-horizontal: Transfers

General rules are in the [Coordination and Transfer Manual](../../../documentos/manuais/coordenacao-transferencia/02-transferencia.en.md#who-hands-over-to-whom-and-when). In the TMA-BH:

| From | To | When | How the aircraft arrives |
| :--- | :--- | :--- | :--- |
| **ACC** | **APP** | At the TMA boundary, over the STAR entry fix | Cleared on the STAR, at the fix's [transfer](#transfer-points-and-levels) level |
| **APP** | **ACC** | Approaching the TMA boundary (lateral or FL195) | On the SID, climbing to cruise level whenever possible |
| **APP** | **TWR** | Established on final, around **8 to 10 NM** from the threshold | Separated from the aircraft ahead on final |
| **TWR** | **APP** | Right after takeoff | On the SID or the OMNI heading |
| **Sector** | **Final** (`*_F_APP`) | When descending below FL110 (SBCF) or FL090 (SBBH) near the aerodrome | On the STAR, with the sequence built |

- At SBCF, the Tower only tells the aircraft to call the APP when it instructs so with the takeoff clearance. The initial call is **only** "Controle Belo Horizonte, [callsign]", with nothing else[^ad20-cf].
- At SBCF, turboprops and piston aircraft expect a **vector** or a **direct** to a fix right after takeoff[^ad20-cf].

### Transfer points and levels

Arrivals to Belo Horizonte APP. The handing-over unit clears the descent to the **level in the table** and transfers the aircraft **over the fix**; from there, the APP continues the descent along the STAR.

<figure markdown="span">
  ![Belo Horizonte TMA map with the arrival transfer fixes: Brasília ACC at BOGUP, UMGIV, KUBLU, APORT, ILMEP and NIPDA; Curitiba ACC at CF036 and BH163, each with the descent level per destination](img/sbwh-transferencias.svg){ loading=lazy }
  <figcaption>Each arrow is a transfer fix, in the colour of the handing-over unit. Below the fix, the destination and the level the descent is already cleared to.</figcaption>
</figure>

| From | Fix | Destination | Descent cleared to | STAR |
| :--- | :---: | :---: | :---: | :--- |
| **Brasília ACC** (`SBBS_CTR`) | **BOGUP** | SBCF 16 | **FL140** | BOGUP 1A |
| **Brasília ACC** (`SBBS_CTR`) | **BOGUP** | SBCF 34 | **FL160** | BOGUP 1B |
| **Brasília ACC** (`SBBS_CTR`) | **UMGIV** | SBBH | **FL150** | UMGIV 1A, 1B |
| **Brasília ACC** (`SBBS_CTR`) | **KUBLU** | SBCF | **FL190** | KUBLU 1A, 1B |
| **Brasília ACC** (`SBBS_CTR`) | **APORT** | SBCF | **FL190** | APORT 1A, KIMUS 2B |
| **Brasília ACC** (`SBBS_CTR`) | **ILMEP** | SBBH | **FL160** | ILMEP 1A, 1B |
| **Brasília ACC** (`SBBS_CTR`) | **NIPDA** | SBCF 16 | **FL150** | KUGUT 2A |
| **Brasília ACC** (`SBBS_CTR`) | **NIPDA** | SBCF 34 | **FL120** | KIMUS 2B |
| **Brasília ACC** (`SBBS_CTR`) | **NIPDA** | SBBH 13 | **10000 FT** | NELOD 1A |
| **Brasília ACC** (`SBBS_CTR`) | **NIPDA** | SBBH 31 | **FL170** | NELOD 1B |
| **Curitiba ACC** (`SBCW_CTR`) | **CF036** | SBCF | **FL150** | KUGUT 2A, KIMUS 2B (via TOKUR) |
| **Curitiba ACC** (`SBCW_CTR`) | **BH163** | SBBH | **10000 FT** | NELOD 1A, 1B (via DAKDA) |

Departures have no transfer level: the APP climbs the aircraft to **cruise level** whenever possible and transfers it when approaching the TMA boundary.

!!! question "To review"
    There is no published letter of agreement for the TMA-BH. The levels in the table come from the **first STAR restriction** at or right after the fix, capped at **FL190** (the TMA top is FL195). Confirm with the Operations Department.

### Departure directs

SIDs end at the fixes below, outside the TMA. To speed up the flow, the APP may clear a **direct** to them when traffic allows; the aircraft leaves the SID and is transferred to the unit in the table when approaching the TMA boundary.

<figure markdown="span">
  ![Belo Horizonte TMA map with the departure fixes: DEUCA, MIMIP, OLEAR, GIMPO, PABES, RORIP, ANSEM, EGBIG, KADOR, TILTA, MEXUS and UGULO for Brasília ACC; PANAS, GAZAR and MAVGU for Curitiba ACC, each with the departure aerodromes](img/sbwh-diretos-saidas.svg){ loading=lazy }
  <figcaption>Each arrow leaves the TMA towards a departure fix, in the colour of the receiving unit. Below the fix, the aerodromes whose departures go through it.</figcaption>
</figure>

| To | Fix | Origin | SID |
| :--- | :---: | :---: | :--- |
| **Brasília ACC** (`SBBS_CTR`) | **DEUCA** | SBCF, SBBH | SBCF BIXEM 1A, EKUBA 1C, MUKAN 1B; SBBH OPTUK 1A, SIBON 1B, UTMEB 1C |
| **Brasília ACC** (`SBBS_CTR`) | **MIMIP** | SBCF, SBBH | SBCF BIXEM 1A, EKUBA 1C, MUKAN 1B; SBBH OPTUK 1A, SIBON 1B |
| **Brasília ACC** (`SBBS_CTR`) | **OLEAR** | SBCF, SBBH | SBCF BIXEM 1A, EKUBA 1C, MUKAN 1B; SBBH OPTUK 1A, SIBON 1B |
| **Brasília ACC** (`SBBS_CTR`) | **GIMPO** | SBCF, SBBH | SBCF BIXEM 1A, ISRUG 1B; SBBH ARMOM 1A, TRIVI 1B |
| **Brasília ACC** (`SBBS_CTR`) | **PABES** | SBCF, SBBH | SBCF ARSEB 1D, BUSUP 1C, ENLUN 1A, ISLEX 1B; SBBH ARMOM 1A, TRIVI 1B |
| **Brasília ACC** (`SBBS_CTR`) | **RORIP** | SBCF, SBBH | SBCF ARSEB 1D, BUSUP 1C, ENLUN 1A, ISRUG 1B; SBBH ARMOM 1A, TRIVI 1B |
| **Brasília ACC** (`SBBS_CTR`) | **ANSEM** | SBCF, SBBH | SBCF ENLUN 1A, ISLEX 1B; SBBH ASBEG 1A, EROGA 1B |
| **Brasília ACC** (`SBBS_CTR`) | **EGBIG** | SBCF, SBBH | SBCF ENLUN 1A, ISLEX 1B; SBBH ASBEG 1A, EROGA 1B |
| **Brasília ACC** (`SBBS_CTR`) | **KADOR** | SBCF, SBBH | SBCF ENLUN 1A, ISLEX 1B; SBBH ASBEG 1A, EROGA 1B |
| **Brasília ACC** (`SBBS_CTR`) | **TILTA** | SBCF | SBCF ENLUN 1A |
| **Brasília ACC** (`SBBS_CTR`) | **MEXUS** | SBCF, SBBH | SBCF ENLUN 1A, ISLEX 1B; SBBH EROGA 1B, NICAR 1A |
| **Brasília ACC** (`SBBS_CTR`) | **UGULO** | SBCF, SBBH | SBCF NEBUS 1A, OPTIV 1B; SBBH EROGA 1B, NICAR 1A |
| **Curitiba ACC** (`SBCW_CTR`) | **PANAS** | SBBH | SBBH EROGA 1B, NICAR 1A |
| **Curitiba ACC** (`SBCW_CTR`) | **GAZAR** | SBCF, SBBH | SBCF KUGUT 1C, NEBUS 1A, OPTIV 1B; SBBH IVROD 1B, OPTUK 1A, UTMEB 1C |
| **Curitiba ACC** (`SBCW_CTR`) | **MAVGU** | SBCF, SBBH | SBCF KUGUT 1C, NEBUS 1A, OPTIV 1B; SBBH IVROD 1B, OPTUK 1A |

- Give the direct only when the fix is in the aircraft's flight plan.
- Before the direct, check the [conflict points](#tma-circulation) with arrivals: the direct takes the aircraft off the SID restrictions.
- UTMEB 1C also ends at **KONPO**, inside the TMA to the southwest; from there the aircraft continues on the airway.

---

## :material-speedometer: Speeds and separation

| Situation | Value |
| :--- | :--- |
| Below FL100 | **250 kt** maximum |
| Curved (RF) legs of the SBCF ILS Y and RNP | **210 kt** maximum (chart) |
| Radar separation | **5 NM** or **1000 ft** |
| IFR on the RNP final or departure of SBBH runways 13/31 × VFR on the REAs and REHs | Composite separation **2.5 NM × 500 ft**, VMC only[^enr21] |

The SBBH composite separation does not apply with degraded frequency (TWR or the sector's APP) or loss of radar contact, and **the OMNI SIDs cannot be used** while it is being applied[^enr21].

---

## :material-clipboard-text-outline: Special procedures

- **Go-around off the profile at SBCF with communication failure:** climb to **8800 ft** (runway 16) or **6200 ft** (runway 34) and fly towards the IAF of the procedure in use[^ad22-cf].
- **Gradients at SBCF 16:** an aircraft going around off the profile keeps at least **2.7% up to 8300 ft**; one leaving the SID profile on ATC instruction keeps at least **3.6% up to 6700 ft**[^ad22-cf].
- **AFIL flight plans:** Belo Horizonte APP does not accept AFIL from aircraft taking off from aerodromes without an ATS unit inside the TMA and the CTRs. Those that will enter controlled airspace file the plan beforehand[^ad22-cf].
- **SBCF:** no operations by aircraft without radio or transponder, gliders or powered ultralights[^ad20-cf].
- **SBCF 34:** on approach, don't mistake SBLS, to the right of the path, for SBCF.

---

## :material-airplane: VFR circulation

!!! abstract "Visual navigation documents"
    - **Circular:** [AIC N 27/26 – Circulação VFR na TMA-BH](https://publicacoes.decea.mil.br/publicacao/aic-n-2726){ target="_blank" } (replaces AIC N 20/24)
    - **Circular:** [AIC N 25/26 – Projeto TMA BH: alterações no espaço aéreo da TMA-BH e procedimentos em aeroportos associados](https://publicacoes.decea.mil.br/publicacao/aic-n-2526){ target="_blank" }
    - **Visual chart – Aircraft routes (REA):** [CCV REA WH1-Belo Horizonte](https://aisweb.decea.mil.br/cartas/visuais/rea/ccv-rea-wh1-belo-horizonte_rea_20261126.pdf){ target="_blank" }
    - **Visual chart – Helicopter routes (REH):** [CCV REH WH2-Belo Horizonte](https://aisweb.decea.mil.br/cartas/visuais/reh/ccv-reh-wh2-belo-horizonte_reh_20261126.pdf){ target="_blank" }

    The charts are embedded in the **Visual Charts** tab under **Useful Information**. The data in this section comes from AIC N 27/26[^aic2726].

### TMA layers and who handles VFR

| Airspace | Limits | Class | VFR |
| --- | --- | :---: | --- |
| **Belo Horizonte 1** | 5500 FT – FL195 | <span class="classe-badge classe-c">C</span> up to FL145, <span class="classe-badge classe-a">A</span> above | Above 5500 ft, only inside the REAs (or with APP clearance) |
| **Belo Horizonte 2** | 4100 FT – 5500 FT | <span class="classe-badge classe-c">C</span> | On the REAs and REHs |
| **Belo Horizonte CTR** | GND – 5500 FT | <span class="classe-badge classe-c">C</span> | On the REAs and REHs; in and out through the gates |
| **Confins CTR** | GND – 5500 FT | <span class="classe-badge classe-d">D</span> | On the REAs and REHs; off the REHs, only after calling the APP |
| TMA projection | Below Belo Horizonte 1, outside the CTRs and ATZs | <span class="classe-badge classe-g">G</span> | Up to **5500 ft**, except on corridors that publish another altitude; coordination on an FCA |

- **Corridors have their own class:** each REA and REH segment has the corridor's class, not the class of the volume it crosses. There are two kinds of REA:
    - **Recommended** (class D): ALFA to JULIET, close to the aerodromes. The pilot calls the APP **before entering** and enters only when cleared.
    - **Mandatory** (class G): KILO to YANKEE, around the edge. Coordination on an FCA, no ATS surveillance; the APP may just be monitored.
- **In the real world**, VFR traffic talks to Belo Horizonte APP on **120.200** (primary) or **128.550** (secondary), which also give FIS and QNH.
- **On the network**, VFR traffic in Belo Horizonte TMA 2 talks to the **Visual sector** (`SBWH_V_APP`, **120.225**); without it, to `SBWH_APP` (**129.100**). In the CTRs, the Tower handles it. Above 5500 ft, VFR traffic on the REAs is inside a T sector and talks to it, if it is open. Pilots call the position that is **online**, not the real-world frequency. Without the APP, the next position in the [coverage](#top-down-coverage) takes over.
- On class D REAs and REHs, the APP separates **IFR from VFR** and gives **traffic information** between VFR flights. Class G segments have no surveillance service.

### General VFR rules

- **Corridors are mandatory above 5500 ft:** VFR traffic above 5500 ft stays inside the REAs unless the APP clears otherwise. In the TMA projection (class G), flying above 5500 ft is prohibited outside the corridors that publish another altitude.
- **Keep right:** aeroplanes and helicopters fly to the **right** of the corridor axis, keeping the visual references on the left. All REAs are two-way, except ALFA and CHARLIE, whose direction depends on the SBBH runway ([flow reversal](#flow-reversal-at-sbbh)).
- **Width:** REAs are **3 NM** wide (1.5 NM each side); ALFA between CLUBE and INTERSEÇÃO and the whole of CHARLIE are **1 NM**; REHs are **0.28 NM** (250 m each side).
- **Helicopters** may use the REAs if they meet their requirements. **Aeroplanes do not use REHs.**
- **Altitudes:** the maximum separates VFR from the IFR traffic above and must be respected in controlled airspace. The minimum is the obstacle clearance altitude of the segment; below it, the pilot is responsible. Altitude changes always stay within the corridor's limits.
- **Reports:** when crossing a gate or position, the pilot reports on the frequency of the ATC unit or FCA for that segment.
- **Flight plan:** departures from a controlled aerodrome put `REA` in item 15 and the corridors in item 18 (e.g. `ALFA, BRAVO, OSCAR`). Traffic from an aerodrome without an ATS unit tells the APP which REAs or REHs it will use before entering controlled airspace.
- **Holding:** the APP may hold VFR traffic over REA and REH visual references to space out entries into the CTRs and the TMA.
- **IMC:** when VMC can no longer be kept, aeroplanes return and land at the departure aerodrome or the nearest one, or ask the APP to change to IFR. A helicopter on a class D REH **stops in a hover** and tells the APP at once.
- **QNH:** SBBH ATIS (**127.450**) or SBCF ATIS (**127.850**); without ATIS, ask the APP.
- **Transponder** on (mode A/C or S) and **VHF radio** are mandatory on the REAs and REHs and throughout the TMA projection. Landing lights on is recommended.

Without an ATC code, VFR traffic from outside the TMA or from an aerodrome without an ATS unit squawks the destination's code:

| Destination | Code |
| --- | :---: |
| SBBH | **2011** |
| SBCF | **2012** |
| SBLS | **2013** |
| Other aerodromes in the Belo Horizonte and Confins CTRs | **2014** |
| Training at SNLG | **0300** |
| Helicopters in class G only (including class G REAs and REHs) | **0100** |
| Other cases | **2000** |

### Visual corridors (REA)

The 25 REAs of the TMA. Altitudes in feet (QNH), as **maximum / minimum**; in controlled airspace the maximum must be respected. Tracks are given for each direction. Class D: **recommended** route, APP clearance before entering. Class G: **mandatory** route, with coordination on the FCA.

| REA | Segment | Tracks | Altitudes | Class · contact |
| :---: | :--- | :---: | :--- | :--- |
| **ALFA** | SINUOSO ⇄ FLORES | 128° / 308° | 4500 / 4400 | D · APP-BH 120.200 |
|  | FLORES ⇄ CLUBE | 109° / 289° | 4500 / 4300 | D · APP-BH 120.200 |
|  | CLUBE ⇄ INTERSEÇÃO | 086° / 266° | 4500 / 4300 | D · APP-BH 120.200 |
| **BRAVO** | IBIRITÉ ⇄ CLUBE | 023° / 203° | 5600 / 4500 | D · APP-BH 120.200 |
| **CHARLIE** | IBIRITÉ ⇄ VALLOUREC | 068° / 248° | 5600 / 4600 | D · APP-BH 120.200 |
|  | VALLOUREC ⇄ PAZ | 052° / 232° | 5000 / 4500 | D · APP-BH 120.200 |
| **DELTA** | MINA ⇄ SÍTIOS | 093° / 273° | 4900 / 4700 | D · APP-BH 120.200 |
|  | SÍTIOS ⇄ UNIÃO | 092° / 272° | 5000 / 4700 | D · APP-BH 120.200 |
|  | UNIÃO ⇄ CONDOMÍNIO | 095° / 275° | 5500 / 4700 | D · APP-BH 120.200 |
| **ECHO** | UNIÃO ⇄ JABOTICATUBAS | 346° / 166° | 5000 / 4800 | D · APP-BH 120.200 |
|  | JABOTICATUBAS ⇄ TREVO | 336° / 156° | 5000 / 4500 | D · APP-BH 120.200 |
|  | TREVO ⇄ BALDIM | 346° / 166° | 5000 / 4500 | D · APP-BH 120.200 |
|  | BALDIM ⇄ JEQUITIBÁ | 010° / 190° | 5500 / 4500 | D · APP-BH 120.200 |
| **FOXTROT** | TREVO ⇄ PONTE | 231° / 051° | 4500 / 4300 | D · APP-BH 120.200 |
| **GOLF** | JABOTICATUBAS ⇄ PONTE | 278° / 098° | 4500 / 4300 | D · APP-BH 120.200 |
| **HOTEL** | GARÇAS ⇄ ANDIROBA | 097° / 277° | 4500 / 4200 | D · APP-BH 120.200 |
|  | ANDIROBA ⇄ CAMPINHO | 115° / 295° | 4400 / 4200 | D · APP-BH 120.200 |
| **INDIA** | FORTUNA ⇄ SETE LAGOAS | 083° / 263° | 5000 / 4200 | D · APP-BH 120.200 |
| **JULIET** | ARAÇAÍ ⇄ IVECO | 188° / 008° | 5500 / 3500 | D · APP-BH 120.200 |
| **KILO** | ARDÓSIA ⇄ FORTUNA | 175° / 355° | 6000 / 4000 | G · FCA North 120.425 |
|  | FORTUNA ⇄ GARÇAS | 188° / 008° | 5500 / 4000 | G · FCA North 120.425 |
|  | GARÇAS ⇄ SINUOSO | 192° / 012° | 5500 / 4200 | G · FCA South 122.550 |
|  | SINUOSO ⇄ REPRESA | 190° / 010° | 5500 / 5200 | G · FCA South 122.550 |
| **LIMA** | SINUOSO ⇄ ITAÚNA | 244° / 064° | 5500 / 4700 | G · FCA South 122.550 |
|  | ITAÚNA ⇄ REPRESA | 135° / 315° | 6000 / 5000 | G · FCA South 122.550 |
|  | REPRESA ⇄ MOEDA | 147° / 327° | 6000 / 5500 | G · FCA South 122.550 |
| **MIKE** | GERAIS ⇄ MOEDA | 073° / 253° | 6500 / 4500 | G · FCA South 122.550 |
|  | MOEDA ⇄ ITABIRITO | 092° / 272° | 6500 / 5700 | G · FCA South 122.550 |
|  | ITABIRITO ⇄ SANTA BÁRBARA | 075° / 255° | 6200 / 6000 | G · FCA South 122.550 |
|  | SANTA BÁRBARA ⇄ CONDOMÍNIO | 028° / 208° | 6200 / 4200 | G · FCA North 120.425 |
|  | CONDOMÍNIO ⇄ ITABIRA | 094° / 274° | 7000 / 4700 | G · FCA North 120.425 |
|  | ITABIRA ⇄ AREAL | 097° / 277° | 7000 / 4500 | G · FCA North 120.425 |
| **NOVEMBER** | CONDOMÍNIO ⇄ MONLEVADE | 152° / 322° | 7000 / 4700 | G · FCA North 120.425 |
|  | MONLEVADE ⇄ SANTA BÁRBARA | 268° / 088° | 6200 / 5000 | G · FCA North 120.425 |
| **OSCAR** | CACHOEIRAS ⇄ ITABIRITO | 339° / 159° | 6500 / 5700 | G · FCA South 122.550 |
|  | ITABIRITO ⇄ CHAPÉU | 334° / 154° | 6000 / 5700 | G · FCA South 122.550 |
|  | CHAPÉU ⇄ IBIRITÉ | 329° / 149° | 6000 / 5600 | G · FCA South 122.550 |
| **PAPA** | IBIRITÉ ⇄ FEIJÃO | 231° / 051° | 6000 / 5500 | G · FCA South 122.550 |
|  | FEIJÃO ⇄ MOEDA | 183° / 003° | 6000 / 5500 | G · FCA South 122.550 |
|  | MOEDA ⇄ JECEABA | 186° / 006° | 6500 / 5000 | G · FCA South 122.550 |
| **QUEBEC** | CHAPÉU ⇄ FEIJÃO | 283° / 103° | 6000 / 5600 | G · FCA South 122.550 |
|  | FEIJÃO ⇄ REPRESA | 280° / 100° | 6000 / 5700 | G · FCA South 122.550 |
|  | REPRESA ⇄ ITAGUARA | 243° / 063° | 6000 / 5000 | G · FCA South 122.550 |
| **ROMEU** | GARÇAS ⇄ GRANJAS | 246° / 066° | 6000 / 4000 | G · FCA South 122.550 |
|  | GRANJAS ⇄ SINUOSO | 118° / 298° | 5500 / 4000 | G · FCA South 122.550 |
| **SIERRA** | PAPAGAIOS ⇄ FORTUNA | 134° / 314° | 6000 / 4000 | G · FCA North 120.425 |
| **TANGO** | FORTUNA ⇄ PARAOPEBA | 032° / 212° | 6000 / 4000 | G · FCA North 120.425 |
|  | PARAOPEBA ⇄ FISCAL | 029° / 209° | 6000 / 4000 | G · FCA North 120.425 |
| **UNIFORM** | PARAOPEBA ⇄ ARAÇAÍ | 086° / 266° | 6000 / 4000 | G · FCA North 120.425 |
|  | ARAÇAÍ ⇄ JEQUITIBÁ | 101° / 281° | 6000 / 4000 | G · FCA North 120.425 |
|  | JEQUITIBÁ ⇄ LAPINHA | 103° / 283° | 7000 / 4500 | G · FCA North 120.425 |
|  | LAPINHA ⇄ CONCEIÇÃO | 103° / 283° | 7000 / 6300 | G · FCA North 120.425 |
| **VICTOR** | FISCAL ⇄ ARAÇAÍ | 178° / 358° | 6000 / 3600 | G · FCA North 120.425 |
| **WHISKEY** | PRES. JUSCELINO ⇄ PIRAPAMA | 172° / 352° | 6000 / 3500 | G · FCA North 120.425 |
|  | PIRAPAMA ⇄ JEQUITIBÁ | 181° / 001° | 6000 / 3500 | G · FCA North 120.425 |
| **X-RAY** | ELEFANTE ⇄ JEQUITIBÁ | 245° / 065° | 7000 / 5200 | G · FCA North 120.425 |
| **YANKEE** | MANOEL ⇄ SANTA BÁRBARA | 345° / 165° | 6200 / 4900 | G · FCA North 120.425 |
|  | SANTA BÁRBARA ⇄ UNIÃO | 350° / 170° | 5500 / 4900 | G · FCA North 120.425 |

What each corridor does and where the traps are:

- **ALFA** and **CHARLIE** are the SBBH entries and exits from the west and southwest, with a **reversible direction** depending on the runway ([flow reversal](#flow-reversal-at-sbbh)). ALFA comes from SINUOSO (Paraopeba river) past Várzea das Flores to the INTERSEÇÃO gate; CHARLIE comes from IBIRITÉ past Vallourec to the PAZ gate. Both pass above the heavy helicopter traffic on the ARENA, CEASA, CENTRAL, CHAMINÉ and PRATES REHs; do not go below the minimum, not even when holding. On RWY 13, ALFA aeroplanes head for the Mineirinho arena to join the circuit.
- **BRAVO** links IBIRITÉ to CLUBE and feeds ALFA. SINUOSO, IBIRITÉ and CLUBE are *hot spots* where several routes converge.
- **DELTA** leaves SBBH through the MINA gate eastbound along the BR-381 to CONDOMÍNIO (Itabira). **It cannot be planned for arrivals to SBBH**: on the way back, the pilot asks the APP before UNIÃO or CONDOMÍNIO, because of the SBCF RWY 34 approach.
- **ECHO** is **only** for SBCF and SBLS arrivals and departures, from UNIÃO along the Taquaraçu valley to Jaboticatubas, Baldim and Jequitibá. Do not exceed the maximum (SBCF RWY 16/34 flows). JABOTICATUBAS concentrates test and training flights from SBLS and SNLG.
- **FOXTROT** (TREVO) and **GOLF** (JABOTICATUBAS) reach the SBCF PONTE gate from the north and east; **HOTEL** reaches the CAMPINHO gate (SBCF and SBLS) from the west, from GARÇAS. Expect holding because of SBCF RWY 16/34. Watch SBR 879 (GND – 3500 ft) near GOLF; the APP warns when it is active.
- **INDIA** (FORTUNA – Sete Lagoas) and **JULIET** (ARAÇAÍ – IVECO) cover the northwest, also below the SBCF flows.
- **Class G ring:** KILO (west, from ARDÓSIA to the Rio Manso reservoir), LIMA, PAPA and QUEBEC (southwest), MIKE and OSCAR (south, over Serra da Moeda and Itabirito), NOVEMBER and YANKEE (east, Santa Bárbara and Monlevade), SIERRA, TANGO, UNIFORM, VICTOR, WHISKEY and X-RAY (north). They bring VFR traffic to the start of the recommended routes: for ALFA, HOTEL and INDIA, call the APP before SINUOSO, GARÇAS and FORTUNA; for BRAVO and CHARLIE, before IBIRITÉ; for DELTA, before CONDOMÍNIO or UNIÃO; for ECHO and JULIET, before JEQUITIBÁ and ARAÇAÍ.
- **Restricted areas near the corridors:** SBR 327 Serra da Moeda (GND – 7000 ft) by MIKE, OSCAR, PAPA and QUEBEC; SBD 387 Brumadinho below LIMA and QUEBEC; SBR 817 and SBR 318 near CACHOEIRAS (OSCAR); SBR 388 Pará de Minas by ROMEU and SIERRA.

### Flow reversal at SBBH

Aeroplanes west and southwest of SBBH use the **ALFA** and **CHARLIE** REAs as reversible corridors: the direction depends on the runway in use, unless the APP clears otherwise. Traffic for SBBH calls the APP **before SINUOSO or IBIRITÉ** for the entry clearance. The runway in use is on the SBBH ATIS.

| SBBH runway | Entry | Exit | APP contact |
| :---: | :--- | :--- | :--- |
| **13** | INTERSEÇÃO gate (ALFA) | PAZ gate (CHARLIE), when cleared | Before SINUOSO or IBIRITÉ |
| **31** | PAZ gate (CHARLIE) | INTERSEÇÃO gate (ALFA), when cleared | Before IBIRITÉ |

The Tower gives the flow direction to departures, and the APP to arrivals.

### Aerodrome gates

Entry into and exit from the CTRs and ATZs are **through the gates**, unless ATC instructs otherwise.

| Aerodrome | REA gates (aeroplanes) | REH gates (helicopters) |
| :---: | :--- | :--- |
| **SBBH** | INTERSEÇÃO (RWY 13 arrivals, RWY 31 departures) · PAZ (RWY 31 arrivals, RWY 13 departures) · MINA | CEASA · CIDADE ADM · ETE · MATRIZ STA LUZIA · PARQUE |
| **SBCF** | CAMPINHO · PONTE | LAGOA DOS MARES · PONTE · VILLE |
| **SBLS** | CAMPINHO · JABOTICATUBAS | LAGOA · OLHOS |

**SBBH.** Aeroplanes arrive on ALFA or CHARLIE, depending on the runway, or on DELTA (with the restrictions above).

- **RWY 13** departures: turn right towards the PAZ gate, or left heading for position RIO to join DELTA.
- **RWY 31** departures: turn left towards the INTERSEÇÃO gate, or right towards the MINA gate, inside the ATZ, to join DELTA.
- Traffic departing or in the SBBH circuit and heading east may be cleared **direct MINA**, keeping circuit altitude until leaving the ATZ.
- Helicopters arrive and depart on the CEASA (CEASA and PARQUE gates), CIPÓ and LESTE (MATRIZ STA LUZIA), CONFINS (CIDADE ADM) and NORTE (ETE) REHs, subject to SBBH traffic. At the gate, the helicopter needs APP clearance to continue to SBBH.

**SBCF and SBLS.** Aeroplanes use the ECHO, FOXTROT, GOLF and HOTEL REAs, always with prior APP clearance; on departure the APP normally routes them on the same REAs.

- Helicopters to or from SBCF from the **west, southwest and south**: CONFINS or NEVES REH, handed to Confins Tower near the LAGOA DOS MARES gate. On departure, call the APP when passing that gate.
- From the **east, northeast and southeast**: PONTE or VILLE REH, handed over near the PONTE or VILLE gates.
- To SBLS and the town of Lagoa Santa from the east: LAGOA REH, waiting for APP instructions before switching to Lagoa Santa Radio.
- Do not overfly the SBCF fuel farm or passenger terminals.
- In the Confins CTR, flying off the REHs requires calling the APP first. Northeast of SBLS there are military test and training flights near the CIPÓ, JABOTICATUBAS, LAGOA, PONTE and VILLE REHs.

### Uncontrolled airspace below the TMA (FCA)

In class G below the TMA and on class G REAs and REHs, aircraft coordinate on the air-to-air coordination frequencies (FCA):

| FCA | Frequency | Where |
| :--- | :---: | :--- |
| **North** | 120.425 | Northern half of the TMA: REAs SIERRA, TANGO, UNIFORM, VICTOR, WHISKEY, X-RAY, YANKEE, NOVEMBER, KILO north of GARÇAS and MIKE from SANTA BÁRBARA to AREAL |
| **South** | 122.550 | Southern half of the TMA: REAs LIMA, OSCAR, PAPA, QUEBEC, ROMEU, KILO south of GARÇAS and MIKE from GERAIS to SANTA BÁRBARA |

- The FCA changes at **GARÇAS** (KILO) and **SANTA BÁRBARA** (MIKE, YANKEE and NOVEMBER); the AIC recommends monitoring the next FCA 1 minute before. SNLG and SNPA have their own FCAs.
- On VATSIM the FCAs are not positions: with no ATC online, pilots use **UNICOM 122.800**. With the APP online, VFR traffic in class G may ask it for flight information.

### Helicopters (REH)

- The 23 **REHs** form the helicopter network over Belo Horizonte, Contagem, Betim, Nova Lima and the Confins area, mostly between **3400 and 5000 ft**, 250 m either side of the axis. They are two-way, and pilots keep right of the axis. The full layout is on the **Helicopter routes (REH)** layer of the [map](#map), with altitudes and contact per segment.
- **Mandatory class D:** the pilot **notifies** the APP on entry and keeps listening until leaving. **Mandatory class G:** coordination on an FCA (ESMERALDAS, JABOTICATUBAS, NOVA LIMA, OESTE, RAPOSOS, SETE LAGOAS and SUL have class G segments).
- **Recommended** (APP clearance **before** entering): the whole of CEASA, CONFINS, LAGOA, PONTE, SABARÁ and VILLE, plus the segments SABARÁ – CAETÉ (CAETÉ), MATRIZ STA LUZIA – RAVENA (LESTE), VERA CRUZ – LAGOA DOS MARES (NEVES) and ETE – VERA CRUZ (NORTE). Without clearance, the helicopter returns to where it came from or holds its position.
- **SABARÁ** cannot be used for flight planning. CAETÉ, CEASA, CONFINS, LESTE, NORTE and SABARÁ cross the SBBH RWY 31 approach and RWY 13 departure sectors; the APP may hold them, especially with slow RWY 13 departures.
- CEASA between PEDREIRA and PARQUE depends on SBBH traffic. Near PARQUE and in south-central BH there are many local flights (news, police) and low-flying drones; the APP may give alternative instructions.
- **GARAGEM hot spot** (CENTRAL, CHAMINÉ, PRATES and SETE LAGOAS) and the crossing below the ALFA, BRAVO and CHARLIE REAs: aeroplanes fly above, at 4300–5600 ft.
- Between GALPÕES and HARAS, the **4100 ft** minimum is mandatory (prison below).

### Other rules

- In VMC, a composite separation of 2.5 NM or 500 FT is applied between IFR on RNP procedures to SBBH RWY 13/31 and VFR aeroplanes or helicopters on the REAs and REHs.
- Operations by aircraft without radio are prohibited at SBCF.
- SBLS: mandatory contact with Belo Horizonte Control when entering the TMA; remain within the ATZ and do not extend the base leg (RWY 13) or delay the turn (RWY 31) beyond position BOSQUE, due to SBCF.

### Phraseology

On first contact, the pilot keeps it short: station, registration, corridor, gate or position, altitude and direction[^aic2726]. Brazilian VFR traffic usually calls in Portuguese. Recommended route, asking to enter:

```
Controle Belo Horizonte, PR-MWN, REA ROMEU, posição SINUOSO, mantendo 5500 pés, solicita ingresso na REA ALFA.
```

Mandatory class D REH, notifying entry:

```
Controle Belo Horizonte, PR-MWN, REH SUL, posição BH SHOPPING, mantendo 4400 pés, proa PARQUE.
```

In class G, on the FCA (UNICOM on VATSIM):

```
Coordenação, PR-MWN, REA OSCAR, posição IBIRITÉ, mantendo 6000 pés, proa CHAPÉU, após ITABIRITO.
```

The same in English:

```
Belo Horizonte Control, PR-MWN, REA ROMEU, position SINUOSO, maintaining 5500 feet, request to join REA ALFA.
```

```
Belo Horizonte Control, PR-MWN, REH SUL, position BH SHOPPING, maintaining 4400 feet, heading PARQUE.
```

## :material-note-text-outline: Remarks

- Belo Horizonte 1 is class A between FL145 and FL195 and class C between 5500 FT and FL145.
- The Belo Horizonte CTR excludes the Confins CTR.
- SBLS is a military aerodrome (PAMALS); civil aviation requires authorization from the PAMALS director.
- ATZs have no class published in the AIP (ENR 2.2).
- Volumes, sectors and map follow the TMA-BH Project ([AIC N 25/26](https://publicacoes.decea.mil.br/publicacao/aic-n-2526){ target="_blank" }), effective with the 26 NOV 2026 AIRAC, which also revised the SIDs, STARs and IACs. The 1 DEC 2026 SBBS sector package has the same lateral limits as the AIP for the TMA, CTRs and ATZs, plus the APP sectorization.

---

Back to the Brasília FIR [terminals overview](index.en.md).

[^pacote]: Frequency in the VATSIM Brasil sector package.
[^amdt]: AIP Brasil, AMDT AIRAC 2612A1 (26 NOV 2026), ENR 2.1 and ENR 2.2.
[^cartas]: SBCF and SBBH STAR, SID and IAC charts on [AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBCF){ target="_blank" } (AIRAC AMDT 2612A2, 26 NOV 2026).
[^ad20-cf]: [AIP Brasil, AD 2 SBCF 2.20](https://aisweb.decea.mil.br/?i=publicacoes&p=aip){ target="_blank" }, airport regulations (AMDT 2612A1).
[^ad22-cf]: [AIP Brasil, AD 2 SBCF 2.22](https://aisweb.decea.mil.br/?i=publicacoes&p=aip){ target="_blank" }, flight procedures (AMDT 2612A1).
[^enr21]: [AIP Brasil, ENR 2.1](https://aisweb.decea.mil.br/?i=publicacoes&p=aip){ target="_blank" }, Belo Horizonte TMA, and AD 2 SBBH 2.22 (AMDT 2612A1).
[^aic2726]: [AIC N 27/26](https://publicacoes.decea.mil.br/publicacao/aic-n-2726){ target="_blank" }, items 2 to 5 and Annexes A and B.

<!--
Daqui pra baixo, é o mapa. Contornos da AIP AMDT 2612A1 (ENR 2.1 e 2.2, 26 NOV 2026, Projeto TMA-BH), em [longitude, latitude]. A Belo Horizonte 1 é a união dos setores. Setores do pacote SBBS de 1º DEZ 2026 (iguais aos da AIP): cada setor T é o setor elementar inteiro (com a parte das finais), e cada final é a união das suas partes nos setores T.
-->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
   integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY="
   crossorigin=""/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"
   integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo="
   crossorigin=""></script>

<style>
    .mapa { height: 550px }
    .rea-rotulo { background: #0f172a; color: #fff; border: 0; font-weight: 700; font-size: 11px; padding: 0 5px; box-shadow: none }
    .rea-rotulo::before { display: none }
    .reh-rotulo { background: #0f766e; color: #fff; border: 0; font-weight: 600; font-size: 10px; padding: 0 4px; box-shadow: none }
    .reh-rotulo::before { display: none }
    .reh-zoom-baixo .reh-rotulo { display: none }
    .rea-zoom-baixo .rea-rotulo, .rea-zoom-medio .rea-rotulo-trecho { display: none }
    .mapa-legenda .rea-linha { display: inline-block; width: 18px; height: 0; border-top: 3px solid #c026d3; vertical-align: middle; margin-right: 6px }
    .mapa-legenda .rea-linha.g { border-top: 3px dashed #0284c7 }
</style>

<script>
// Escopo isolado: com a navegação instantânea, o script é reexecutado a cada troca de página
(function () {

const cores = {"A": "#f87171", "C": "#fbbf24", "D": "#2dd4bf", "\u2014": "#94a3b8"};

const volumes = [
    {"tipo": "tma", "id": "SBWH", "nome": "Belo Horizonte 1", "posicao": "SBWH_APP", "freq": "129.100", "lim": "5500 FT – FL195", "classe": "A/C", "link": "", "contorno": [[-44.645, -19.21556], [-44.72806, -19.43556], [-44.77083, -19.5875], [-44.73611, -19.685], [-44.60111, -20.065], [-44.55556, -20.19194], [-44.47194, -20.34583], [-44.43556, -20.41278], [-44.33528, -20.48639], [-43.86639, -20.55944], [-43.4575, -20.49667], [-43.23472, -20.15444], [-43.15722, -20.01389], [-43.13528, -19.97417], [-43.11694, -19.65639], [-43.16389, -19.52056], [-43.25278, -19.27972], [-43.37333, -19.13806], [-43.45528, -19.04167], [-43.53639, -18.96222], [-43.58333, -18.92278], [-43.82583, -18.89306], [-43.97444, -18.87472], [-44.12167, -18.87139], [-44.28361, -18.93917], [-44.42583, -18.99861], [-44.61139, -19.12611]]},
    {"tipo": "tma", "id": "SBWH", "nome": "Belo Horizonte 2", "posicao": "SBWH_V_APP", "freq": "120.225", "lim": "4100 FT – 5500 FT", "classe": "C", "link": "", "contorno": [[-44.320556, -19.979444], [-43.980556, -19.929167], [-43.946667, -20.048889], [-43.793611, -20.103611], [-43.522778, -19.902222], [-43.486667, -19.501944], [-43.943056, -19.166111], [-44.239444, -19.225], [-44.379444, -19.294444], [-44.414444, -19.517222], [-44.418056, -19.577222], [-44.391667, -19.6675], [-44.379722, -19.716667], [-44.355833, -19.839722], [-44.341389, -19.895556]]},
    {"tipo": "ctr", "id": "SBWH", "nome": "Confins CTR", "posicao": "SBCF_TWR", "freq": "118.200", "lim": "GND – 5500 FT", "classe": "D", "link": "", "contorno": [[-43.965833, -19.39], [-44.199444, -19.581389], [-43.988056, -19.810833], [-43.852222, -19.793889], [-43.694167, -19.739444], [-43.657778, -19.725278]]},
    {"tipo": "ctr", "id": "SBWH", "nome": "Belo Horizonte CTR", "posicao": "SBBH_TWR", "freq": "118.000", "lim": "GND – 5500 FT", "classe": "C", "link": "", "contorno": [[-44.199444, -19.581389], [-43.988056, -19.810833], [-43.852222, -19.793889], [-43.694167, -19.739444], [-43.657778, -19.725278], [-43.7525, -19.944722], [-43.854444, -19.993056], [-43.9475, -19.979444], [-43.959167, -19.938333], [-44.18, -19.859167]]},
    {"tipo": "ctr", "id": "SBWH", "nome": "Confins ATZ", "posicao": "SBCF_TWR", "freq": "118.200", "lim": "GND – 4500 FT", "classe": "—", "link": "", "contorno": [[-43.973889, -19.509722], [-43.888889, -19.601667], [-43.935278, -19.64], [-43.939722, -19.652222], [-43.899167, -19.696389], [-43.951667, -19.738333], [-44.083056, -19.596389]]},
    {"tipo": "ctr", "id": "SBWH", "nome": "Belo Horizonte ATZ (Pampulha)", "posicao": "SBBH_TWR", "freq": "118.000", "lim": "GND – 4500 FT", "classe": "—", "link": "", "contorno": [[-43.891667, -19.813056], [-43.856944, -19.840833], [-43.881667, -19.911111], [-43.928056, -19.917778], [-44.009444, -19.892222], [-44.0425, -19.859722], [-44.017778, -19.789444], [-43.974722, -19.786944]]},
    {"tipo": "ctr", "id": "SBWH", "nome": "Lagoa Santa ATZ", "posicao": "SBLS_R_TWR", "freq": "122.850", "lim": "GND – 4500 FT", "classe": "—", "link": "", "contorno": [[-43.912222, -19.620833], [-43.863611, -19.632778], [-43.8575, -19.6625], [-43.863611, -19.679444], [-43.93, -19.662778], [-43.939722, -19.652222], [-43.935278, -19.64]]}
];

const limiteFir = [[-50.105463, -22.08634], [-50.4579, -21.6254], [-51.3619, -20.4271], [-52.0114, -19.7046], [-52.7536, -18.9223], [-54.1235, -17.4059], [-53.1008, -16.7092], [-53.3203, -15.8089], [-53.3927, -15.4768], [-53.6267, -14.5625], [-53.5013, -12.96], [-53.051, -12.1836], [-51.672778, -11.0275], [-51.4728, -10.8474], [-51.0866, -10.5156], [-49.042249, -10.22507], [-48.991334, -10.040764], [-48.8754, -9.8531], [-48.6528, -9.6856], [-48.3677, -9.6214], [-48.1628, -9.6519], [-48.0051, -9.7238], [-47.8129, -9.9043], [-47.701, -10.1604], [-47.6882, -10.2861], [-47.3153, -10.3287], [-46.891, -12.0218], [-45.6083, -13.3218], [-45.278124, -13.796406], [-44.5772, -14.7847], [-44.3306, -15.2179], [-44.095833, -15.626499], [-42.6788, -16.4093], [-42.3377, -16.6247], [-41.8206, -16.9483], [-42.4482, -18.758], [-42.4406, -19.105], [-42.4795, -19.463], [-42.5269, -20.0033], [-42.7521, -20.4117], [-43.3928, -20.1562], [-43.965, -20.5375], [-44.7076, -21.4759], [-45.7749, -22.7993], [-45.8108, -23.0094], [-45.86, -23.2332], [-46.655, -23.6273], [-47.2173, -23.3154], [-47.573, -23.1164], [-47.726084, -23.065083], [-48.832226, -22.69952], [-49.9178, -22.3302]];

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
const setores = [{"posicao": "SBWH_T1_APP", "freq": "119.300", "lim": "5500 FT – FL195", "contorno": [[-44.16444, -19.81056], [-44.47194, -20.34583], [-44.55556, -20.19194], [-44.60111, -20.065], [-44.73611, -19.685], [-44.77083, -19.5875], [-44.72806, -19.43556], [-44.645, -19.21556], [-44.075, -19.54], [-44.03028, -19.59417], [-43.92028, -19.72722]]}, {"posicao": "SBWH_T2_APP", "freq": "119.325", "lim": "5500 FT – FL195", "contorno": [[-44.03028, -19.59417], [-44.075, -19.54], [-44.645, -19.21556], [-44.61139, -19.12611], [-44.42583, -18.99861], [-44.28361, -18.93917], [-44.12167, -18.87139], [-43.97444, -18.87472], [-43.82583, -18.89306], [-43.58333, -18.92278], [-43.53639, -18.96222]]}, {"posicao": "SBWH_T3A_APP", "freq": "119.675", "lim": "5500 FT – FL195", "contorno": [[-43.92028, -19.72722], [-44.03028, -19.59417], [-43.53639, -18.96222], [-43.45528, -19.04167], [-43.37333, -19.13806], [-43.25278, -19.27972], [-43.16389, -19.52056]]}, {"posicao": "SBWH_T3B_APP", "freq": "120.225", "lim": "5500 FT – FL195", "contorno": [[-43.70556, -19.98583], [-43.92028, -19.72722], [-43.16389, -19.52056], [-43.11694, -19.65639], [-43.13528, -19.97417], [-43.15722, -20.01389]]}, {"posicao": "SBWH_T4_APP", "freq": "128.575", "lim": "5500 FT – FL195", "contorno": [[-43.15722, -20.01389], [-43.23472, -20.15444], [-43.4575, -20.49667], [-43.86639, -20.55944], [-44.33528, -20.48639], [-44.43556, -20.41278], [-44.47194, -20.34583], [-44.16444, -19.81056], [-43.92028, -19.72722], [-43.70556, -19.98583]]}, {"posicao": "SBBH_F_APP", "freq": "120.200", "lim": "5500 FT – FL090", "contorno": [[-44.05639, -19.78806], [-43.93972, -19.83], [-43.58056, -19.95833], [-43.62333, -20.18111], [-44.02278, -20.03889], [-44.07917, -20.01861], [-44.29056, -20.03139], [-44.38167, -19.78722], [-44.07278, -19.77028]]}, {"posicao": "SBCF_F_APP", "freq": "119.100", "lim": "5500 FT – FL110", "contorno": [[-43.58056, -19.95833], [-43.93972, -19.83], [-44.05639, -19.78806], [-44.07278, -19.77028], [-44.09833, -19.74194], [-44.34556, -19.4675], [-44.08472, -19.25639], [-43.8375, -19.53028], [-43.73417, -19.64417], [-43.53389, -19.71583]]}];
const paletaSetores = ['#60a5fa', '#f472b6', '#a3e635', '#fb923c', '#a78bfa', '#2dd4bf', '#fbbf24', '#f87171', '#34d399', '#e879f9', '#38bdf8', '#fda4af', '#818cf8'];
var grupoSetores = L.featureGroup();
setores.forEach(function (s, k) {
    var cor = paletaSetores[k % paletaSetores.length];
    L.polygon(s.contorno.map(paraLatLng), { color: cor, fillColor: cor, weight: 2, fillOpacity: 0.2 })
        .bindPopup('<b>' + s.posicao + '</b><br>' + s.freq + ' MHz<br>' + s.lim)
        .addTo(grupoSetores);
});

// Combined positions ("Combined positions" table): each one becomes a layer with the consolidated area
const combinadas = {
    "SBWH_APP": { "freq": "129.100", "assume": ["SBWH_N_APP", "SBWH_S_APP", "SBWH_V_APP"], "cor": "#38bdf8" },
    "SBWH_N_APP": { "freq": "119.650", "assume": ["SBWH_T1_APP", "SBWH_T2_APP", "SBWH_T3A_APP"], "cor": "#f472b6" },
    "SBWH_S_APP": { "freq": "128.550", "assume": ["SBWH_T3B_APP", "SBWH_T4_APP"], "cor": "#60a5fa" }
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
    // Opaque polygons of the same colour in their own pane, with the transparency on the pane: inner borders disappear
    var grupo = L.featureGroup();
    membros.forEach(function (s) {
        L.polygon(s.contorno.map(paraLatLng), { pane: 'comb-' + nome, color: c.cor, fillColor: c.cor, weight: 2, fillOpacity: 1 })
            .bindPopup('<b>' + nome + '</b><br>' + c.freq + ' MHz<br>' + texto + '<br>Covers ' +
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
        v.lim + ' · Class ' + v.classe 
    );
    poligono.on('mouseover', function () { this.setStyle({ weight: 4 }); });
    poligono.on('mouseout', function () { this.setStyle({ weight: ctr ? 2 : 2.5 }); });
    poligono.addTo(ctr ? grupoCtr : grupoTma);
});

// Corredores visuais (REA), REH e portões da AIC N 27/26 (Anexos A e B); gerado de bhgen/emit.py
const reaTrechos = [{"rota": "ALFA", "de": "SINUOSO", "para": "FLORES", "rumos": "128° / 308°", "max": "4500", "min": "4400", "rec": true, "esp": "D · APP-BH 120.200", "rev": true}, {"rota": "ALFA", "de": "FLORES", "para": "CLUBE", "rumos": "109° / 289°", "max": "4500", "min": "4300", "rec": true, "esp": "D · APP-BH 120.200", "rev": true}, {"rota": "ALFA", "de": "CLUBE", "para": "INTERSEÇÃO", "rumos": "086° / 266°", "max": "4500", "min": "4300", "rec": true, "esp": "D · APP-BH 120.200", "rev": true}, {"rota": "BRAVO", "de": "IBIRITÉ", "para": "CLUBE", "rumos": "023° / 203°", "max": "5600", "min": "4500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CHARLIE", "de": "IBIRITÉ", "para": "VALLOUREC", "rumos": "068° / 248°", "max": "5600", "min": "4600", "rec": true, "esp": "D · APP-BH 120.200", "rev": true}, {"rota": "CHARLIE", "de": "VALLOUREC", "para": "PAZ", "rumos": "052° / 232°", "max": "5000", "min": "4500", "rec": true, "esp": "D · APP-BH 120.200", "rev": true}, {"rota": "DELTA", "de": "MINA", "para": "SÍTIOS", "rumos": "093° / 273°", "max": "4900", "min": "4700", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "DELTA", "de": "SÍTIOS", "para": "UNIÃO", "rumos": "092° / 272°", "max": "5000", "min": "4700", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "DELTA", "de": "UNIÃO", "para": "CONDOMÍNIO", "rumos": "095° / 275°", "max": "5500", "min": "4700", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "ECHO", "de": "UNIÃO", "para": "JABOTICATUBAS", "rumos": "346° / 166°", "max": "5000", "min": "4800", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "ECHO", "de": "JABOTICATUBAS", "para": "TREVO", "rumos": "336° / 156°", "max": "5000", "min": "4500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "ECHO", "de": "TREVO", "para": "BALDIM", "rumos": "346° / 166°", "max": "5000", "min": "4500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "ECHO", "de": "BALDIM", "para": "JEQUITIBÁ", "rumos": "010° / 190°", "max": "5500", "min": "4500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "FOXTROT", "de": "TREVO", "para": "PONTE", "rumos": "231° / 051°", "max": "4500", "min": "4300", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "GOLF", "de": "JABOTICATUBAS", "para": "PONTE", "rumos": "278° / 098°", "max": "4500", "min": "4300", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "HOTEL", "de": "GARÇAS", "para": "ANDIROBA", "rumos": "097° / 277°", "max": "4500", "min": "4200", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "HOTEL", "de": "ANDIROBA", "para": "CAMPINHO", "rumos": "115° / 295°", "max": "4400", "min": "4200", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "INDIA", "de": "FORTUNA", "para": "SETE LAGOAS", "rumos": "083° / 263°", "max": "5000", "min": "4200", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "JULIET", "de": "ARAÇAÍ", "para": "IVECO", "rumos": "188° / 008°", "max": "5500", "min": "3500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "KILO", "de": "ARDÓSIA", "para": "FORTUNA", "rumos": "175° / 355°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "KILO", "de": "FORTUNA", "para": "GARÇAS", "rumos": "188° / 008°", "max": "5500", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "KILO", "de": "GARÇAS", "para": "SINUOSO", "rumos": "192° / 012°", "max": "5500", "min": "4200", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "KILO", "de": "SINUOSO", "para": "REPRESA", "rumos": "190° / 010°", "max": "5500", "min": "5200", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "LIMA", "de": "SINUOSO", "para": "ITAÚNA", "rumos": "244° / 064°", "max": "5500", "min": "4700", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "LIMA", "de": "ITAÚNA", "para": "REPRESA", "rumos": "135° / 315°", "max": "6000", "min": "5000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "LIMA", "de": "REPRESA", "para": "MOEDA", "rumos": "147° / 327°", "max": "6000", "min": "5500", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "MIKE", "de": "GERAIS", "para": "MOEDA", "rumos": "073° / 253°", "max": "6500", "min": "4500", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "MIKE", "de": "MOEDA", "para": "ITABIRITO", "rumos": "092° / 272°", "max": "6500", "min": "5700", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "MIKE", "de": "ITABIRITO", "para": "SANTA BÁRBARA", "rumos": "075° / 255°", "max": "6200", "min": "6000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "MIKE", "de": "SANTA BÁRBARA", "para": "CONDOMÍNIO", "rumos": "028° / 208°", "max": "6200", "min": "4200", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "MIKE", "de": "CONDOMÍNIO", "para": "ITABIRA", "rumos": "094° / 274°", "max": "7000", "min": "4700", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "MIKE", "de": "ITABIRA", "para": "AREAL", "rumos": "097° / 277°", "max": "7000", "min": "4500", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "NOVEMBER", "de": "CONDOMÍNIO", "para": "MONLEVADE", "rumos": "152° / 322°", "max": "7000", "min": "4700", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "NOVEMBER", "de": "MONLEVADE", "para": "SANTA BÁRBARA", "rumos": "268° / 088°", "max": "6200", "min": "5000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "OSCAR", "de": "CACHOEIRAS", "para": "ITABIRITO", "rumos": "339° / 159°", "max": "6500", "min": "5700", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "OSCAR", "de": "ITABIRITO", "para": "CHAPÉU", "rumos": "334° / 154°", "max": "6000", "min": "5700", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "OSCAR", "de": "CHAPÉU", "para": "IBIRITÉ", "rumos": "329° / 149°", "max": "6000", "min": "5600", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "PAPA", "de": "IBIRITÉ", "para": "FEIJÃO", "rumos": "231° / 051°", "max": "6000", "min": "5500", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "PAPA", "de": "FEIJÃO", "para": "MOEDA", "rumos": "183° / 003°", "max": "6000", "min": "5500", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "PAPA", "de": "MOEDA", "para": "JECEABA", "rumos": "186° / 006°", "max": "6500", "min": "5000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "QUEBEC", "de": "CHAPÉU", "para": "FEIJÃO", "rumos": "283° / 103°", "max": "6000", "min": "5600", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "QUEBEC", "de": "FEIJÃO", "para": "REPRESA", "rumos": "280° / 100°", "max": "6000", "min": "5700", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "QUEBEC", "de": "REPRESA", "para": "ITAGUARA", "rumos": "243° / 063°", "max": "6000", "min": "5000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "ROMEU", "de": "GARÇAS", "para": "GRANJAS", "rumos": "246° / 066°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "ROMEU", "de": "GRANJAS", "para": "SINUOSO", "rumos": "118° / 298°", "max": "5500", "min": "4000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "SIERRA", "de": "PAPAGAIOS", "para": "FORTUNA", "rumos": "134° / 314°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "TANGO", "de": "FORTUNA", "para": "PARAOPEBA", "rumos": "032° / 212°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "TANGO", "de": "PARAOPEBA", "para": "FISCAL", "rumos": "029° / 209°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "UNIFORM", "de": "PARAOPEBA", "para": "ARAÇAÍ", "rumos": "086° / 266°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "UNIFORM", "de": "ARAÇAÍ", "para": "JEQUITIBÁ", "rumos": "101° / 281°", "max": "6000", "min": "4000", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "UNIFORM", "de": "JEQUITIBÁ", "para": "LAPINHA", "rumos": "103° / 283°", "max": "7000", "min": "4500", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "UNIFORM", "de": "LAPINHA", "para": "CONCEIÇÃO", "rumos": "103° / 283°", "max": "7000", "min": "6300", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "VICTOR", "de": "FISCAL", "para": "ARAÇAÍ", "rumos": "178° / 358°", "max": "6000", "min": "3600", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "WHISKEY", "de": "PRES. JUSCELINO", "para": "PIRAPAMA", "rumos": "172° / 352°", "max": "6000", "min": "3500", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "WHISKEY", "de": "PIRAPAMA", "para": "JEQUITIBÁ", "rumos": "181° / 001°", "max": "6000", "min": "3500", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "X-RAY", "de": "ELEFANTE", "para": "JEQUITIBÁ", "rumos": "245° / 065°", "max": "7000", "min": "5200", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "YANKEE", "de": "MANOEL", "para": "SANTA BÁRBARA", "rumos": "345° / 165°", "max": "6200", "min": "4900", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "YANKEE", "de": "SANTA BÁRBARA", "para": "UNIÃO", "rumos": "350° / 170°", "max": "5500", "min": "4900", "rec": false, "esp": "G · FCA North 120.425"}];
const reaPontos = {"SINUOSO": [-44.3777, -19.86028], "FLORES": [-44.16558, -19.91388], "CLUBE": [-44.06085, -19.90563], "INTERSEÇÃO": [-44.00546, -19.87845], "IBIRITÉ": [-44.06083, -20.02024], "VALLOUREC": [-44.00194, -19.96444], "PAZ": [-43.96412, -19.89829], "MINA": [-43.84316, -19.81759], "SÍTIOS": [-43.68472, -19.76306], "UNIÃO": [-43.57951, -19.7233], "CONDOMÍNIO": [-43.38608, -19.66157], "JABOTICATUBAS": [-43.7475, -19.51861], "TREVO": [-43.84248, -19.43555], "BALDIM": [-43.93034, -19.32554], "JEQUITIBÁ": [-43.97581, -19.14602], "PONTE": [-43.91136, -19.56008], "GARÇAS": [-44.40997, -19.69866], "ANDIROBA": [-44.23025, -19.64991], "CAMPINHO": [-44.05762, -19.65458], "FORTUNA": [-44.44912, -19.56517], "SETE LAGOAS": [-44.25988, -19.46129], "ARAÇAÍ": [-44.24858, -19.20102], "IVECO": [-44.20264, -19.35798], "ARDÓSIA": [-44.63941, -19.22192], "REPRESA": [-44.29743, -20.17927], "ITAÚNA": [-44.57747, -20.07602], "MOEDA": [-44.05358, -20.33296], "GERAIS": [-44.22464, -20.47008], "ITABIRITO": [-43.77831, -20.23046], "SANTA BÁRBARA": [-43.4125, -19.95833], "ITABIRA": [-43.21108, -19.60185], "AREAL": [-43.12876, -19.57912], "MONLEVADE": [-43.15192, -19.83796], "CACHOEIRAS": [-43.51011, -20.4883], "CHAPÉU": [-43.93266, -20.10702], "FEIJÃO": [-44.12694, -20.14167], "JECEABA": [-43.98497, -20.53546], "ITAGUARA": [-44.48667, -20.39194], "GRANJAS": [-44.55174, -19.8457], "PAPAGAIOS": [-44.75207, -19.45479], "PARAOPEBA": [-44.40275, -19.27768], "FISCAL": [-44.37014, -18.96132], "LAPINHA": [-43.76139, -19.10889], "CONCEIÇÃO": [-43.41528, -19.04889], "PRES. JUSCELINO": [-44.12087, -18.87619], "PIRAPAMA": [-44.03914, -19.00268], "ELEFANTE": [-43.76091, -18.91956], "MANOEL": [-43.19924, -20.21384]};
const rehTrechos = [{"rota": "ARENA", "de": "ARENA MRV", "para": "INTERLOGOS", "rumos": "148° / 328°", "max": "4300", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "ARENA", "de": "INTERLOGOS", "para": "ESTRELA", "rumos": "150° / 330°", "max": "4400", "min": "4300", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "ARENA", "de": "ESTRELA", "para": "BH SHOPPING", "rumos": "138° / 318°", "max": "4600", "min": "4300", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CAETÉ", "de": "SABARÁ", "para": "CAETÉ", "rumos": "115° / 295°", "max": "4300", "min": "4100", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CAETÉ", "de": "CAETÉ", "para": "RAVENA", "rumos": "336° / 156°", "max": "4600", "min": "4500", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CAETÉ", "de": "RAVENA", "para": "VELHAS", "rumos": "016° / 196°", "max": "4500", "min": "4100", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CAPIM BRANCO", "de": "CAPIM BRANCO", "para": "VERA CRUZ", "rumos": "174° / 354°", "max": "3900", "min": "3700", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CEASA", "de": "PEDREIRA", "para": "CEASA", "rumos": "146° / 326°", "max": "4000", "min": "3800", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CEASA", "de": "CEASA", "para": "PRATES", "rumos": "127° / 307°", "max": "4000", "min": "3800", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CEASA", "de": "PRATES", "para": "PARQUE", "rumos": "130° / 310°", "max": "4000", "min": "3800", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CENTRAL", "de": "FLORES", "para": "GARAGEM", "rumos": "120° / 300°", "max": "4100", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CENTRAL", "de": "GARAGEM", "para": "ARENA MRV", "rumos": "120° / 300°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CENTRAL", "de": "ARENA MRV", "para": "MATER DEI", "rumos": "109° / 289°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CENTRAL", "de": "MATER DEI", "para": "PARQUE", "rumos": "111° / 291°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CHAMINÉ", "de": "ESMERALDAS", "para": "GARAGEM", "rumos": "161° / 341°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CHAMINÉ", "de": "GARAGEM", "para": "CHAMINÉ", "rumos": "138° / 318°", "max": "4000", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CHAMINÉ", "de": "CHAMINÉ", "para": "VALLOUREC", "rumos": "153° / 333°", "max": "4000", "min": "3700", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CIPÓ", "de": "MATRIZ STA LUZIA", "para": "VELHAS", "rumos": "041° / 221°", "max": "3600", "min": "3500", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CIPÓ", "de": "VELHAS", "para": "ESTÂNCIA", "rumos": "338° / 158°", "max": "3600", "min": "3400", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CIPÓ", "de": "ESTÂNCIA", "para": "ROCHEDO", "rumos": "301° / 121°", "max": "3500", "min": "3400", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CIPÓ", "de": "ROCHEDO", "para": "MINERADORA", "rumos": "270° / 090°", "max": "3500", "min": "3400", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "CONFINS", "de": "CIDADE ADM", "para": "GALO", "rumos": "013° / 193°", "max": "3500", "min": "3500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "CONFINS", "de": "GALO", "para": "LAGOA DOS MARES", "rumos": "357° / 177°", "max": "3500", "min": "3500", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "ESMERALDAS", "de": "PEDREIRA", "para": "ESMERALDAS", "rumos": "324° / 144°", "max": "4000", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "ESMERALDAS", "de": "ESMERALDAS", "para": "CHALÉS", "rumos": "017° / 197°", "max": "4000", "min": "3900", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "HARAS", "de": "GALPÕES", "para": "HARAS", "rumos": "019° / 199°", "max": "4100", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "HARAS", "de": "HARAS", "para": "CAPIM BRANCO", "rumos": "019° / 199°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "JABOTICATUBAS", "de": "VELHAS", "para": "JABOTICATUBAS", "rumos": "050° / 230°", "max": "4100", "min": "3400", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "LAGOA", "de": "OLHOS", "para": "LAGOA", "rumos": "082° / 262°", "max": "3600", "min": "3400", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "LAGOA", "de": "LAGOA", "para": "VELHAS", "rumos": "098° / 278°", "max": "3600", "min": "3400", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "LESTE", "de": "MATRIZ STA LUZIA", "para": "RAVENA", "rumos": "141° / 321°", "max": "4500", "min": "4100", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "LESTE", "de": "RAVENA", "para": "VIADUTO", "rumos": "095° / 275°", "max": "4500", "min": "4400", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NEVES", "de": "ESMERALDAS", "para": "GALPÕES", "rumos": "068° / 248°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NEVES", "de": "GALPÕES", "para": "VERA CRUZ", "rumos": "063° / 243°", "max": "3900", "min": "3700", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NEVES", "de": "VERA CRUZ", "para": "LAGOA DOS MARES", "rumos": "086° / 266°", "max": "3800", "min": "3700", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "NORTE", "de": "ETE", "para": "VERA CRUZ", "rumos": "352° / 172°", "max": "3900", "min": "3600", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "NORTE", "de": "VERA CRUZ", "para": "HARAS", "rumos": "324° / 144°", "max": "3900", "min": "3700", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NORTE", "de": "HARAS", "para": "PEDÁGIO", "rumos": "324° / 144°", "max": "4000", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NORTE", "de": "PEDÁGIO", "para": "CAPIM BRANCO", "rumos": "080° / 260°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NORTE", "de": "CAPIM BRANCO", "para": "MINERADORA", "rumos": "089° / 269°", "max": "3800", "min": "3500", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NOVA LIMA", "de": "BH SHOPPING", "para": "NOVA LIMA", "rumos": "122° / 302°", "max": "4700", "min": "4600", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "NOVA LIMA", "de": "NOVA LIMA", "para": "RIO ACIMA", "rumos": "166° / 346°", "max": "4700", "min": "3800", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "OESTE", "de": "LAGOA PETROBRÁS", "para": "VALLOUREC", "rumos": "083° / 263°", "max": "4100", "min": "3800", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "OESTE", "de": "VALLOUREC", "para": "INTERLOGOS", "rumos": "085° / 265°", "max": "4100", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "OESTE", "de": "INTERLOGOS", "para": "PARQUE", "rumos": "082° / 262°", "max": "4200", "min": "4100", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "PONTE", "de": "ESTÂNCIA", "para": "PONTE", "rumos": "208° / 028°", "max": "3500", "min": "3400", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "PRATES", "de": "GARAGEM", "para": "PRATES", "rumos": "104° / 284°", "max": "4000", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "RAPOSOS", "de": "HELICENTRO", "para": "NOVA LIMA", "rumos": "081° / 261°", "max": "5000", "min": "5000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "RAPOSOS", "de": "NOVA LIMA", "para": "RAPOSOS", "rumos": "088° / 268°", "max": "4300", "min": "3800", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "RAPOSOS", "de": "RAPOSOS", "para": "CAETÉ", "rumos": "086° / 266°", "max": "4300", "min": "4300", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "SABARÁ", "de": "NOVA LIMA", "para": "SABARÁ", "rumos": "047° / 227°", "max": "4300", "min": "3900", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "SABARÁ", "de": "SABARÁ", "para": "RAVENA", "rumos": "048° / 228°", "max": "4500", "min": "4300", "rec": true, "esp": "D · APP-BH 120.200"}, {"rota": "SETE LAGOAS", "de": "GARAGEM", "para": "PEDREIRA", "rumos": "008° / 188°", "max": "4000", "min": "3700", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "SETE LAGOAS", "de": "PEDREIRA", "para": "GALPÕES", "rumos": "007° / 187°", "max": "4000", "min": "3900", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "SETE LAGOAS", "de": "GALPÕES", "para": "CHALÉS", "rumos": "350° / 170°", "max": "4000", "min": "3900", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "SETE LAGOAS", "de": "CHALÉS", "para": "PEDÁGIO", "rumos": "001° / 181°", "max": "4000", "min": "3900", "rec": false, "esp": "G · FCA North 120.425"}, {"rota": "SUL", "de": "HELICENTRO", "para": "BH SHOPPING", "rumos": "035° / 215°", "max": "5000", "min": "5000", "rec": false, "esp": "G · FCA South 122.550"}, {"rota": "SUL", "de": "BH SHOPPING", "para": "PARQUE", "rumos": "037° / 217°", "max": "4400", "min": "4200", "rec": false, "esp": "D · APP-BH 120.200"}, {"rota": "VILLE", "de": "VILLE", "para": "VELHAS", "rumos": "123° / 303°", "max": "3700", "min": "3400", "rec": true, "esp": "D · APP-BH 120.200"}];
const rehPontos = {"ARENA MRV": [-44.01611, -19.93083], "INTERLOGOS": [-43.98131, -19.95386], "ESTRELA": [-43.96778, -19.96333], "BH SHOPPING": [-43.94528, -19.97306], "SABARÁ": [-43.81444, -19.895], "CAETÉ": [-43.67083, -19.89833], "RAVENA": [-43.77194, -19.80972], "VELHAS": [-43.79778, -19.61389], "CAPIM BRANCO": [-44.14056, -19.55083], "VERA CRUZ": [-44.05361, -19.6975], "PEDREIRA": [-44.09333, -19.86917], "CEASA": [-44.04972, -19.89583], "PRATES": [-43.98863, -19.90994], "PARQUE": [-43.93306, -19.92611], "FLORES": [-44.16558, -19.91388], "GARAGEM": [-44.07779, -19.92386], "MATER DEI": [-43.9575, -19.92694], "ESMERALDAS": [-44.17278, -19.825], "CHAMINÉ": [-44.02389, -19.94722], "VALLOUREC": [-44.00194, -19.96444], "MATRIZ STA LUZIA": [-43.85056, -19.77028], "ESTÂNCIA": [-43.90722, -19.50972], "ROCHEDO": [-44.00772, -19.49602], "MINERADORA": [-44.09167, -19.53], "CIDADE ADM": [-43.94889, -19.78417], "GALO": [-43.95694, -19.74167], "LAGOA DOS MARES": [-43.99472, -19.66861], "CHALÉS": [-44.19, -19.67694], "GALPÕES": [-44.12222, -19.77639], "HARAS": [-44.13229, -19.65261], "JABOTICATUBAS": [-43.7475, -19.51861], "OLHOS": [-43.91008, -19.64869], "LAGOA": [-43.89351, -19.63914], "VIADUTO": [-43.67667, -19.78083], "ETE": [-44.00583, -19.77361], "PEDÁGIO": [-44.22194, -19.60139], "NOVA LIMA": [-43.85778, -19.98583], "RIO ACIMA": [-43.78056, -20.08083], "LAGOA PETROBRÁS": [-44.11444, -20.02583], "PONTE": [-43.91143, -19.56004], "HELICENTRO": [-43.96222, -20.04722], "RAPOSOS": [-43.80806, -19.96361], "VILLE": [-43.9041, -19.59583]};
const portoes = {"REA": {"INTERSEÇÃO": "SBBH", "PAZ": "SBBH", "MINA": "SBBH", "CAMPINHO": "SBCF/SBLS", "PONTE": "SBCF", "JABOTICATUBAS": "SBLS"}, "REH": {"CEASA": "SBBH", "CIDADE ADM": "SBBH", "ETE": "SBBH", "MATRIZ STA LUZIA": "SBBH", "PARQUE": "SBBH", "LAGOA DOS MARES": "SBCF", "PONTE": "SBCF", "VILLE": "SBCF", "LAGOA": "SBLS", "OLHOS": "SBLS"}};
var corRec = '#c026d3', corObr = '#0284c7', corReh = '#0f766e', corRehRec = '#b45309';
var grupoRea = L.featureGroup();
var reaRotuladas = {};
reaTrechos.forEach(function (t) {
    var a = paraLatLng(reaPontos[t.de]), b = paraLatLng(reaPontos[t.para]);
    var cor = t.rec ? corRec : corObr;
    L.polyline([a, b], { color: cor, weight: 4, opacity: 0.9, dashArray: t.rec ? null : '8 6' })
        .bindPopup('<b>REA ' + t.rota + '</b><br>' + t.de + ' ⇄ ' + t.para + '<br>Tracks: ' + t.rumos +
            '<br>Max / min (ft): ' + t.max + ' / ' + t.min + '<br>' + t.esp +
            (t.rec ? '<br>Recommended: APP clearance before entering' : '<br>Mandatory') +
            (t.rev ? '<br>Direction depends on the SBBH runway' : ''))
        .addTo(grupoRea);
    // Um rótulo por corredor no trecho do meio; os demais trechos só com zoom maior
    var trechosRea = reaTrechos.filter(function (x) { return x.rota === t.rota; });
    var principal = trechosRea[Math.floor((trechosRea.length - 1) / 2)] === t;
    L.marker([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], { opacity: 0, interactive: false, icon: L.divIcon({ className: '', iconSize: [0, 0] }) })
        .bindTooltip(t.rota, { permanent: true, direction: 'center', className: principal ? 'rea-rotulo' : 'rea-rotulo rea-rotulo-trecho' })
        .addTo(grupoRea);
});
Object.keys(reaPontos).forEach(function (n) {
    var portao = portoes.REA[n];
    L.circleMarker(paraLatLng(reaPontos[n]), portao ?
        { radius: 5, color: '#0f172a', weight: 2, fillColor: '#facc15', fillOpacity: 1 } :
        { radius: 3.5, color: '#334155', weight: 1.5, fillColor: '#ffffff', fillOpacity: 1 })
        .bindTooltip(portao ? 'Gate ' + n + ' (' + portao + ')' : n).addTo(grupoRea);
});

var grupoReh = L.featureGroup();
var rehRotuladas = {};
rehTrechos.forEach(function (t) {
    var linha = [paraLatLng(rehPontos[t.de]), paraLatLng(rehPontos[t.para])];
    var classeG = t.esp.charAt(0) === 'G';
    L.polyline(linha, { color: t.rec ? corRehRec : corReh, weight: 2.5, opacity: 0.9, dashArray: classeG ? '5 4' : null })
        .bindPopup('<b>REH ' + t.rota + '</b><br>' + t.de + ' ⇄ ' + t.para + '<br>Tracks: ' + t.rumos +
            '<br>Max / min (ft): ' + t.max + ' / ' + t.min + '<br>' + t.esp +
            (t.rec ? '<br>Recommended: APP clearance before entering' : '<br>Mandatory'))
        .addTo(grupoReh);
    // Um rótulo por REH, no primeiro trecho, só com zoom maior
    if (!rehRotuladas[t.rota]) {
        rehRotuladas[t.rota] = true;
        L.marker([(linha[0][0] + linha[1][0]) / 2, (linha[0][1] + linha[1][1]) / 2], { opacity: 0, interactive: false, icon: L.divIcon({ className: '', iconSize: [0, 0] }) })
            .bindTooltip(t.rota, { permanent: true, direction: 'center', className: 'reh-rotulo' })
            .addTo(grupoReh);
    }
});
Object.keys(rehPontos).forEach(function (n) {
    var portao = portoes.REH[n];
    L.circleMarker(paraLatLng(rehPontos[n]), portao ?
        { radius: 4, color: '#0f172a', weight: 1.5, fillColor: '#facc15', fillOpacity: 1 } :
        { radius: 2.5, color: corReh, weight: 1.5, fillColor: '#ffffff', fillOpacity: 1 })
        .bindTooltip(portao ? 'Gate ' + n + ' (' + portao + ')' : n).addTo(grupoReh);
});

var mapa = L.map('mapa-tma', {
    minZoom: 3,
    maxZoom: 13,
    layers: [tileMapaClaro, grupoFir, grupoTma, grupoCtr, grupoRea]
});

mapa.fitBounds(grupoTma.getBounds().extend(grupoCtr.getBounds()), { padding: [20, 20] });

var camadas = {
    "TMAs": grupoTma,
    "CTRs": grupoCtr,
    "FIR boundary": grupoFir,
    "Visual corridors (REA)": grupoRea,
    "Helicopter routes (REH)": grupoReh,
    "APP sectors (elementary)": grupoSetores
};
Object.keys(gruposCombinados).forEach(function (nome) {
    // Inside the overlayPane, which Leaflet's CSS protects from the theme's max-width
    var painel = mapa.createPane('comb-' + nome, mapa.getPane('overlayPane'));
    painel.style.opacity = 0.35;
    camadas['Combined ' + nome] = gruposCombinados[nome];
});

L.control.layers({
    "Light": tileMapaClaro,
    "Dark": tileMapaEscuro,
    "Arcgis Satellite": tileMapaSatelite
}, camadas).addTo(mapa);

// Corridor labels only when zoomed in enough not to clutter
function detalheRea() {
    elemento.classList.toggle('rea-zoom-baixo', mapa.getZoom() < 8);
    elemento.classList.toggle('rea-zoom-medio', mapa.getZoom() < 10);
    elemento.classList.toggle('reh-zoom-baixo', mapa.getZoom() < 11);
}
mapa.on('zoomend', detalheRea);
detalheRea();

// Legenda das classes
var legenda = L.control({ position: 'bottomleft' });
legenda.onAdd = function () {
    var div = L.DomUtil.create('div', 'mapa-legenda');
    div.innerHTML = '<b>Class</b>' + ['A', 'C', 'D'].map(function (c) {
        return '<div><span style="background:' + cores[c] + '"></span>' + c + '</div>';
    }).join('') +
        '<div><span class="rea-linha"></span>Recommended REA</div>' +
        '<div><span class="rea-linha g"></span>Mandatory REA (G)</div>' +
        '<div><span style="background:#facc15;border-radius:50%"></span>Gate</div>';
    return div;
};
legenda.addTo(mapa);

})();
</script>
