---
  title: SBSC - Santa Cruz
  tags:
    - Aeródromo
    - Controlado
    - SBCW
---

--8<-- "includes/abreviacoes.md"

## :material-information-outline: Dados Gerais

|                              | Informações                                   |
|------------------------------|-----------------------------------------------|
| **Nome do aeródromo**        | Rio de Janeiro / Santa Cruz – Campo Nero Moura (Base Aérea de Santa Cruz) |
| **Tipo de Operação**         | Militar, VFR e IFR[^rotaer]                   |
| **Altitude de transição**    | 7000 pés[^sid]                                |
| **Elevação**                 | 10 pés (3 m)                                  |
| **Espaço aéreo**             | CTR Santa Cruz, GND/2500 pés, classe C, sob a TMA Rio; área própria do APP Santa Cruz de 6500 pés ao FL245 |
| **Acordo operacional**       | [Base militar da LOA FABv – VATBRZ](#operacao-militar) (ALA 12) |
| **Aceita A380?** | :material-close:{ style="color:#d63d3d" } |

## :material-monitor-dashboard: Informações Úteis

=== ":material-monitor-dashboard: Painel"
    Selecione uma das ferramentas nas abas acima (Cartas, Meteorologia ou Tráfego) para acessar as informações do aeródromo.

=== ":material-file-document: Cartas Aeronáuticas"
    <iframe class="chart-iframe" src="https://api.chartfox.org/v2/interfaces/airport/SBSC?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJhdWQiOiI5YjAzYTg5Yi0yZTY1LTQ1MzAtOTRhMi1iNTE1OWU1NzE3M2EiLCJqdGkiOiI4MDgyNjZhYWZhZDg1ZDJmNzZmODMwOTM0MTI1YTU3M2UyMjExMDU2MDI4ODJhNGQwMDdjMmNlNDRmNDRiNDcxOTVhNzYyMzg0YTFjYTc5MiIsImlhdCI6MTc4MjY4Mjk4OS40MjEzODIsIm5iZiI6MTc4MjY4Mjk4OS40MjEzODcsImV4cCI6MjQxMzgzNDk4OS40MTQ2MzgsInN1YiI6ImNhOWU2ODJmLTk3MmUtNDQwMC1hZTk0LTIwMTNjNTI1MWQ5NiIsInNjb3BlcyI6WyJpbnRlcmZhY2U6YWlycG9ydENoYXJ0cyJdfQ.fpe9LYMNVLeGlOP91pNic8qD0vluZyJdKIuQVnSwLBrGKxf8WtLWXN37D51AuR1qKMIghQDJ2rhf3NYiuYF9DeSTU84vjEjL8rlyMcRrsa8KJxRxlmGxQ5HWwMgFTLbEN61_ocfha66bXnHW-6dfhsJ0iC86PxAnYhFdggo2eUeExWQ_oZF2cTMg2x6xIm37cBcYL9LZN8T43NAu0wlN3qjyJUIUmPU1KD96FgohPJIn8AqI-h8CoCISnOfOITqhK4EgOIIV9viiXcBqv1CzSpYypOJcFFf2XQTDvfK93XnUBJPTo-Y_meB8XqFYfkwdQXgs6O-JCef9pojnNKRNGtgnVuiOXvI2RD7IAPPEJxv8yZ7W1BIciyMGHbHV8ZF959M4XL6n2oKD-vsE-tJe3JBsbP6MPc14gCmPw_zQ-nCK3kGS0rhoZHPcmRl0Gb-OYgn9HWybnI9m4-BOOoqtWkaqQt1nwhIFVTcwaBXy1jndU3I-0uyyBY88_GQQBSZ85sOgSmDVJOkHOrnDV6nxrLYRtUQigNfJ-m7IFfOQoRjFmtoHcswhjfrrHEI1laNSsZg6I_9eO-S6ccyxSS5QJtEaOM-wOlM6rDsswny2Q5QxCAL9VlZT3YMzz5ZCpprK_YpNmQoT-iGAdI0w2CJssDAGGreggc5t8XpwpdSUsfo"></iframe>

=== ":material-weather-partly-cloudy: Meteorologia"
    <div id="metar-taf-container" data-airport="SBSC" class="weather-card-container">
        <div class="weather-card metar" id="metar-content">
            Carregando o METAR<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
        <div class="weather-card taf" id="taf-content">
            Carregando o TAF<span class="loading-dots"><span>.</span><span>.</span><span>.</span></span>
        </div>
    </div>

=== ":material-radar: Tráfego VATSIM"
    [:material-radar: Tráfego](https://vatsim-radar.com/?airport=SBSC){ .md-button .btn-vatsim-custom target="_blank" style="flex: 1; min-width: 150px; text-align: center; margin: 0; display: inline-flex; align-items: center; justify-content: center; gap: 8px;align:center;" }

## :material-shield-airplane: Operação militar

!!! warning "Base militar: posições só para controladores da FABv"
    SBSC é a **Base Aérea de Santa Cruz (ALA 12)**, uma das bases militares da [Carta de Acordo Operacional FABv – VATBRZ](../../../../documentos/cartas-acordo-operacional/fabv.pt.md)[^loa]. Todas as posições de SBSC no pacote são militares (`SBSC_MIL_*`) e só podem ser usadas por **controlador militar homologado pela FABv**, listado no Quadro de ATC Militar do site da FABv. O controlador civil da VATSIM Brasil **não abre** essas posições.

O que a carta define para a base[^loa]:

| Quem está conectado em SBSC | Como fica o controle |
| :--- | :--- |
| :material-account: **Ninguém da FABv** | A CTR e a área do APP Santa Cruz ficam com o APP Rio (`SBWJ_S_APP`, depois `SBWJ_APP`) e, sem ele, com o ACC Curitiba. O piloto militar fala com o controle civil on-line ou, sem ninguém, coordena na UNICOM. |
| :material-account-tie: **Só o controlador militar** | Ele assume também o **tráfego civil** em SBSC, para evitar conflito com o tráfego militar. |
| :material-account-multiple: **Controlador militar e APP Rio** | O espaço aéreo é dividido entre civil e militar: cada um controla o seu tráfego. Os dois abrem um **canal de coordenação** logo na abertura. |

- **Voo militar** é só o de membro da FABv ou de outra organização homologada pela VSO. Quem não é membro e usa um callsign de força aérea (`FAB1234`, por exemplo) faz **voo civil** e segue as regras civis da VATSIM.
- **Ratings:** S2 abre `SBSC_MIL_DEL`, `SBSC_MIL_GND` e `SBSC_MIL_TWR`; S3 abre também o `SBSC_MIL_APP`. Aluno do curso de controlador militar só conecta com um instrutor da FABv.
- **Restrição ou fechamento:** a FABv pode restringir ou fechar o espaço aéreo de SBSC para uma operação, avisando as FIRs e a VATBRZ com **1 semana** de antecedência e com NOTAM. Durante a operação, o tráfego civil é desviado da área, inclusive pousos e decolagens.

## :material-routes: Pistas

### Pista única

SBSC tem **uma pista**, a **05/23** (2739 × 45 m, asfalto), com PAPI nas duas cabeceiras[^adc].

- **Preferencial: 23**[^rotaer].
- Há **barreiras de retenção** (cabo de arrasto) entre as zonas de parada e as cabeceiras das duas pistas: pouso com cautela[^rotaer].

### Dados das pistas

| Pista | Dimensões | TORA | ASDA | LDA | Aproximações (IAC) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **05** | 2739 × 45 m | 2739 m | 3090 m | 2739 m | RNP Y, VOR U, VOR Z, NAV APV, PAR S, PAR X |
| **23** | 2739 × 45 m | 2739 m | 3089 m | 2739 m | RNP Z, VOR T, NAV APV, PAR T, PAR W |

- As **PAR** são aproximações radar de precisão: o controlador guia a aeronave até a pista pela voz. Na rede, só com um controlador militar que preste o serviço[^loa].
- **Saídas IFR (SID):** OMNI (05 e 23), RNAV SINCE 1A (05), RNAV UGSUK 1A (23) e RNAV UTNOP 1A (05 e 23)[^sid].

---

## :material-headset: Órgãos ATC

| Código | Abrev. | Indicativo de Chamada | Frequência | Observações |
| :--- | :---: | :--- | :---: | :--- |
| **SBSC_MIL_DEL** | `DSC` | Tráfego Santa Cruz | **132.200** | Só controlador da FABv |
| **SBSC_MIL_GND** | `GSC` | Solo Santa Cruz | **121.800** | Só controlador da FABv |
| **SBSC_MIL_TWR** | `TSC` | Torre Santa Cruz | **118.800** | Só controlador da FABv; CTR Santa Cruz |
| **SBSC_MIL_APP** | `ASC` | Controle Santa Cruz | **133.700** | Só controlador da FABv; ver [APP Santa Cruz](#app-santa-cruz) |

---

## :material-radar: APP Santa Cruz

O APP Santa Cruz (`SBSC_MIL_APP`, Controle Santa Cruz, **133.700**) é a aproximação militar da base. No pacote, ele tem **área própria dentro da TMA Rio de Janeiro**, a oeste da cidade, de **6500 pés ao FL245**, e assume a CTR Santa Cruz quando a Torre está fechada.

<figure markdown="span">
  ![Área do APP Santa Cruz na TMA Rio de Janeiro, de 6500 FT ao FL245, a oeste de SBSC](../../../terminais/sbcw-curitiba/img/sbwj-setor-sc.svg){ loading=lazy }
  <figcaption>Área do APP Santa Cruz (SC) dentro da TMA Rio de Janeiro. O resto da TMA, em cinza, é do APP Rio.</figcaption>
</figure>

| Espaço aéreo | Limites | Classe | Cobertura (de baixo para cima) |
| :--- | :--- | :---: | :--- |
| **CTR Santa Cruz** | GND – 2500 FT | <span class="classe-badge classe-c">C</span> | `SBSC_MIL_TWR` → `SBSC_MIL_APP` → `SBWJ_S_APP` → `SBWJ_APP` |
| **Área do APP Santa Cruz** | 6500 FT – FL245 | <span class="classe-badge classe-a">A</span> <span class="classe-badge classe-c">C</span> | `SBSC_MIL_APP` → `SBWJ_S_APP` → `SBWJ_APP` |

- **Entre a CTR e a área do APP** (2500 a 6500 pés) ficam as camadas Rio 3 e Rio 2 da TMA, do Setor Visual do APP Rio (`SBWJ_V_APP`). A aeronave que sai de SBSC passa por elas até chegar à área do APP Santa Cruz.
- **Sobreposição com o APP Rio:** a área do APP Santa Cruz fica por cima de parte dos setores T3, T3F e T4F do APP Rio. Com o `SBSC_MIL_APP` aberto, a área é dele; fechado, volta para o `SBWJ_S_APP`. Veja a [setorização do APP Rio](../../../terminais/sbcw-curitiba/SBWJ.pt.md#setorizacao-do-app).
- **Coordenação:** com o APP Santa Cruz e o APP Rio on-line, combine na abertura o canal de coordenação e a divisão do tráfego civil e militar (quadro em [Operação militar](#operacao-militar)).

---

## :material-clipboard-text-outline: Outros procedimentos

### Circuito de tráfego

- **Setor W (oeste):** prioridade para **caças a jato**. Outras aeronaves só com coordenação[^vac].
- **Setor E (leste):** aeronaves a hélice, turbo-hélice e os demais jatos, com **IAS máxima de 180 kt**[^vac].
- **Altitudes mínimas:** peel-off a **1600 pés** para aviões; **600 pés** para helicópteros[^vac].

### Entradas e saídas VFR

- A entrada e a saída da CTR Santa Cruz são pelos portões **COSMO** (ao norte, ligado à REA CHARLIE) e **RESTINGA** (ao sul, na Restinga da Marambaia)[^vac]. Detalhes dos corredores na [circulação VFR da TMA Rio](../../../terminais/sbcw-curitiba/SBWJ.pt.md#circulacao-vfr).
- **Baía de Sepetiba:** para cruzar rumo a Angra, o tráfego pede autorização à Torre Santa Cruz na posição **CETEX**; no sentido contrário, antes do setor norte da Ponta Grossa da Marambaia.
- **Cruzamento da CTR fora dos corredores**, em voo visual, só com autorização do APP ou da Torre Santa Cruz e desde que[^rotaer]:
    - não interfira no circuito, nas saídas e nas chegadas de SBSC;
    - **não haja operação militar em SBSC**;
    - não entre nas áreas restritas da Restinga (SBR 309) e da Marambaia (SBR 313, SBR 314 e SBR 333);
    - não sobrevoe SDMR.
- Aeronave de Estado não segue essas restrições: o cruzamento é autorizado desde que não ponha em risco as operações de SBSC nem entre nas áreas restritas[^rotaer].
- Sobrevoo da **SBR 346 MOEDA** acima de 500 pés, dentro da CTR, só com autorização da Torre Santa Cruz[^rotaer]. Nenhum tráfego entra nas áreas restritas da CTR (SBR 309, 313, 314, 333, 346 e 377) sem autorização da Torre ou do APP.

## :material-sign-direction: Posições de Parada

| Pátio     | Posições  | Classificação             |
| :---: | :---: | :--- |
| **1** | ANY       | Militar |

[^loa]: [Carta de Acordo Operacional FABv – VATBRZ](../../../../documentos/cartas-acordo-operacional/fabv.pt.md), arts. 3º, 9º, 11 a 17 e Anexos I e II.
[^rotaer]: [ROTAER SBSC](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC).
[^adc]: Carta ADC SBSC, AMDT 2409A1 ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
[^vac]: Carta VAC SBSC RWY 05/23, AMDT 2612A1 ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
[^sid]: Cartas SID SBSC ([AISWEB](https://aisweb.decea.mil.br/?i=aerodromos&codigo=SBSC)).
