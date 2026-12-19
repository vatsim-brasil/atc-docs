---
  title: SBSC - Santa Cruz
  tags:
    - Aeródromo
    - Controlado
    - SBCW
---

--8<-- "includes/abreviacoes.md"

## :material-information-outline: General Information

|                              | Information                                   |
|------------------------------|-----------------------------------------------|
| **Aerodrome name**           | Rio de Janeiro / Santa Cruz – Campo Nero Moura (Santa Cruz Air Force Base) |
| **Type of Operation**        | Military, VFR and IFR[^rotaer]                |
| **Transition altitude**      | 7000 ft[^sid]                                 |
| **Elevation**                | 10 ft (3 m)                                   |
| **Airspace**                 | Santa Cruz CTR, GND/2500 ft, class C, under the Rio TMA; Santa Cruz APP's own area from 6500 ft to FL245 |
| **Operational agreement**    | [Military base under the FABv – VATBRZ LOA](#military-operation) (ALA 12) |
| **Accepts A380?** | :material-close:{ style="color:#d63d3d" } |

## :material-monitor-dashboard: Useful Information

=== ":material-monitor-dashboard: Dashboard"
    Select one of the tools in the tabs above (Charts, Weather or Traffic) to access the aerodrome information.

=== ":material-file-document: Aeronautical Charts"
    <iframe class="chart-iframe" src="https://api.chartfox.org/v2/interfaces/airport/SBSC?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI5YjAzYTg5Yi0yZTY1LTQ1MzAtOTRhMi1iNTE1OWU1NzE3M2EiLCJqdGkiOiI4MDgyNjZhYWZhZDg1ZDJmNzZmODMwOTM0MTI1YTU3M2UyMjExMDU2MDI4ODJhNGQwMDdjMmNlNDRmNDRiNDcxOTVhNzYyMzg0YTFjYTc5MiIsImlhdCI6MTc4MjY4Mjk4OS40MjEzODIsIm5iZiI6MTc4MjY4Mjk4OS40MjEzODcsImV4cCI6MjQxMzgzNDk4OS40MTQ2MzgsInN1YiI6ImNhOWU2ODJmLTk3MmUtNDQwMC1hZTk0LTIwMTNjNTI1MWQ5NiIsInNjb3BlcyI6WyJpbnRlcmZhY2U6YWlycG9ydENoYXJ0cyJdfQ.fpe9LYMNVLeGlOP91pNic8qD0vluZyJdKIuQVnSwLBrGKxf8WtLWXN37D51AuR1qKMIghQDJ2rhf3NYiuYF9DeSTU84vjEjL8rlyMcRrsa8KJxRxlmGxQ5HWwMgFTLbEN61_ocfha66bXnHW-6dfhsJ0iC86PxAnYhFdggo2eUeExWQ_oZF2cTMg2x6xIm37cBcYL9LZN8T43NAu0wlN3qjyJUIUmPU1KD96FgohPJIn8AqI-h8CoCISnOfOITqhK4EgOIIV9viiXcBqv1CzSpYypOJcFFf2XQTDvfK93XnUBJPTo-Y_meB8XqFYfkwdQXgs6O-JCef9pojnNKRNGtgnVuiOXvI2RD7IAPPEJxv8yZ7W1BIciyMGHbHV8ZF959M4XL6n2oKD-vsE-tJe3JBsbP6MPc14gCmPw_zQ-nCK3kGS0rhoZHPcmRl0Gb-OYgn9HWybnI9m4-BOOoqtWkaqQt1nwhIFVTcwaBXy1jndU3I-0uyyBY88_GQQBSZ85sOgSmDVJOkHOrnDV6nxrLYRtUQigNfJ-m7IFfOQoRjFmtoHcswhjfrrHEI1laNSsZg6I_9eO-S6ccyxSS5QJtEaOM-wOlM6rDsswny2Q5QxCAL9VlZT3YMzz5ZCpprK_YpNmQoT-iGAdI0w2CJssDAGGreggc5t8XpwpdSUsfo"></iframe>

=== ":material-weather-partly-cloudy: Weather"
    <div id="metar-taf-container" data-airport="SBSC" class="weather-card-container">
        <div class="weather-card metar" id="metar-content">
            Loading METAR<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
        <div class="weather-card taf" id="taf-content">
            Loading TAF<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
    </div>

=== ":material-radar: VATSIM Traffic"
    [:material-radar: Traffic](https://vatsim-radar.com/?airport=SBSC){ .md-button .btn-vatsim-custom target="_blank" style="flex: 1; min-width: 150px; text-align: center; margin: 0; display: inline-flex; align-items: center; justify-content: center; gap: 8px;align:center;" }

## :material-shield-airplane: Military operation

!!! warning "Military base: positions for FABv controllers only"
    SBSC is **Santa Cruz Air Force Base (ALA 12)**, one of the military bases listed in the [FABv – VATBRZ Letter of Agreement](../../../../documentos/cartas-acordo-operacional/fabv.en.md)[^loa]. Every SBSC position in the package is military (`SBSC_MIL_*`) and may only be used by a **military controller certified by FABv**, listed on the Military ATC roster on the FABv website. VATSIM Brasil civil controllers **do not open** these positions.

What the agreement sets out for the base[^loa]:

| Who is connected at SBSC | How control works |
| :--- | :--- |
| :material-account: **No FABv controller** | The CTR and the Santa Cruz APP area belong to Rio APP (`SBWJ_S_APP`, then `SBWJ_APP`) and, without it, to Curitiba ACC. Military pilots talk to the online civil controller or, with nobody online, coordinate on UNICOM. |
| :material-account-tie: **Military controller only** | They also take over the **civil traffic** at SBSC, to avoid conflicts with military traffic. |
| :material-account-multiple: **Military controller and Rio APP** | The airspace is split between civil and military: each controls its own traffic. Both open a **coordination channel** as soon as the position opens. |

- **Military flights** are only those flown by members of FABv or another VSO-approved organisation. A non-member using an air force callsign (`FAB1234`, for example) is flying a **civil flight** and follows VATSIM civil rules.
- **Ratings:** S2 opens `SBSC_MIL_DEL`, `SBSC_MIL_GND` and `SBSC_MIL_TWR`; S3 also opens `SBSC_MIL_APP`. Military controller trainees only connect with a FABv instructor.
- **Restriction or closure:** FABv may restrict or close SBSC airspace for an operation, notifying the FIRs and VATBRZ **1 week** in advance and by NOTAM. During the operation, civil traffic is routed away from the area, including landings and departures.

## :material-routes: Runways

### Single runway

SBSC has **one runway**, **05/23** (2739 × 45 m, asphalt), with PAPI at both ends[^adc].

- **Preferred: 23**[^rotaer].
- There are **arresting barriers** (cable) between the stopways and both thresholds: land with caution[^rotaer].

### Runway data

| Runway | Dimensions | TORA | ASDA | LDA | Approaches (IAC) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **05** | 2739 × 45 m | 2739 m | 3090 m | 2739 m | RNP Y, VOR U, VOR Z, NAV APV, PAR S, PAR X |
| **23** | 2739 × 45 m | 2739 m | 3089 m | 2739 m | RNP Z, VOR T, NAV APV, PAR T, PAR W |

- The **PAR** procedures are precision approach radar approaches: the controller talks the aircraft down to the runway. On the network, they need a military controller providing the service[^loa].
- **IFR departures (SID):** OMNI (05 and 23), RNAV SINCE 1A (05), RNAV UGSUK 1A (23) and RNAV UTNOP 1A (05 and 23)[^sid].

---

## :material-headset: ATC Units

| Code | Abbr. | Callsign | Frequency | Remarks |
| :--- | :---: | :--- | :---: | :--- |
| **SBSC_MIL_DEL** | `DSC` | Santa Cruz Clearance | **132.200** | FABv controllers only |
| **SBSC_MIL_GND** | `GSC` | Santa Cruz Ground | **121.800** | FABv controllers only |
| **SBSC_MIL_TWR** | `TSC` | Santa Cruz Tower | **118.800** | FABv controllers only; Santa Cruz CTR |
| **SBSC_MIL_APP** | `ASC` | Santa Cruz Control | **133.700** | FABv controllers only; see [Santa Cruz APP](#santa-cruz-app) |

---

## :material-radar: Santa Cruz APP

Santa Cruz APP (`SBSC_MIL_APP`, Santa Cruz Control, **133.700**) is the base's military approach unit. In the package it has **its own area inside the Rio de Janeiro TMA**, west of the city, from **6500 ft to FL245**, and it takes over the Santa Cruz CTR when the Tower is closed.

<figure markdown="span">
  ![Santa Cruz APP area in the Rio de Janeiro TMA, 6500 FT to FL245, west of SBSC](../../../terminais/sbcw-curitiba/img/sbwj-setor-sc.svg){ loading=lazy }
  <figcaption>Santa Cruz APP area (SC) inside the Rio de Janeiro TMA. The rest of the TMA, in grey, belongs to Rio APP.</figcaption>
</figure>

| Airspace | Limits | Class | Coverage (bottom to top) |
| :--- | :--- | :---: | :--- |
| **Santa Cruz CTR** | GND – 2500 FT | <span class="classe-badge classe-c">C</span> | `SBSC_MIL_TWR` → `SBSC_MIL_APP` → `SBWJ_S_APP` → `SBWJ_APP` |
| **Santa Cruz APP area** | 6500 FT – FL245 | <span class="classe-badge classe-a">A</span> <span class="classe-badge classe-c">C</span> | `SBSC_MIL_APP` → `SBWJ_S_APP` → `SBWJ_APP` |

- **Between the CTR and the APP area** (2500 to 6500 ft) are the TMA's Rio 3 and Rio 2 layers, which belong to the Rio APP Visual sector (`SBWJ_V_APP`). An aircraft departing SBSC passes through them before reaching the Santa Cruz APP area.
- **Overlap with Rio APP:** the Santa Cruz APP area sits on top of part of Rio APP sectors T3, T3F and T4F. With `SBSC_MIL_APP` open, the area is theirs; when it is closed, it returns to `SBWJ_S_APP`. See the [Rio APP sectorization](../../../terminais/sbcw-curitiba/SBWJ.en.md#app-sectorization).
- **Coordination:** with both Santa Cruz APP and Rio APP online, agree on the coordination channel and on the split of civil and military traffic when opening (table under [Military operation](#military-operation)).

---

## :material-clipboard-text-outline: Other procedures

### Traffic circuit

- **Sector W (west):** priority for **jet fighters**. Other aircraft by coordination only[^vac].
- **Sector E (east):** propeller, turboprop and other jet aircraft, with a **maximum IAS of 180 kt**[^vac].
- **Minimum altitudes:** peel-off at **1600 ft** for airplanes; **600 ft** for helicopters[^vac].

### VFR entry and exit

- Entry to and exit from the Santa Cruz CTR are through the **COSMO** gate (to the north, linked to REA CHARLIE) and the **RESTINGA** gate (to the south, on the Marambaia sandbank)[^vac]. Corridor details are under [VFR circulation in the Rio TMA](../../../terminais/sbcw-curitiba/SBWJ.en.md#vfr-circulation).
- **Sepetiba Bay:** to cross towards Angra, traffic asks Santa Cruz Tower for clearance at the **CETEX** position; in the opposite direction, before the north side of Ponta Grossa da Marambaia.
- **Crossing the CTR outside the corridors** under VFR is only authorised by Santa Cruz APP or Tower, provided that[^rotaer]:
    - it does not interfere with the SBSC circuit, departures or arrivals;
    - **there is no military operation at SBSC**;
    - it does not enter the Restinga (SBR 309) or Marambaia (SBR 313, SBR 314 and SBR 333) restricted areas;
    - it does not overfly SDMR.
- State aircraft are not subject to these restrictions: the crossing is authorised as long as it does not endanger SBSC operations or enter the restricted areas[^rotaer].
- Overflying **SBR 346 MOEDA** above 500 ft inside the CTR requires Santa Cruz Tower authorisation[^rotaer]. No traffic enters the restricted areas in the CTR (SBR 309, 313, 314, 333, 346 and 377) without Tower or APP clearance.

## :material-sign-direction: Parking Stands

| Apron     | Stands  | Classification             |
| :---: | :---: | :--- |
| **1** | ANY       | Military |

[^loa]: [FABv – VATBRZ Letter of Agreement](../../../../documentos/cartas-acordo-operacional/fabv.en.md), arts. 3, 9, 11 to 17 and Annexes I and II.
[^rotaer]: [ROTAER SBSC](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC).
[^adc]: ADC chart SBSC, AMDT 2409A1 ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
[^vac]: VAC chart SBSC RWY 05/23, AMDT 2612A1 ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
[^sid]: SID charts SBSC ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
