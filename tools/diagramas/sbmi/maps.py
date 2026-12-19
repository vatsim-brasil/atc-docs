# Mapas de SBMI (executado por gen.py, que define a geometria e as funções de desenho)
TW = lambda *r: set(r)
RW = '09/27'
L = math.dist(*RWY[RW])          # pista física (1190 m), medida a partir da extremidade oeste
T09 = rwy_dist(RW, thr('09'))[1]  # cabeceira 09 deslocada (~260 m)
T27 = rwy_dist(RW, thr('27'))[1]  # cabeceira 27 deslocada (~L - 80 m)
TW_ = rwy_dist(RW, (-372, 45))[1]   # ligação oeste (~490 m da extremidade oeste)
TC9 = rwy_dist(RW, (-74, 45))[1]    # ligação central, ramo oeste
TC7 = rwy_dist(RW, (-21, 45))[1]    # ligação central, ramo leste
TE = rwy_dist(RW, (296, 45))[1]     # ligação leste, dentro do trecho deslocado da 27


def near(p):
    return min(G, key=lambda n: math.dist(n, p))


W_RWY = rwy_node(RW, TW_)
C9_RWY = rwy_node(RW, TC9)
C7_RWY = rwy_node(RW, TC7)
APT = near((-110, 205))             # taxilane do pátio de aviões
PAT = [(-110, 240)]


def sh(pts, dx=12):
    """Desloca um trecho para o lado, para a chegada não cobrir a saída no mesmo caminho."""
    return [(x + dx, y) for x, y in pts]


def on_rwy(t0, t1, off=0):
    """Trecho sobre a pista, de t0 a t1 (m a partir da extremidade oeste), deslocado de off (positivo = sul)."""
    a, b = rwy_pt(RW, t0), rwy_pt(RW, t1)
    return [(a[0], a[1] + off), (b[0], b[1] + off)]


def giro(t, off, leste=True):
    """Meia-volta numa extremidade: do eixo para o lado off, contornando pelo leste ou pelo oeste."""
    p = rwy_pt(RW, t)
    r = abs(off) / 2
    cy = p[1] + off / 2
    sg = 1 if leste else -1
    angs = range(-90, 91, 30) if off > 0 else range(90, -91, -30)
    return [(p[0] + sg * r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angs]


# ======================================================== 1. visão geral
s = svg_open('SBMI: visão geral, pátio, helipontos e pontos de decolagem')
base_layers(s)
pts = [
    (rwy_pt(RW, 15), (-650, 420), ['09 · extremidade oeste', 'TORA 1110 m · LDA 930 m']),
    (rwy_pt(RW, L - 15), (200, 470), ['27 · extremidade leste', 'TORA 930 m · LDA 1110 m']),
]
for n, c, ls in pts:
    leader(s, n, c, PAL['tora'])
for n, (cx, cy), ls in pts:
    s.append(f'<circle cx="{n[0]:.0f}" cy="{n[1]:.0f}" r="14" fill="{PAL["tora"]}" stroke="#fff" stroke-width="4"/>')
    callout(s, cx, cy, ls, PAL['tora'])
leader(s, (thr('09')[0] - 130, 45), (-730, -170), PAL['muted'])
callout(s, -730, -250, ['Cabeceira 09 deslocada 260 m', 'e 27 deslocada 80 m'], PAL['muted'])
for t, lab, c in ((TW_, 'Ligação oeste', (-372, -120)), (TC9, 'Ligação central', (-150, -230))):
    leader(s, rwy_pt(RW, t), (c[0], c[1] + 30), PAL['muted'])
    callout(s, c[0], c[1], [lab], PAL['muted'])
leader(s, (300, 40), (360, -230), PAL['muted'])
callout(s, 330, -260, ['Ligação leste'], PAL['muted'])
frame(s)
save('sbmi-visao-geral.svg', s)


# ======================================================== 2/3. fluxos
def flow_map(fname, title, deps, arrs, alts=(), notes=()):
    s = svg_open(title)
    base_layers(s, labels=False)
    for pts in alts:
        flow(s, pts, 'alt', dashed=True, width=8)
    for pts in deps:
        flow(s, pts, 'dep', width=12)
    for pts in arrs:
        flow(s, pts, 'arr', width=9)
    apron_labels(s)
    for (x, y), ls, col, anchor in notes:
        if anchor:
            leader(s, anchor, (x, y), PAL[col])
        callout(s, x, y, ls, PAL[col])
    frame(s)
    save(fname, s)


OFF = 22  # recuo desenhado ao sul do eixo

# --- pista 09: sai pela ligação oeste, recua até a extremidade oeste e gira; pousa e livra pela central
dep09 = PAT + chain(APT, TW(), W_RWY) + on_rwy(TW_, 30, off=OFF) + giro(30, -OFF, leste=False)[::-1] + [rwy_pt(RW, 420)]
arr09 = [rwy_pt(RW, T09 + 20), rwy_pt(RW, TC9)] + sh(chain(C9_RWY, TW(), APT)) + [(-100, 240)]
flow_map('sbmi-fluxo-09.svg', 'SBMI: fluxo de solo, pista 09',
         [dep09], [arr09], [],
         [((-600, 430), ['Decolagem 09: ligação oeste e', 'recuo até a extremidade (~490 m)'], 'dep', rwy_pt(RW, 200)),
          ((150, 470), ['Pouso 09: livra pela', 'ligação central (~530 m)'], 'arr', rwy_pt(RW, TC9 - 60))])

# --- pista 27: sai pela central, recua até a extremidade leste e gira; pousa e livra pela central ou pela oeste
dep27 = PAT + chain(APT, TW(), C7_RWY) + on_rwy(TC7, L - 30, off=-OFF) + giro(L - 30, -OFF)[::-1] + [rwy_pt(RW, TC7 + 60)]
arr27 = [rwy_pt(RW, T27 - 20), rwy_pt(RW, TC7)] + sh(chain(C7_RWY, TW(), APT)) + [(-100, 240)]
alt27 = [rwy_pt(RW, TC7 - 40), rwy_pt(RW, TW_)] + chain(W_RWY, TW(), APT)
flow_map('sbmi-fluxo-27.svg', 'SBMI: fluxo de solo, pista 27',
         [dep27], [arr27], [alt27],
         [((200, 470), ['Decolagem 27: ligação central e', 'recuo até a extremidade (~350 m)'], 'dep', rwy_pt(RW, L - 60)),
          ((-330, 470), ['Pouso 27: livra pela', 'ligação central (~270 m)'], 'arr', rwy_pt(RW, TC7 + 40)),
          ((-640, 360), ['Passou da central: livra', 'pela ligação oeste'], 'alt', rwy_pt(RW, TW_ + 30))])
