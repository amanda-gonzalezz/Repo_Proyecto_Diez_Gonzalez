"""Suma los votos mesa a mesa de los CORE 2021 y deja un candidato por fila."""
import openpyxl, glob, csv, os, unicodedata

def limpia(t):
    if t is None: return ''
    t = unicodedata.normalize('NFKD', str(t))
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return ' '.join(t.upper().split())

total = {}
for f in sorted(glob.glob('*core_TER.xlsx')):
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True).active
    filas = 0
    for r in ws.iter_rows(min_row=2, values_only=True):
        cand = r[18]
        if not cand: continue
        votos = r[19] or 0
        clave = (limpia(r[1]), limpia(r[5]), limpia(r[14]), limpia(r[15]),
                 limpia(r[16]), limpia(r[17]), limpia(cand))
        total[clave] = total.get(clave, 0) + (votos if isinstance(votos, (int, float)) else 0)
        filas += 1
    print(f, filas, flush=True)

with open('/home/claude/e5/core2021/_cand2021.csv', 'w', newline='', encoding='utf-8') as s:
    w = csv.writer(s)
    w.writerow(['region','circ_provincial','lista','pacto','subpacto','partido','candidato','votos'])
    for k, v in sorted(total.items()):
        w.writerow(list(k) + [v])
print('candidatos 2021:', len(total))
