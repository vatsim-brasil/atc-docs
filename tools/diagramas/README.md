# Diagramas de solo dos aeródromos

Scripts que geram os SVGs das páginas de aeródromo do MOP (visão geral com pontos de decolagem, áreas de responsabilidade GND/TWR e fluxos de solo). Cada aeródromo tem a sua pasta:

| Pasta | Saída | Taxiways |
| :--- | :--- | :--- |
| `sbgr/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbgr-*.svg` | GND_DRAW (com `ref`) |
| `sbct/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbct-*.svg` | GND_DRAW (nomes pelo índice da feição) |
| `sbgl/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbgl-*.svg` | OSM (`osm.json`) |
| `sbrf/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbrf-*.svg` | OSM (`osm.json`) |
| `sbsv/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbsv-*.svg` | OSM (`osm.json`) |
| `sbvt/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbvt-*.svg` | OSM (`osm.json`) |
| `sbeg/` | `docs/MOP/aerodromos/sbaz-amazonica/twr/img/sbeg-*.svg` | OSM (`osm.json`) |
| `sbaf/` | `docs/MOP/aerodromos/sbcw-curitiba/afis/img/sbaf-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json` recortado em volta do aeródromo; não há GND_DRAW); TWY D fechada na ADC, desenhada riscada e fora das rotas; pontos de espera a 75 m do eixo |
| `sbbe/` | `docs/MOP/aerodromos/sbaz-amazonica/twr/img/sbbe-*.svg` | OSM (`osm.json`; pátios em `osm_apron.json`) |
| `sbbr/` | `docs/MOP/aerodromos/sbbs-brasilia/twr/img/sbbr-*.svg` | OSM (`osm.json`; pátios em `osm_apron.json`) |
| `sbcf/` | `docs/MOP/aerodromos/sbbs-brasilia/twr/img/sbcf-*.svg` | OSM (`osm.json`; pátios em `osm_apron.json`) |
| `sbkp/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbkp-*.svg` | OSM (`osm.json`; pátios em `osm_apron.json`) |
| `sbsp/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbsp-*.svg` | OSM (`osm.json`) |
| `sbpa/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbpa-*.svg` | OSM (`osm.json`) |
| `sbrj/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbrj-*.svg` | OSM (`osm.json`) |
| `sbfl/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbfl-*.svg` | OSM (`osm.json`) |
| `sbcg/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbcg-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json`; não há GND_DRAW) |
| `sbgo/` | `docs/MOP/aerodromos/sbbs-brasilia/twr/img/sbgo-*.svg` | GND_DRAW (com `ref`; sem `osm.json`) |
| `sbfz/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbfz-*.svg` | GND_DRAW (com `ref` por extenso: ALFA, BRAVO…) |
| `sbmo/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbmo-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json`; não há GND_DRAW) |
| `sbsg/` | `docs/MOP/aerodromos/sbre-recife/twr/img/sbsg-*.svg` | OSM (`osm.json`, pátios em `osm_apron.json`; prédios do GND_DRAW) |
| `sbsl/` | `docs/MOP/aerodromos/sbaz-amazonica/twr/img/sbsl-*.svg` | GND_DRAW (taxiways e prédios; pátios em `osm_apron.json`) |
| `sbnf/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbnf-*.svg` | GND_DRAW (com `ref` A/B; pátios 2 e 3 completados à mão em `gen.py`) |
| `sbfi/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbfi-*.svg` | OSM (`osm.json`); pátios e prédios do GND_DRAW; pátio 3 desenhado a partir da PDC 2 |
| `sbcy/` | `docs/MOP/aerodromos/sbaz-amazonica/twr/img/sbcy-*.svg` | GND_DRAW (com `ref`; `Charlie` vira C); pátios traçados das posições da PDC |
| `sbjr/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbjr-*.svg` | GND_DRAW (`ref` no campo `ref_2`; pistas do polígono `9.PISTA`); contorno do pátio desenhado à mão a partir da PDC |
| `sbme/` | `docs/MOP/aerodromos/sbcw-curitiba/twr/img/sbme-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json`; não há GND_DRAW); trechos sem `ref` entre as pistas mapeados em `REF`; pátio norte completado à mão (posições 1 a 12) a partir da PDC 2 |
| `sbcb/` | `docs/MOP/aerodromos/sbcw-curitiba/afis/img/sbcb-*.svg` | OSM (`osm.json`, `osm_build.json`); o OSM só tem pedaços do pátio 1, então o contorno (`APRON_XY`) foi traçado à mão a partir da ADC e da grama do GND_DRAW; posições de helicóptero do GND_DRAW (`6-HELIPAD`); a ligação entre as ways 9 e 3 é manual |
| `sbcp/` | `docs/MOP/aerodromos/sbcw-curitiba/afis/img/sbcp-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json`; não há GND_DRAW); a A só opera nos primeiros 320 m (AIP AD 2.8): o resto e as ligações com a pista ficam tracejados e fora das rotas; as extremidades da pista entram no grafo porque só a B liga a pista ao pátio |
| `sbfs/` | `docs/MOP/aerodromos/sbcw-curitiba/afis/img/sbfs-*.svg` | OSM (`osm.json`, `osm_apron.json`; não há GND_DRAW nem prédios na OSM); a B e o pátio 2 foram traçados à mão a partir da ADC e da PDC; posições de estacionamento pelas coordenadas da PDC; mapa pequeno (pista de 580 m), com textos e setas reduzidos |
| `sbmi/` | `docs/MOP/aerodromos/sbcw-curitiba/afis/img/sbmi-*.svg` | OSM (`osm.json`, `osm_apron.json`, `osm_build.json`; não há GND_DRAW, ADC nem AD 2); TWY sem nome publicado (ligações oeste, central e leste); cabeceiras deslocadas pelos trechos `displaced_threshold` da OSM; prédios filtrados para os do aeroporto |
| `point-merge/` | `docs/MOP/terminais/sbcw-curitiba/img/point-merge-*.svg` | Diagramas conceituais da TMA (sem geometria real) |
| `tma-setores/` | `docs/MOP/terminais/<fir>/img/<tma>-setor-*.svg` (`--setor T1`) e `<tma>-comb-*.svg` (`--combinado SBXP_S_APP`), para SBXP, SBWJ, SBWE e SBWH | Setores do APP lidos do mapa da própria página (arrays `setores` e `volumes`); ajustes por TMA em `TMAS` (na SBWE, o contorno é a união dos setores) |
| `tma-circulacao/` | `docs/MOP/terminais/<fir>/img/<tma>-circulacao-*.svg` (SBXP e SBWH; a TMA sai do nome da página) | SID e STAR do pacote (`.ese`/`.sct`, passados na linha de comando) e restrições das cartas em `restricoes.py`; configurações de pista em `TMAS` |
| `tma-transferencias/` | `docs/MOP/terminais/<fir>/img/<tma>-transferencias.svg` e `<tma>-diretos-saidas.svg` (`--saidas`), para SBXP e SBWH | Tabela "Pontos e níveis de transferência" da página e coordenadas dos fixos no `.sct` do pacote |

