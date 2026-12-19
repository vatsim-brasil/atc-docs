# Mapas de SBFS (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
RW = '15/33'
L = math.dist(*RWY[RW])          # pista (580 m), medida a partir da cabeceira 15
TA = rwy_dist(RW, (4, -50))[1]    # eixo da A na pista (~280 m da cabeceira 15)
TB = rwy_dist(RW, (-245, -50))[1]  # eixo da B na pista (~30 m da cabeceira 15)

# rótulos das TWY, posicionados à mão a partir da ADC
LABELS += [('A', (24, -45)), ('B', (-262, -45))]

A_RWY = rwy_node(RW, TA)
B_RWY = rwy_node(RW, TB)
A_PAT = node_on('A', (5, -85))
B_PAT = node_on('B', (-228, -80))
PAT1 = [(100, -135)]                # pátio 1, entre as fileiras G e M
PAT2 = [(-130, -122)]               # pátio 2, atrás da fileira 1-8


def on_rwy(t0, t1, off=0):
    """Trecho sobre a pista, de t0 a t1 (m a partir da cabeceira 15), deslocado de off (negativo = nordeste)."""
    a, b = rwy_pt(RW, t0), rwy_pt(RW, t1)
    return [(a[0], a[1] + off), (b[0], b[1] + off)]


def giro(t, off, leste=True):
    """Meia-volta numa extremidade: do eixo para o lado off, contornando pelo leste (33) ou oeste (15)."""
    p = rwy_pt(RW, t)
    r = abs(off) / 2
    cy = p[1] + off / 2
    sg = 1 if leste else -1
    angs = range(-90, 91, 30) if off > 0 else range(90, -91, -30)
    return [(p[0] + sg * r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angs]


# ======================================================== 1. visão geral
s = svg_open('SBFS: visão geral, pátios, posições e pontos de decolagem')
base_layers(s)
pts = [
    (rwy_pt(RW, TA), (-60, 120), ['Ponto de decolagem na A', '~280 m para cada lado']),
    (rwy_pt(RW, 15), (-200, 200), ['15 · cabeceira (recuo)', 'TORA 580 m']),
    (rwy_pt(RW, L - 15), (190, 200), ['33 · cabeceira (recuo)', 'TORA 580 m']),
]
for n, c, ls in pts:
    leader(s, n, c, PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="9" fill="{PAL["tora"]}" stroke="#fff" stroke-width="3"/>')
    callout(s, cx, cy, ls, PAL['tora'])
leader(s, (40, -5), (200, 70), PAL['rmp'])
callout(s, 230, 70, ['Heliponto (H) na pista'], PAL['rmp'])
frame(s)
save('sbfs-visao-geral.svg', s)


# ======================================================== 2/3. fluxos
def flow_map(fname, title, deps, arrs, alts=(), notes=()):
    s = svg_open(title)
    base_layers(s, labels=False, stands=False)
    for pts in alts:
        flow(s, pts, 'alt', dashed=True, width=5)
    for pts in deps:
        flow(s, pts, 'dep', width=8)
    for pts in arrs:
        flow(s, pts, 'arr', width=6)
    twy_labels(s)
    apron_labels(s)
    for (x, y), ls, col, anchor in notes:
        if anchor:
            leader(s, anchor, (x, y), PAL[col])
        callout(s, x, y, ls, PAL[col])
    frame(s)
    save(fname, s)


OFF = 14
ida1 = PAT1 + [(5, -135)] + chain(A_PAT, TW('A'), A_RWY)
volta1 = [(x + 10, y) for x, y in chain(A_RWY, TW('A'), A_PAT)] + [(15, -125)] + [(100, -125)]  # ao lado da ida, para as duas aparecerem

# --- pista 15: decola da A para sudeste; pousa e livra pela A
dep15 = ida1 + [rwy_pt(RW, TA + 200)]
arr15 = [rwy_pt(RW, 40), rwy_pt(RW, TA)] + volta1
alt15 = [rwy_pt(RW, TA + 20), rwy_pt(RW, L - 25)] + giro(L - 25, -OFF) + on_rwy(L - 25, TA + 20, off=-OFF)
flow_map('sbfs-fluxo-15.svg', 'SBFS: fluxo de solo, pista 15',
         [dep15], [arr15], [alt15],
         [((60, 90), ['Decolagem 15: pela A,', 'da interseção (~300 m)'], 'dep', rwy_pt(RW, TA + 120)),
          ((-160, 90), ['Pouso 15: livra pela A', '(~280 m da cabeceira)'], 'arr', rwy_pt(RW, 120)),
          ((250, 160), ['Passou da A: gira na área', 'da 33 e recua até a A'], 'alt', rwy_pt(RW, L - 30))])

# --- pista 33: decola da A para noroeste; pousa e livra pela A ou segue até a B (pátio 2)
dep33 = ida1 + [rwy_pt(RW, TA - 200)]
arr33 = [rwy_pt(RW, L - 40), rwy_pt(RW, TA)] + volta1
alt33 = [rwy_pt(RW, TA - 20), rwy_pt(RW, TB)] + chain(B_RWY, TW('B'), B_PAT) + PAT2
flow_map('sbfs-fluxo-33.svg', 'SBFS: fluxo de solo, pista 33',
         [dep33], [arr33], [alt33],
         [((-100, 90), ['Decolagem 33: pela A,', 'da interseção (~280 m)'], 'dep', rwy_pt(RW, TA - 120)),
          ((170, 90), ['Pouso 33: livra pela A', '(~300 m da cabeceira)'], 'arr', rwy_pt(RW, L - 120)),
          ((-290, 190), ['Para o pátio 2: segue', 'até a B'], 'alt', rwy_pt(RW, TB + 20))])
