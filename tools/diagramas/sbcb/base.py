"""Geometria comum para os diagramas de SBCB (projeção local, 10/28 na horizontal)."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
# geometria GND_DRAW (repositório privado), baixada por ../baixar.sh
GND = os.environ.get('GND_DRAW') or os.path.join(HERE, '..', '.dados', 'SBCB')


def dms(d, m, s):
    return d + m / 60 + s / 3600


LAT0, LON0 = -dms(22, 55, 15), -dms(42, 4, 17)  # ARP
KX = math.cos(math.radians(LAT0)) * 111320.0
KY = 110540.0

# cabeceiras (deslocadas 90 m) e extremidades físicas da pista, do AIP AD 2.12
THR = {
    '10': (-dms(22, 55, 25.27), -dms(42, 4, 59.01)),
    '28': (-dms(22, 55, 9.11), -dms(42, 3, 37.75)),
}
END = {
    '10': (-dms(22, 55, 25.89), -dms(42, 5, 2.10)),
    '28': (-dms(22, 55, 8.48), -dms(42, 3, 34.61)),
}


def proj(lon, lat):
    return ((lon - LON0) * KX, (lat - LAT0) * KY)


_a = proj(END['10'][1], END['10'][0])
_b = proj(END['28'][1], END['28'][0])
THETA = math.atan2(_b[1] - _a[1], _b[0] - _a[0])
COS, SIN = math.cos(-THETA), math.sin(-THETA)


def xy(lon, lat):
    x, y = proj(lon, lat)
    return (x * COS - y * SIN, -(x * SIN + y * COS))


def thr(n):
    return xy(THR[n][1], THR[n][0])


def end(n):
    return xy(END[n][1], END[n][0])


def load(name):
    with open(os.path.join(GND, name + '.geojson')) as f:
        return [x for x in json.load(f)['features'] if x['geometry']]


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
