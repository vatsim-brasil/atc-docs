---
title: SBME - Macaé
tags:
    - Aeródromo
    - Controlado
    - SBCW
---

--8<-- "includes/abreviacoes.md"

## :material-information-outline: General Information

|                              | Information                                   |
|------------------------------|-----------------------------------------------|
| **Aerodrome name**           | Macaé/Rio de Janeiro – Joaquim de Azevedo Mancebo |
| **Type of Operation**        | Domestic and Public, VFR and IFR[^rotaer]     |
| **Transition altitude**      | 4000 ft[^iac]                                 |
| **Elevation**                | 10 ft (3 m)                                   |
| **Largest aircraft**         | Code 3C on runway 05/23; wingspan up to 36 m on the apron[^rotaer][^adc] |
| **Airspace**                 | Macaé CTR, class C, GND/500 ft, under the Macaé TMA |
| **Accepts A380?** | :material-close:{ style="color:#d63d3d" } |

## :material-monitor-dashboard: Useful Information

=== ":material-monitor-dashboard: Dashboard"
    Select one of the tools in the tabs above (Charts, Weather or Traffic) to access the aerodrome information.

=== ":material-file-document: Aeronautical Charts"
    <iframe class="chart-iframe" src="https://api.chartfox.org/v2/interfaces/airport/SBME?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI5YjAzYTg5Yi0yZTY1LTQ1MzAtOTRhMi1iNTE1OWU1NzE3M2EiLCJqdGkiOiI4MDgyNjZhYWZhZDg1ZDJmNzZmODMwOTM0MTI1YTU3M2UyMjExMDU2MDI4ODJhNGQwMDdjMmNlNDRmNDRiNDcxOTVhNzYyMzg0YTFjYTc5MiIsImlhdCI6MTc4MjY4Mjk4OS40MjEzODIsIm5iZiI6MTc4MjY4Mjk4OS40MjEzODcsImV4cCI6MjQxMzgzNDk4OS40MTQ2MzgsInN1YiI6ImNhOWU2ODJmLTk3MmUtNDQwMC1hZTk0LTIwMTNjNTI1MWQ5NiIsInNjb3BlcyI6WyJpbnRlcmZhY2U6YWlycG9ydENoYXJ0cyJdfQ.fpe9LYMNVLeGlOP91pNic8qD0vluZyJdKIuQVnSwLBrGKxf8WtLWXN37D51AuR1qKMIghQDJ2rhf3NYiuYF9DeSTU84vjEjL8rlyMcRrsa8KJxRxlmGxQ5HWwMgFTLbEN61_ocfha66bXnHW-6dfhsJ0iC86PxAnYhFdggo2eUeExWQ_oZF2cTMg2x6xIm37cBcYL9LZN8T43NAu0wlN3qjyJUIUmPU1KD96FgohPJIn8AqI-h8CoCISnOfOITqhK4EgOIIV9viiXcBqv1CzSpYypOJcFFf2XQTDvfK93XnUBJPTo-Y_meB8XqFYfkwdQXgs6O-JCef9pojnNKRNGtgnVuiOXvI2RD7IAPPEJxv8yZ7W1BIciyMGHbHV8ZF959M4XL6n2oKD-vsE-tJe3JBsbP6MPc14gCmPw_zQ-nCK3kGS0rhoZHPcmRl0Gb-OYgn9HWybnI9m4-BOOoqtWkaqQt1nwhIFVTcwaBXy1jndU3I-0uyyBY88_GQQBSZ85sOgSmDVJOkHOrnDV6nxrLYRtUQigNfJ-m7IFfOQoRjFmtoHcswhjfrrHEI1laNSsZg6I_9eO-S6ccyxSS5QJtEaOM-wOlM6rDsswny2Q5QxCAL9VlZT3YMzz5ZCpprK_YpNmQoT-iGAdI0w2CJssDAGGreggc5t8XpwpdSUsfo"></iframe>

=== ":material-weather-partly-cloudy: Weather"
    <div id="metar-taf-container" data-airport="SBME" class="weather-card-container">
        <div class="weather-card metar" id="metar-content">
            Loading METAR<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
        <div class="weather-card taf" id="taf-content">
            Loading TAF<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
    </div>

