# Mapas de SBAF (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
RW = '08/26'
L = math.dist(*RWY[RW])

# rótulos das TWY, posicionados à mão a partir da ADC
LABELS += [('A', (860, 130)), ('B', (-90, 150)), ('C', (-460, 150)), ('D', (-930, 200))]

AP_BASE = node_on(None, (780, 330))    # taxilane do pátio Base, em frente aos hangares
A_PAT = node_on('A', (740, 300))       # ponta da A no pátio Base
A_RWY = node_on('A', (919, -66))       # A no eixo da pista (~85 m da cabeceira 26)
B_RWY = node_on('B', (-179, -66))      # B no eixo (~815 m da cabeceira 08)
C_RWY = node_on('C', (-507, -66))      # C no eixo (~490 m da cabeceira 08)
B_PAT = node_on('B', (-113, 487))
C_PAT = node_on('C', (-508, 331))
T08 = rwy_node(RW, 0)
T26 = rwy_node(RW, L)


def on_rwy(t0, t1, off=0):
    """Trecho sobre a pista, de t0 a t1 (m a partir da cabeceira 08), deslocado de off para o lado sul."""
    a, b = rwy_pt(RW, t0), rwy_pt(RW, t1)
    return [(a[0], a[1] + off), (b[0], b[1] + off)]


# ======================================================== 1. visão geral
s = svg_open('SBAF: visão geral, pátios e pontos de decolagem')
base_layers(s)
pts = [
    (thr('08'), (-760, -400), ['08 · cabeceira', 'TORA 2001 m']),
    (thr('26'), (700, -400), ['26 · cabeceira (pela A)', 'TORA 2001 m']),
]
for n, c, ls in pts:
    leader(s, n, (c[0], c[1] + 40), PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="22" fill="{PAL["tora"]}" stroke="#fff" stroke-width="5"/>')
    callout(s, cx, cy, ls, PAL['tora'])
callout(s, -330, -400, ['TWY D fechada'], PAL['hold'])
leader(s, (-986, 180), (-330, -340), PAL['hold'])
frame(s)
save('sbaf-visao-geral.svg', s)


# ======================================================== 2. responsabilidade
def strip(name, half, e=60):
    a, b = RWY[name]
    (ux, uy), L_ = unit(a, b)
    nx, ny = -uy, ux
    p = [(a[0] - ux * e + nx * half, a[1] - uy * e + ny * half), (b[0] + ux * e + nx * half, b[1] + uy * e + ny * half),
         (b[0] + ux * e - nx * half, b[1] + uy * e - ny * half), (a[0] - ux * e - nx * half, a[1] - uy * e - ny * half)]
    return pl(p) + ' Z'


STRIPS = strip(RW, 75)
s = svg_open('SBAF: áreas de responsabilidade do Solo e da Rádio')
s.append(f'<rect x="{X0:.0f}" y="{Y0:.0f}" width="{X1-X0:.0f}" height="{Y1-Y0:.0f}" rx="50" fill="{PAL["gnd"]}" opacity="0.12"/>')
s.append(f'<path d="{STRIPS}" fill="{PAL["twr"]}" opacity="0.28"/>')
base_layers(s, labels=False)
s.append(f'<path d="{STRIPS}" fill="none" stroke="{PAL["twr"]}" stroke-width="7" stroke-dasharray="30 18"/>')
twy_labels(s)
apron_labels(s)
callout(s, 0, -400, ['RÁDIO (AFIS)', 'pista 08/26 e TWY até o ponto de espera'], PAL['twr'])
callout(s, 280, 70, ['GND', 'pátios Base, Parque e Musal', 'e TWY A, B e C até o ponto de espera'], PAL['gnd'])
frame(s)
save('sbaf-responsabilidade.svg', s)

# ======================================================== 3/4. fluxos


def flow_map(fname, title, deps, arrs, alts=(), notes=()):
    s = svg_open(title)
    base_layers(s, labels=False)
    for pts in alts:
        flow(s, [(x + 8, y - 8) for x, y in pts], 'alt', dashed=True, width=12)
    for pts in deps:
        flow(s, pts, 'dep', width=18)
    for pts in arrs:
        flow(s, pts, 'arr', width=13)
    twy_labels(s)
    apron_labels(s)
    for (x, y), ls, col, anchor in notes:
        if anchor:
            leader(s, anchor, (x, y), PAL[col])
        callout(s, x, y, ls, PAL[col])
    frame(s)
    save(fname, s)


# --- pista 08: sai pela A e recua a pista inteira; pousa e livra pela A no fim
dep08 = chain(AP_BASE, TW(None, 'A'), A_RWY) + on_rwy(L - 85, 30, off=18) + [rwy_pt(RW, 0)]
arr08 = [rwy_pt(RW, 350), rwy_pt(RW, L - 85)] + chain(A_RWY, TW('A', None), AP_BASE)
alt08 = [rwy_pt(RW, 300), rwy_pt(RW, 490)] + chain(C_RWY, TW('C'), C_PAT)
flow_map('sbaf-fluxo-08.svg', 'SBAF: fluxo de solo, pista 08',
         [dep08], [arr08], [alt08],
         [((-650, -400), ['Decolagem 08: A e recuo', 'pela pista até a cabeceira'], 'dep', rwy_pt(RW, 200)),
          ((620, -400), ['Pouso 08: rolam até o fim', 'e livram pela A (pátio Base)'], 'arr', A_RWY),
          ((-30, -400), ['Pátios Musal e Parque:', 'livram pela C ou B'], 'alt', C_RWY)])

# --- pista 26: sai pela A junto à cabeceira; pousa, recua e livra pela A
dep26 = chain(AP_BASE, TW(None, 'A'), A_RWY) + [rwy_pt(RW, L - 10)]
arr26 = [rwy_pt(RW, L - 350), rwy_pt(RW, 700)] + on_rwy(700, L - 120, off=18) + chain(A_RWY, TW('A', None), AP_BASE)
alt26 = [rwy_pt(RW, L - 300), rwy_pt(RW, 815)] + chain(B_RWY, TW('B'), B_PAT)
flow_map('sbaf-fluxo-26.svg', 'SBAF: fluxo de solo, pista 26',
         [dep26], [arr26], [alt26],
         [((700, -400), ['Decolagem 26: A até', 'a cabeceira (curto recuo)'], 'dep', A_RWY),
          ((-650, -400), ['Pouso 26: desaceleram, fazem', 'o 180 e recuam até a A'], 'arr', rwy_pt(RW, 700)),
          ((60, -400), ['Pátios Parque e Musal:', 'livram pela B ou C'], 'alt', B_RWY)])
