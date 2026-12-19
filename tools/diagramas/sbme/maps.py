# Mapas de SBME (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
AV, HE = '05/23', '06/24'  # aviões / helicópteros

# rótulos: um por TWY, entre as duas pistas ou entre a 06/24 e o pátio
LABELS += [('A', (-392, 112)), ('B', (82, 140)), ('D', (490, 176)),
           ('A', (-392, 30)), ('B', (82, 48)), ('D', (490, 62))]

LA = math.dist(*RWY[AV])
LH = math.dist(*RWY[HE])
APC = node_on(None, (-30, 178))    # pátio central sul (terminal), na linha amarela
APN = node_on(None, (560, 238))    # pátio norte (helicópteros)
T05, T23 = key(thr('05')), key(thr('23'))
T06, T24 = key(thr('06')), key(thr('24'))
A_AV = rwy_node(AV, 310)
B_AV = rwy_node(AV, 785)
D_AV = rwy_node(AV, 1190)


def on_rwy(pts, side):
    """Desloca para o lado um trecho sobre a pista (recuo), para não cobrir o eixo."""
    return [(x, y + side) for x, y in pts]


# ======================================================== 1. visão geral
s = svg_open('SBME: visão geral, pátios e pontos de decolagem')
base_layers(s)
for x, y, t in ((thr('06')[0] - 20, 35, 'HS1'), (59, 40, 'HS2'), (466, 55, 'HS3')):
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{70 if t == "HS1" else 34}" fill="{PAL["hold"]}" opacity="0.22"/>')
    s.append(f'<text x="{x - (100 if t == "HS1" else 62):.0f}" y="{y + 8:.0f}" font-size="22" font-weight="700" '
             f'fill="{PAL["hold"]}" text-anchor="middle">{t}</text>')
pts = [
    (thr('05'), (-620, -200), ['05 · cabeceira', 'TORA 1410 m']),
    (thr('23'), (560, -200), ['23 · cabeceira', 'TORA 1410 m']),
    (thr('06'), (-700, 220), ['06 · cabeceira', 'TORA 899 m']),
    (thr('24'), (300, -120), ['24 · cabeceira', 'TORA 899 m']),
]
for n, (cx, cy), ls in pts:
    leader(s, n, (cx, cy), PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="16" fill="{PAL["tora"]}" stroke="#fff" stroke-width="5"/>')
    callout(s, cx, cy, ls, PAL['tora'], size=20)
frame(s)
save('sbme-visao-geral.svg', s)


# ======================================================== 2/3. fluxos
def flow_map(fname, title, deps, arrs, alts=(), helis=(), notes=()):
    s = svg_open(title)
    base_layers(s, labels=False)
    for pts in helis:
        flow(s, [(x - 6, y + 6) for x, y in pts], 'rmp', dashed=True, width=9)
    for pts in alts:
        flow(s, [(x + 6, y + 6) for x, y in pts], 'alt', dashed=True, width=9)
    for pts in deps:
        flow(s, pts, 'dep', width=13)
    for pts in arrs:
        flow(s, pts, 'arr', width=10)
    twy_labels(s)
    apron_labels(s)
    for (x, y), ls, col, anchor in notes:
        if anchor:
            leader(s, anchor, (x, y), PAL[col])
        callout(s, x, y, ls, PAL[col], size=20)
    frame(s)
    save(fname, s)


APS = node_on(None, (-250, 170))   # pátio sul, na linha amarela

# --- pistas 05 e 06
dep05 = chain(APC, TW('B'), B_AV) + on_rwy(chain(B_AV, TW('RWY' + AV), T05)[1:], -10)
arr05 = [rwy_pt(AV, 420)] + chain(B_AV, TW('B'), APC)
alt05 = chain(APS, TW('A'), A_AV) + on_rwy(chain(A_AV, TW('RWY' + AV), T05)[1:], 10)
heli06 = [rwy_pt(HE, 350)] + chain(T24, TW('D', 'RWY' + HE), APN)
flow_map('sbme-fluxo-05.svg', 'SBME: fluxo de solo, pistas 05 e 06',
         [dep05], [arr05], [alt05], [heli06],
         [((-560, -200), ['Decolagem 05: B, cruzando a 06/24,', 'e recuo de ~785 m até a cabeceira'], 'dep', rwy_pt(AV, 150)),
          ((230, -200), ['Pouso 05: livram pela B', 'e cruzam a 06/24'], 'arr', B_AV),
          ((-560, 365), ['Até 24 m de envergadura:', 'A e recuo de ~310 m'], 'alt', (-330, 175)),
          ((560, 365), ['Helicópteros na 06: decolam pela A;', 'no pouso, livram pela D'], 'rmp', (600, 250))])

# --- pistas 23 e 24
dep23 = chain(APC, TW('B'), B_AV) + on_rwy(chain(B_AV, TW('RWY' + AV), T23)[1:], -10)
arr23 = [rwy_pt(AV, LA - 420)] + chain(B_AV, TW('B'), APC)
alt23 = chain(APC, TW('D'), D_AV) + on_rwy(chain(D_AV, TW('RWY' + AV), T23)[1:], 10)
heli24 = chain(APN, TW('D', 'RWY' + HE), T24)
heliarr24 = [rwy_pt(HE, LH - 200)] + chain(rwy_node(HE, LH - 415), TW('B'), APN)
flow_map('sbme-fluxo-23.svg', 'SBME: fluxo de solo, pistas 23 e 24',
         [dep23], [arr23], [alt23], [heli24, heliarr24],
         [((560, -200), ['Decolagem 23: B, cruzando a 06/24,', 'e recuo de ~620 m até a cabeceira'], 'dep', rwy_pt(AV, LA - 100)),
          ((-300, -200), ['Pouso 23: livram pela B', 'e cruzam a 06/24'], 'arr', B_AV),
          ((130, 385), ['Até 21 m de envergadura:', 'D e recuo de ~215 m'], 'alt', (250, 192)),
          ((560, 365), ['Helicópteros na 24: decolam pela D;', 'no pouso, livram pela B'], 'rmp', (600, 250))])