=== ":material-radar: VATSIM Traffic"
    [:material-radar: Traffic](https://vatsim-radar.com/?airport=SBME){ .md-button .btn-vatsim-custom target="_blank" style="flex: 1; min-width: 150px; text-align: center; margin: 0; display: inline-flex; align-items: center; justify-content: center; gap: 8px;align:center;" }

---

## :material-routes: Runways

### Airplane runway and helicopter runway

SBME has **two almost parallel runways, very close together** (58 m between centrelines at threshold 06, 117 m at 24): **05/23**, to the west, and the shorter **06/24**, between it and the apron. Macaé is the base for the helicopters serving the Campos Basin platforms. **Every taxiway from the apron to 05/23 crosses 06/24.**

<div class="grid cards" markdown>

-   :material-airplane:{ .lg .middle } **Airplanes: `05` / `23`**

    ---

    1410 × 30 m, code 3C, PAPI at both thresholds. RNP approaches to 05 and 23. Jets and scheduled flights.

-   :material-helicopter:{ .lg .middle } **Helicopters: `06` / `24`**

    ---

    899 × 30 m, code 2B. All 06/24 IACs (RNP W 06, RNP X and Y 24, VOR 06) are **category H only**[^iac]. **Closed to turbojets**[^rotaer].

</div>

!!! warning "One runway at a time"
    The centrelines are closer than the minimum for simultaneous operations, VFR or IFR. **There can be no landing or take-off on both runways at the same time**[^rotaer]: the Tower sequences the 05/23 airplanes and the 06/24 helicopters as if it were a single runway.

- The ROTAER sets no preferential runway: the direction (05/06 or 23/24) follows the wind and applies to both runways.
- **HS1:** thresholds **05** and **06** sit side by side, 300 m apart. Watch out for runway confusion on landing[^adc].
- Instrument departure: **SID OMNI** from every threshold, with a minimum gradient of **5%** up to FL075[^iac].

### Runway data

| Runway | Dimensions | TORA | LDA | Approach | Remarks |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **05** | 1410 × 30 m | 1410 m | 1410 m | RNP (LNAV/VNAV) | PAPI |
| **23** | 1410 × 30 m | 1410 m | 1410 m | RNP | PAPI |
| **06** | 899 × 30 m | 899 m | 899 m | RNP W and VOR (CAT H) | No turbojets |
| **24** | 899 × 30 m | 899 m | 899 m | RNP X and RNP Y (CAT H) | No turbojets |

---

## :material-headset: ATC Units

| Code | Abbr. | Callsign | Frequency | Remarks |
| :--- | :---: | :--- | :---: | :--- |
| **SBME_ATIS** | `AME` | Macaé ATIS | **127.775** | |
| **SBME_TWR** | `TME` | Macaé Tower | **118.450** | Also ground and ATC clearance |

- The VATSIM package only has the **Tower**: there is no Ground, Clearance Delivery or DCL. The ADC doesn't publish Ground or Clearance either[^adc].
- **Without the Tower:** the Macaé CTR goes to `SBWE_T1_APP` and, above it, `SBWE_W_APP`, `SBWE_APP` and Curitiba ACC. See the [Macaé TMA](../../../terminais/sbcw-curitiba/SBWE.en.md).

### Macaé CTR

| Airspace | Limits | Class | Coverage (bottom to top) |
| :--- | :--- | :---: | :--- |
| **Macaé CTR** | GND – 500 FT | <span class="classe-badge classe-c">C</span> | `SBME_TWR` → `SBWE_T1_APP` → `SBWE_W_APP` → `SBWE_APP` |

- The Macaé TMA (APP sector **T1**) starts above 500 ft. IFR departures and arrivals are coordinated with `SBWE_T1_APP` or whoever is covering it.

---

## :material-map-marker-radius: Areas of responsibility

As there is only a Tower position, **SBME_TWR** controls everything: the four aprons, the taxiways and both runways. Neither the package nor the ADC has Ground or Apron.

- **Departure:** the Tower gives the ATC clearance, start-up and taxi and clears the take-off on the same frequency.
- **Arrival:** the Tower clears the landing and, once the aircraft has vacated, the taxi to the apron.
- **Vacating 05/23 is not enough (HS2 and HS3):** the **B** and **D** holding points between the runways lie **inside the 05/23 protected area**. Aircraft passing them have not yet vacated the runway[^adc]. Consider 05/23 clear only once the aircraft has crossed 06/24.

---

## :material-transit-connection-variant: Ground flow

!!! abstract "General rule"
    - **No parallel taxiway.** The apron **yellow line** runs along the four aprons, and three taxiways link the apron to the runways: **A** (threshold 06), **B** (middle) and **D** (threshold 24). All three cross 06/24 to reach 05/23.
    - No taxiway reaches the 05/23 thresholds: to depart, aircraft **backtrack**. On 06/24, A and D reach the thresholds.
    - **Wingspan limits on the yellow line**[^rotaer]:
        - between **A** and stand **28**: up to **24 m**;
        - between **B** and stands **26** and **27**: up to **36 m**;
        - between **D** and stands **25** and **01**: up to **21 m**.
    - In practice, **ATRs, E-Jets and B737/A320s only use B**. A and D are for smaller airplanes and helicopters.

=== "Runways 05 and 06"

    <figure markdown="span">
      ![Ground flow on runways 05 and 06: 05 departures via B, crossing 06/24 and backtracking on 05/23 to the threshold; small airplanes via A; 05 landings vacating via B; helicopters landing on 06 and vacating via D to the north apron](img/sbme-fluxo-05.svg){ loading=lazy }
      <figcaption>Green: departures. Blue: arrivals. Dashed orange: airplanes up to 24 m. Dashed teal: helicopters.</figcaption>
    </figure>

    - **Departures (05):** yellow line and **B**, crossing 06/24, then **backtrack** ~785 m on 05/23 to threshold 05.
    - **Airplanes up to 24 m wingspan:** may use **A** and backtrack ~310 m.
    - **Arrivals (05):** vacate via **B** (~785 m) and cross 06/24. Aircraft rolling past B vacate via **D** (~1190 m, up to 21 m) or backtrack to B.
    - **Helicopters (06):** depart from threshold 06, via **A**. After landing, they vacate via **B** or via **D**, next to the north apron.

    Example: `AZU4321, taxi to holding point runway 05 via B. Cross runway 06, enter and backtrack runway 05.`

=== "Runways 23 and 24"

    <figure markdown="span">
      ![Ground flow on runways 23 and 24: 23 departures via B, crossing 06/24 and backtracking on 05/23 to threshold 23; small airplanes via D; 23 landings vacating via B; helicopters departing 24 via D and vacating via B](img/sbme-fluxo-23.svg){ loading=lazy }
      <figcaption>Green: departures. Blue: arrivals. Dashed orange: airplanes up to 21 m. Dashed teal: helicopters.</figcaption>
    </figure>

    - **Departures (23):** yellow line and **B**, crossing 06/24, then **backtrack** ~620 m on 05/23 to threshold 23.
    - **Airplanes up to 21 m wingspan:** may use **D** and backtrack ~215 m.
    - **Arrivals (23):** vacate via **B** (~620 m) and cross 06/24. Aircraft rolling past B vacate via **A** (~1095 m, up to 24 m) or backtrack to B.
    - **Helicopters (24):** depart from threshold 24, via **D**. After landing, they vacate via **B** and follow the yellow line to the north apron.

    Example: `PR-ABC, taxi to holding point runway 24 via D.`

!!! note "Backtracking and the other runway"
    While an aircraft backtracks on 05/23 the runway is occupied, and 06/24 has no landings or take-offs either (one runway at a time). Plan the backtrack between arrivals.

### Runway exits

| Runway | Exits |
| :---: | :--- |
| **05** | **B** (~785 m) or **D** (~1190 m, up to 21 m) |
| **23** | **B** (~620 m) or **A** (~1095 m, up to 24 m) |
| **06** | **B** (~480 m) or **D** (end) |
| **24** | **B** (~415 m) or **A** (end) |

<small>Approximate distance from the threshold to the exit, measured on the diagram. From 05/23, every exit crosses 06/24.</small>

### Ground restrictions

| Restriction | Where |
| :--- | :--- |
| **HS1** | Thresholds 05 and 06 side by side: risk of runway confusion on landing[^adc] |
| **HS2 and HS3** | B and D holding points between the runways, inside the 05/23 protected area: not "runway vacated"[^adc] |
| **North apron** | Closed to airplanes: helicopters only[^rotaer] |
| **Helicopters on the apron** | Enter the apron **by ground taxi**, not flying, except skid-equipped helicopters or in an emergency[^rotaer] |

---

## :material-airplane-takeoff: Takeoff points

<figure markdown="span">
  ![Overview of SBME with runways 05/23 and 06/24, the South, South Central, North Central and North aprons, hotspots HS1 to HS3 and the takeoff points at the thresholds](img/sbme-visao-geral.svg){ loading=lazy }
  <figcaption>Takeoff points (purple) with the available TORA. Red circles: hotspots. Circled letters: South (S), South Central (CS), North Central (CN) and North (N) aprons.</figcaption>
</figure>

| Runway | Point | TORA | How to get there |
| :---: | :---: | :---: | :--- |
| **05** | Threshold | 1410 m | **B** and backtrack ~785 m; up to 24 m, **A** and backtrack ~310 m |
| **23** | Threshold | 1410 m | **B** and backtrack ~620 m; up to 21 m, **D** and backtrack ~215 m |
| **06** | Threshold | 899 m | **A** |
| **24** | Threshold | 899 m | **D** |

- The ROTAER publishes no intersection departures.

---

## :material-sign-direction: Aprons

One continuous apron east of the runways, split into four parts[^adc]. Stands follow the PDC 1 and 2 charts. SBME mainly handles *offshore* helicopters; airplanes park on the central stands and the south apron.

<div class="patios">
<section class="patio patio--largo">
<header class="patio__cab"><span class="patio__num" title="North Central Apron"><small>Apron</small>CN</span><span class="patio__info"><strong>North Central</strong><span>In front of the passenger terminal, via B</span><span class="patio__pos">Stand 26</span></span></header>
<div class="patio__cias"><p class="patio__nota">Scheduled flights and larger airplanes, up to 36 m wingspan. VAs use this stand.</p></div>
</section>
<section class="patio">
<header class="patio__cab"><span class="patio__num" title="South Central Apron"><small>Apron</small>CS</span><span class="patio__info"><strong>South Central</strong><span>South of B</span><span class="patio__pos">Stand 27 and INS point</span></span></header>
<div class="patio__cias"><p class="patio__nota">Up to 36 m wingspan.</p></div>
</section>
<section class="patio">
<header class="patio__cab"><span class="patio__num" title="South Apron"><small>Apron</small>S</span><span class="patio__info"><strong>South</strong><span>Between South Central and A, next to the tower</span><span class="patio__pos">Stands 28 to 36</span></span></header>
<div class="patio__cias"><p class="patio__nota">General aviation and helicopters. Yellow line up to 24 m wingspan.</p></div>
</section>
<section class="patio">
<header class="patio__cab"><span class="patio__num" title="North Apron"><small>Apron</small>N</span><span class="patio__info"><strong>North</strong><span>Past D, next to the hangars</span><span class="patio__pos">Stands 01 to 25</span></span></header>
<div class="patio__cias"><p class="patio__nota">Helicopters only. Yellow line up to 21 m between D, 25 and 01.</p></div>
</section>
</div>

---

## :material-clipboard-text-outline: Other procedures

### Traffic circuit

| Aircraft | Minimum altitude |
| :--- | :---: |
| **Airplanes (categories A, B and C)** | **1500 ft**[^rotaer] |
| **Helicopters (category H)** | **600 ft**[^rotaer] |

- SBME has no VAC chart: the circuit side follows the Tower's instruction.

### IFR procedures

- **Arrivals:** RNP 05 (LNAV/VNAV and LNAV) and RNP 23 for airplanes. On 06/24, RNP W 06, VOR 06 and RNP X and RNP Y 24, for helicopters only[^iac].
- **Departures:** SID **OMNI** from every threshold: climb on runway heading to **500 ft**, then turn as cleared by the APP. Minimum gradient **5% up to FL075**[^iac].
- Macaé APP (`SBWE_*_APP`) handles the helicopter routes to the platforms. See the [Macaé TMA](../../../terminais/sbcw-curitiba/SBWE.en.md).

[^rotaer]: [ROTAER SBME](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBME).
[^adc]: ADC (AMDT 2507A1), PDC 1 (AMDT 2507A1) and PDC 2 (AMDT 2512A1) charts SBME ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBME)).
[^iac]: IAC RNP 05, RNP 23, RNP W 06, RNP X and RNP Y 24 and VOR 06 and SID OMNI RWY 05/23 and 06/24 charts (AMDT 2509A1 to 2611A1) ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBME)).

<small>Diagrams drawn by VATSIM Brasil on [OpenStreetMap](https://www.openstreetmap.org/copyright) geometry (ODbL), checked against the SBME ADC and PDC charts. Not for real-world navigation. Normative sources: ROTAER SBME, ADC and PDC 1 AMDT 2507A1, PDC 2 AMDT 2512A1, IAC and SID AMDT 2509A1 to 2611A1.</small>
