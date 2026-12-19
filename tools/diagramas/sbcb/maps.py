# Mapas de SBCB (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
RW = '10/28'
L = math.dist(*RWY[RW])          # pista física (2550 m), medida a partir da extremidade oeste
T10 = rwy_dist(RW, thr('10'))[1]  # cabeceira 10 deslocada (~90 m)
T28 = rwy_dist(RW, thr('28'))[1]  # cabeceira 28 deslocada (~L - 90 m)
TB = rwy_dist(RW, (-910, 57))[1]  # eixo da B na pista

# rótulos das TWY, posicionados à mão a partir da ADC
LABELS += [('A', (-1350, 190)), ('B', (-870, 170))]

AP = node_on('A', (-1050, 262))     # taxilane do pátio 1 (a OSM chama de A o trecho ao longo do pátio)
A_RWY = rwy_node(RW, 15)            # A no início da pista 10
B_RWY = rwy_node(RW, TB)            # B no eixo (~325 m da cabeceira 10)
B_PAT = node_on('B', (-905, 240))   # B na borda do pátio


def on_rwy(t0, t1, off=0):
    """Trecho sobre a pista, de t0 a t1 (m a partir da extremidade oeste), deslocado de off para o lado sul."""
    a, b = rwy_pt(RW, t0), rwy_pt(RW, t1)
    return [(a[0], a[1] + off), (b[0], b[1] + off)]


def giro(t, off, r=None):
    """Meia-volta no fim leste da pista: do eixo (off 0) para o lado sul (off), contornando pelo leste."""
    p = rwy_pt(RW, t)
    r = r or off / 2
    cy = p[1] + off / 2
    return [(p[0] + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-90, 91, 30)]


# ======================================================== 1. visão geral
s = svg_open('SBCB: visão geral, pátio e pontos de decolagem')
base_layers(s)
pts = [
    (rwy_pt(RW, 15), (-1000, -360), ['10 · início da pista (pela A)', 'TORA 2460 m']),
    (rwy_pt(RW, L - 15), (900, -360), ['28 · fim leste (recuo e giro)', 'TORA 2460 m']),
]
for n, c, ls in pts:
    leader(s, n, (c[0], c[1] + 40), PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="22" fill="{PAL["tora"]}" stroke="#fff" stroke-width="5"/>')
    callout(s, cx, cy, ls, PAL['tora'])
callout(s, 0, -360, ['Cabeceiras deslocadas 90 m', 'últimos 90 m: sem pouso nem decolagem'], PAL['muted'])
leader(s, (thr('28')[0], 40), (300, -250), PAL['muted'])
leader(s, (thr('10')[0], 40), (-300, -250), PAL['muted'])
callout(s, -500, 420, ['Helicópteros'], PAL['rmp'])
leader(s, (-760, 306), (-560, 420), PAL['rmp'])
frame(s)
save('sbcb-visao-geral.svg', s)


# ======================================================== 2/3. fluxos
def flow_map(fname, title, deps, arrs, alts=(), notes=()):
    s = svg_open(title)
    base_layers(s, labels=False)
    for pts in alts:
        flow(s, pts, 'alt', dashed=True, width=12)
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


# --- pista 10: sai pela A e alinha no início da pista; pousa, gira no fim leste e recua até a B
dep10 = chain(AP, TW('A'), A_RWY) + [rwy_pt(RW, 260)]
arr10 = [rwy_pt(RW, 500), rwy_pt(RW, L - 40)] + giro(L - 40, 30) + on_rwy(L - 40, TB + 40, off=30) + \
    chain(B_RWY, TW('B'), B_PAT, TW('A'), AP)
alt10 = [rwy_pt(RW, 600), rwy_pt(RW, 1500)] + [(x, 2 * rwy_pt(RW, 0)[1] - y) for x, y in giro(1500, 30)] + \
    on_rwy(1500, TB + 60, off=-30)
flow_map('sbcb-fluxo-10.svg', 'SBCB: fluxo de solo, pista 10',
         [dep10], [arr10], [alt10],
         [((-1000, -360), ['Decolagem 10: pela A,', 'direto ao início da pista'], 'dep', rwy_pt(RW, 120)),
          ((900, -360), ['Pouso 10: gira na área do fim', 'e recua até a B (~2,2 km)'], 'arr', rwy_pt(RW, L - 30)),
          ((0, -360), ['Leves: podem fazer o 180', 'antes, e recuam até a B'], 'alt', rwy_pt(RW, 1500))])

# --- pista 28: sai pela B, recua até o fim leste e gira; pousa e livra pela B
dep28 = chain(AP, TW('A'), B_PAT, TW('B'), B_RWY) + on_rwy(TB, L - 40, off=30) + \
    giro(L - 40, 30)[::-1] + [rwy_pt(RW, L - 300)]
arr28 = [rwy_pt(RW, L - 500), rwy_pt(RW, TB)] + chain(B_RWY, TW('B'), B_PAT, TW('A'), AP)
alt28 = [rwy_pt(RW, TB - 30), rwy_pt(RW, 15)] + chain(A_RWY, TW('A'), AP)
flow_map('sbcb-fluxo-28.svg', 'SBCB: fluxo de solo, pista 28',
         [dep28], [arr28], [alt28],
         [((900, -360), ['Decolagem 28: B e recuo pela', 'pista até o fim leste (~2,2 km)'], 'dep', rwy_pt(RW, L - 30)),
          ((0, -360), ['Pouso 28: livram pela B', '(~2040 m da cabeceira)'], 'arr', rwy_pt(RW, TB + 200)),
          ((-1000, -360), ['Passou da B: segue até', 'o fim e livra pela A'], 'alt', rwy_pt(RW, 150))])