## Fontes

- **GND_DRAW** (pátios, prédios e, em alguns aeródromos, taxiways e pontos de espera): pasta `GND_DRAW/<ICAO>` do repositório **privado** `vatsim-brasil/atcops-desenho-solo`. Não é versionada aqui; `baixar.sh` baixa a versão usada (commit fixo) para `.dados/<ICAO>/`, que está no `.gitignore`.
- **OpenStreetMap**: `osm.json` é um extrato do Overpass (ODbL) guardado junto do script. Os mapas de nomes das taxiways (`REF`) usam a posição de cada *way* nesse extrato, então **não troque o `osm.json`** sem refazer o `REF` (o `debug.py` desenha cada *way* com o índice para ajudar).
- **Pistas**: coordenadas das cabeceiras do AIP AD 2.12, em `base.py`.
- **Rotas, rótulos e balões**: posições escolhidas à mão a partir das cartas ADC/PDC, em `gen.py`/`maps.py`.

## Uso

Precisa de Python 3 (só biblioteca padrão) e do `gh` autenticado com acesso ao repositório privado.

```bash
tools/diagramas/baixar.sh            # todos os aeródromos, ou: baixar.sh SBRF SBSV
python3 -I tools/diagramas/sbrf/gen.py docs/MOP/aerodromos/sbre-recife/twr/img
```

O argumento é a pasta de saída. Os SVGs têm fundo próprio (funcionam nos dois temas) e servem às páginas PT e EN; a legenda fica no `.md`.

Para conferir o resultado em PNG, renderize o SVG com o Chromium headless:

```bash
chrome-headless-shell --no-sandbox --hide-scrollbars --window-size=1000,400 --screenshot=out.png file://$PWD/sbrf-fluxo-18.svg
```

`python3 -I <icao>/debug.py dbg.svg` (todas as pastas menos `sbgr`) gera um mapa de depuração com o índice e o `ref` de cada taxiway.

## Novo aeródromo

1. Copie a pasta do aeródromo mais parecido (pista única: `sbrf`; duas pistas: `sbsv` ou `sbvt`).
2. Em `base.py`, troque o ARP e as cabeceiras (AIP AD 2.12) e a rotação da projeção.
3. Baixe o `GND_DRAW/<ICAO>` e, se as taxiways não tiverem `ref`, um extrato do Overpass com `aeroway=taxiway|runway` na área do aeródromo (o Overpass exige cabeçalho `User-Agent`).
4. Use o `debug.py` para preencher o `REF`, depois ajuste rótulos, rotas e balões em `gen.py`/`maps.py`.
