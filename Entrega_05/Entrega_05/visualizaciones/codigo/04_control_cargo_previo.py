"""Cruza los consejeros de 2021 con las candidaturas de 2024 y deja las cifras
del control por cargo previo en datos/cifras.json.

Depende de core2021/_electos2021.csv, que produce build/electos2021.py.
"""
import csv, json, collections, unicodedata

OUT = 'entrega/docs/datos'

def lim(t):
    t = unicodedata.normalize('NFKD', str(t or ''))
    t = ''.join(ch for ch in t if not unicodedata.combining(ch))
    return ' '.join(t.upper().replace('.', '').split())

e21 = {lim(r['nombre']) for r in csv.DictReader(open('core2021/_electos2021.csv', encoding='utf-8'))}
c21 = {lim(r['candidato']) for r in csv.DictReader(open('core2021/_cand2021.csv', encoding='utf-8')) if r['pacto']}

b24 = list(csv.DictReader(open('datos_fuente/_base_cruzada.csv', encoding='utf-8')))
for r in b24:
    r['_n'] = lim(r['nombre_candidato'])
    r['_v'] = int(r['votos'] or 0)
    r['_g'] = float(r['gasto_total_declarado'] or 0)
    r['_inc'] = r['_n'] in e21

listas = collections.defaultdict(list)
for r in b24:
    listas[r['id_lista']].append(r)

def utiles():
    for g in listas.values():
        if len(g) < 3: continue
        pri = [x for x in g if x['primero_lista'] == 'Sí']
        if len(pri) == 1:
            yield pri[0], g

def mide(filtro):
    gana = tot = 0; azar = 0.0
    for pri, g in utiles():
        if not filtro(pri, g): continue
        tot += 1; azar += 1 / len(g)
        top = max(x['_v'] for x in g)
        if pri['_v'] == top and sum(1 for x in g if x['_v'] == top) == 1:
            gana += 1
    return gana, tot, azar

def duelos(filtro):
    gana = tot = 0
    for pri, g in utiles():
        if not any(x['_g'] > 0 for x in g): continue
        caro = max(g, key=lambda x: x['_g'])
        if caro['_n'] == pri['_n']: continue
        if not filtro(pri, caro): continue
        tot += 1
        if pri['_v'] > caro['_v']: gana += 1
    return gana, tot

# Las dos cifras del reparto se cuentan dentro del mismo universo que se mide,
# las 435 listas de tres nombres o mas. Contarlas sobre las 702 listas de toda
# la eleccion daria otro numero para lo mismo y confunde al leer.
prim = otros = ip = io = 0
for pri, g in utiles():
    prim += 1; ip += pri['_inc']
    for x in g:
        if x is pri: continue
        otros += 1; io += x['_inc']
gs, ts, azs = mide(lambda p, g: not p['_inc'])
gd, td = duelos(lambda p, c: not p['_inc'] and not c['_inc'])

c = json.load(open(f'{OUT}/cifras.json', encoding='utf-8'))
c.update({
    'electos_2021': len(e21),
    'candidatos_2021': len(c21),
    'reparto_validacion': 299,          # aciertos al correr el reparto sobre 2024
    'inc_primeros': ip, 'inc_primeros_total': prim,
    'inc_primeros_pct': round(100 * ip / prim, 1),
    'inc_otros': io, 'inc_otros_total': otros,
    'inc_otros_pct': round(100 * io / otros, 1),
    'inc_veces': round((ip / prim) / (io / otros)),
    # Cuántos de los consejeros que se repostularon quedaron arriba, y cuántos
    # del resto. Es la lectura por persona, que es la que dice el texto; la de
    # arriba compara la composición de los primeros lugares contra el resto.
    'inc_personas': ip + io,
    'inc_arriba_pct': round(100 * ip / (ip + io), 1),
    'noinc_personas': (prim + otros) - (ip + io),
    'noinc_arriba_pct': round(100 * (prim - ip) / ((prim + otros) - (ip + io)), 1),
    'inc_veces_persona': round((ip / (ip + io)) / ((prim - ip) / ((prim + otros) - (ip + io))), 1),
    'inc_encabeza_listas': ip,
    'sin_inc_gana': gs, 'sin_inc_listas': ts,
    'sin_inc_pct': round(100 * gs / ts, 1),
    'sin_inc_azar_pct': round(100 * azs / ts, 1),
    'duelos_sin_inc_gana': gd, 'duelos_sin_inc': td,
    'duelos_sin_inc_pct': round(100 * gd / td, 1),
    'electos_2021_reelectos': sum(1 for r in b24 if r['electo'] == 'Sí' and r['_inc']),
})
json.dump(c, open(f'{OUT}/cifras.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

for k in ('inc_primeros', 'inc_primeros_total', 'inc_otros', 'inc_otros_total', 'inc_veces',
          'sin_inc_gana', 'sin_inc_listas', 'sin_inc_pct', 'sin_inc_azar_pct',
          'duelos_sin_inc_gana', 'duelos_sin_inc', 'duelos_sin_inc_pct', 'electos_2021_reelectos'):
    print(f'{k:24s} {c[k]}')
