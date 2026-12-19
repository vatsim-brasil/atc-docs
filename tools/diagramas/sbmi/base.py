"""Geometria comum para os diagramas de SBMI (projeção local, 09/27 na horizontal)."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def dms(d, m, s):
    return d + m / 60 + s / 3600


LAT0, LON0 = -dms(22, 55, 5), -dms(42, 49, 44)  # ARP
KX = math.cos(math.radians(LAT0)) * 111320.0
KY = 110540.0

# cabeceiras e extremidades físicas pela OSM (não há ADC nem AD 2): a 09 deslocada 260 m e a 27, 80 m,
# como no ROTAER
THR = {
    '09': (-22.9208605, -42.8339318),
    '27': (-22.9174137, -42.8265422),
}
END = {
    '09': (-22.9219167, -42.8361961),
    '27': (-22.9170762, -42.8258187),
}


def proj(lon, lat):
    return ((lon - LON0) * KX, (lat - LAT0) * KY)


_a = proj(END['09'][1], END['09'][0])
_b = proj(END['27'][1], END['27'][0])
THETA = math.atan2(_b[1] - _a[1], _b[0] - _a[0])
COS, SIN = math.cos(-THETA), math.sin(-THETA)


def xy(lon, lat):
    x, y = proj(lon, lat)
    return (x * COS - y * SIN, -(x * SIN + y * COS))


def thr(n):
    return xy(THR[n][1], THR[n][0])


def end(n):
    return xy(END[n][1], END[n][0])


def osm():
    with open(os.path.join(HERE, 'osm.json')) as f:
        return json.load(f)['elements']


def lines(geom):
    t, c = geom['type'], geom['coordinates']
    if t == 'LineString':
        return [c]
    if t in ('MultiLineString', 'Polygon'):
        return c
    if t == 'MultiPolygon':
        return [r for p in c for r in p]
    return []


def polys(geom):
    t, c = geom['type'], geom['coordinates']
    if t == 'Polygon':
        return [c]
    if t == 'MultiPolygon':
        return c
    return []


def path_d(rings, close=True):
    out = []
    for ring in rings:
        pts = [xy(*p[:2]) for p in ring]
        out.append('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + (' Z' if close else ''))
    return ' '.join(out)
