"""Reconstruye quienes salieron electos consejeros regionales en 2021.

El Servel publica los CORE 2021 mesa a mesa y sin marcar quien salio electo,
asi que hay que repartir los cupos como manda la ley. El mismo reparto,
corrido sobre los datos de 2024, reproduce 299 de los 302 electos reales.

Los cupos por circunscripcion se toman de 2024: las 66 circunscripciones son
exactamente las mismas en las dos elecciones y en ambas se eligieron 302
consejeros.
"""
import csv, collections, unicodedata

def limpia(t):
    t = unicodedata.normalize('NFKD', str(t or ''))
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return ' '.join(t.upper().split())

def grupo(subpacto, partido, nombre):
    """Dentro de un pacto, cada subpacto es un grupo; los partidos sin subpacto
    tambien, y cada independiente va por su cuenta (art. 97, Ley 19.175)."""
    if subpacto: return 'S:' + subpacto
    if 'INDEPENDIENTE' in partido: return 'I:' + nombre
    return 'P:' + partido

def reparte(gente, cupos):
    por_lista = collections.defaultdict(list)
    for x in gente: por_lista[x['pacto']].append(x)
    votos_lista = {l: sum(x['votos'] for x in cs) for l, cs in por_lista.items()}

    cupos_lista = {l: 0 for l in votos_lista}
    for _ in range(cupos):
        mejor, mayor = None, -1
        for l, v in votos_lista.items():
            if cupos_lista[l] >= len(por_lista[l]): continue
            c = v / (cupos_lista[l] + 1)
            if c > mayor: mejor, mayor = l, c
        if mejor is None: break
        cupos_lista[mejor] += 1

    electos = set()
    for lista, n in cupos_lista.items():
        if not n: continue
        g = por_lista[lista]
        if n >= len(g):
            electos.update(x['candidato'] for x in g); continue
        subs = collections.defaultdict(list)
        for x in g: subs[grupo(x['subpacto'], x['partido'], x['candidato'])].append(x)
        if len(subs) <= 1:
            electos.update(x['candidato'] for x in sorted(g, key=lambda z: -z['votos'])[:n])
            continue
        votos_sub = {s: sum(x['votos'] for x in cs) for s, cs in subs.items()}
        cupos_sub = {s: 0 for s in subs}
        quedan = n
        while quedan > 0:
            mejor, mayor = None, -1
            for s, v in votos_sub.items():
                if cupos_sub[s] >= len(subs[s]): continue
                c = v / (cupos_sub[s] + 1)
                if c > mayor: mejor, mayor = s, c
            if mejor is None: break
            cupos_sub[mejor] += 1; quedan -= 1
        for s, k in cupos_sub.items():
            electos.update(x['candidato'] for x in sorted(subs[s], key=lambda z: -z['votos'])[:k])
    return electos

# cupos por circunscripcion, tomados de la eleccion de 2024
cupos = collections.Counter()
for r in csv.DictReader(open('datos_fuente/_base_cruzada.csv', encoding='utf-8')):
    if r['electo'] == 'Sí': cupos[limpia(r['circunscripcion'])] += 1

por_circ = collections.defaultdict(list)
for r in csv.DictReader(open('core2021/_cand2021.csv', encoding='utf-8')):
    if not r['pacto'] or not r['candidato']: continue        # blancos y nulos
    if 'VOTOS' in r['candidato'] or 'NULOS' in r['candidato']: continue
    por_circ[r['circ_provincial']].append({
        'pacto': r['pacto'], 'subpacto': r['subpacto'], 'partido': r['partido'],
        'candidato': r['candidato'], 'votos': int(r['votos'] or 0)})

todos = set()
with open('core2021/_electos2021.csv', 'w', newline='', encoding='utf-8') as s:
    w = csv.writer(s); w.writerow(['circunscripcion', 'nombre'])
    for circ, gente in sorted(por_circ.items()):
        n = cupos.get(circ, 0)
        if not n:
            print('sin cupos:', circ); continue
        for nom in sorted(reparte(gente, n)):
            w.writerow([circ, nom]); todos.add((circ, nom))
print('circunscripciones:', len(por_circ), '| candidatos 2021:', sum(len(v) for v in por_circ.values()))
print('electos 2021 reconstruidos:', len(todos), '| cupos esperados:', sum(cupos.values()))
