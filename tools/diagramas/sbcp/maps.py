# Mapas de SBCP (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
RW = '07/25'
L = math.dist(*RWY[RW])          # pista (1544 m), medida a partir da cabeceira 07
TB = rwy_dist(RW, (-58, 150))[1]  # eixo da B na pista (~55 m da cabeceira 07)

# rótulos das TWY, posicionados à mão a partir da ADC
LABELS += [('B', (-10, 160)), ('A', (150, 50))]

B_RWY = rwy_node(RW, TB)            # B no eixo, junto da cabeceira 07
B_PAT = node_on('B', (-57, 103))    # B na borda do pátio
PAT = [(5, 40)]                     # meio do pátio 1


def on_rwy(t0, t1, off=0):
    """Trecho sobre a pista, de t0 a t1 (m a partir da cabeceira 07), deslocado de off (negativo = norte)."""
    a, b = rwy_pt(RW, t0), rwy_pt(RW, t1)
    return [(a[0], a[1] + off), (b[0], b[1] + off)]


def giro(t, off):
    """Meia-volta no fim leste da pista: do eixo para o lado off (negativo = norte, onde fica a área de giro)."""
    p = rwy_pt(RW, t)
    r = abs(off) / 2
    cy = p[1] + off / 2
    angs = range(-90, 91, 30) if off > 0 else range(90, -91, -30)
    return [(p[0] + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angs]


# ======================================================== 1. visão geral
s = svg_open('SBCP: visão geral, pátio e pontos de decolagem')
base_layers(s)
pts = [
    (rwy_pt(RW, TB), (150, 340), ['07 · cabeceira (pela B)', 'TORA 1544 m']),
    (rwy_pt(RW, L - 20), (1060, 340), ['25 · fim leste (recuo e giro)', 'TORA 1544 m']),
]
for n, c, ls in pts:
    leader(s, n, c, PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="22" fill="{PAL["tora"]}" stroke="#fff" stroke-width="5"/>')
    callout(s, cx, cy, ls, PAL['tora'])
leader(s, (640, 95), (640, -150), PAL['muted'])
callout(s, 640, -250, ['A: só os primeiros 320 m operam', '(hangares); o resto está fechado'], PAL['muted'])
leader(s, (1390, 172), (1300, -150), PAL['muted'])
callout(s, 1300, -250, ['Área de giro'], PAL['muted'])
frame(s)
save('sbcp-visao-geral.svg', s)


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


OFF = -30  # recuo desenhado ao lado norte do eixo, do lado da área de giro

# --- pista 07: sai pela B e alinha na cabeceira; pousa, gira no fim leste e recua até a B
dep07 = PAT + chain(B_PAT, TW('B'), B_RWY) + [rwy_pt(RW, 300)]
arr07 = [rwy_pt(RW, 450), rwy_pt(RW, L - 40)] + giro(L - 40, OFF) + on_rwy(L - 40, TB + 40, off=OFF) + \
    chain(B_RWY, TW('B'), B_PAT) + PAT
alt07 = [rwy_pt(RW, 400), rwy_pt(RW, 950)] + [(x, 2 * rwy_pt(RW, 0)[1] - y) for x, y in giro(950, OFF)] + \
    on_rwy(950, TB + 60, off=-OFF)
flow_map('sbcp-fluxo-07.svg', 'SBCP: fluxo de solo, pista 07',
         [dep07], [arr07], [alt07],
         [((150, 360), ['Decolagem 07: pela B,', 'direto na cabeceira'], 'dep', rwy_pt(RW, 150)),
          ((1060, 360), ['Pouso 07: gira na área do fim', 'e recua até a B (~1,5 km)'], 'arr', rwy_pt(RW, L - 30)),
          ((560, 470), ['Leves: podem fazer o 180', 'antes, e recuam até a B'], 'alt', rwy_pt(RW, 950))])

# --- pista 25: sai pela B, recua até o fim leste e gira; pousa e livra pela B, no fim da pista
dep25 = PAT + chain(B_PAT, TW('B'), B_RWY) + on_rwy(TB, L - 40, off=OFF) + \
    giro(L - 40, OFF)[::-1] + [rwy_pt(RW, L - 300)]
arr25 = [rwy_pt(RW, L - 450), rwy_pt(RW, TB)] + chain(B_RWY, TW('B'), B_PAT) + PAT
flow_map('sbcp-fluxo-25.svg', 'SBCP: fluxo de solo, pista 25',
         [dep25], [arr25], [],
         [((1060, 360), ['Decolagem 25: B e recuo pela', 'pista até o fim leste (~1,5 km)'], 'dep', rwy_pt(RW, L - 30)),
          ((250, 360), ['Pouso 25: rola até o fim', 'e livra pela B'], 'arr', rwy_pt(RW, 300))])
