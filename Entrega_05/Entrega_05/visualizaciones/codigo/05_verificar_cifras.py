# -*- coding: utf-8 -*-
"""
05_verificar_cifras.py
Proyecto: "Primero en la lista" (COM-208, Entrega 05)
Fernanda Diez y Amanda Gonzalez

Vuelve a calcular, desde las bases originales, cada cifra que aparece publicada
en la webstory, y la compara contra datos/cifras.json y contra los numeros que
estan escritos a mano en el texto.

No reutiliza nada de 01_preparar_datos.py a proposito: rehace el cruce y cada
cuenta por su lado, para que el chequeo sea independiente del codigo que produjo
las cifras. Si los dos caminos dan lo mismo, la cifra esta bien.

Como correrlo:  python3 05_verificar_cifras.py

PARTE 1 - las cifras de cifras.json
PARTE 2 - los numeros escritos a mano en el texto
"""
import pandas as pd, numpy as np, json, unicodedata, csv, collections, re, math

IN  = '/home/claude/e5/datos_fuente/'
WEB = '/home/claude/e5/entrega/docs/'

def sin_tildes(t):
    return ''.join(c for c in unicodedata.normalize('NFD', str(t)) if unicodedata.category(c) != 'Mn')

el = pd.read_csv(IN+'electoral.csv'); ga = pd.read_csv(IN+'gasto.csv')
el.columns=[sin_tildes(c) for c in el.columns]; ga.columns=[sin_tildes(c) for c in ga.columns]
b = el.merge(ga[['id_candidato','gasto_total_declarado','declara_gasto','estado_cuenta_auditoria']],
             on='id_candidato', how='left', validate='one_to_one')
b['id_lista']=b.circunscripcion+' | '+b.letra_lista
b['primero']=(b.posicion_lista==1).astype(int)
b['electo_n']=(b.electo=='Sí').astype(int)
b=b.rename(columns={'porcentaje_votos_lista':'pct_lista'})
b['gasto_lista']=b.groupby('id_lista')['gasto_total_declarado'].transform('sum')
b['share']=np.where(b.gasto_lista>0, b.gasto_total_declarado/b.gasto_lista*100, np.nan)
b['parte_justa']=100/b.tamano_lista
A=b[(b.tamano_lista>=3)&(b.share.notna())].copy()
mv=A.loc[A.groupby('id_lista')['votos'].idxmax()]          # el mas votado de cada lista

R={}
R['candidaturas_total']=len(b)
R['electos_total']=int(b.electo_n.sum())
R['circunscripciones']=b.circunscripcion.nunique()
R['listas_total']=b.id_lista.nunique()
R['muestra_listas']=A.id_lista.nunique()
R['muestra_candidaturas']=len(A)
R['listas_donde_gano_el_primero']=int(mv.primero.sum())
R['pct_listas_donde_gano_el_primero']=round(mv.primero.mean()*100,1)
tam=A.groupby('id_lista')['tamano_lista'].first()
R['pct_esperado_por_azar']=round((1/tam).mean()*100,1)
R['listas_esperadas_azar']=int(round((1/tam).mean()*A.id_lista.nunique()))
R['listas_de_mas']=R['listas_donde_gano_el_primero']-R['listas_esperadas_azar']
R['pct_votos_primero']=round(A[A.primero==1].pct_lista.mean(),1)
R['pct_votos_segundo']=round(A[A.posicion_lista==2].pct_lista.mean(),1)
R['electos_no_primeros']=int(((b.electo_n==1)&(b.primero==0)).sum())
R['no_declara_gasto']=int((b.declara_gasto=='No').sum())

# listas por tamano
tl=b.groupby('id_lista')['tamano_lista'].first()
R['listas_un_nombre']=int((tl==1).sum()); R['listas_dos_nombres']=int((tl==2).sum())
dos=b[b.tamano_lista==2]
mv2=dos.loc[dos.groupby('id_lista')['votos'].idxmax()]
R['dos_gana_primero']=int(mv2.primero.sum())
R['dos_pct_primero']=round(mv2.primero.mean()*100,1)
R['dos_pct_segundo']=round(100-mv2.primero.mean()*100,1)

# duelos: primer lugar contra la campana mas cara, personas distintas
A['rank_g']=A.groupby('id_lista')['gasto_total_declarado'].rank(ascending=False, method='min')
A['mayor']= (A.rank_g==1).astype(int)
pri=A[A.primero==1].set_index('id_lista')
car=A[A.mayor==1].drop_duplicates('id_lista').set_index('id_lista')
j=pri[['nombre_candidato','pct_lista','gasto_total_declarado','electo_n']].join(
   car[['nombre_candidato','pct_lista','gasto_total_declarado','electo_n']], rsuffix='_c')
d=j[j.nombre_candidato!=j.nombre_candidato_c].copy()
d['margen']=d.pct_lista-d.pct_lista_c
R['duelos']=len(d)
R['duelos_mismo']=A.id_lista.nunique()-len(d)
R['duelos_gana_primero']=int((d.margen>0).sum())
R['duelos_gana_plata']=int((d.margen<0).sum())
R['duelos_gana_primero_pct']=round((d.margen>0).mean()*100,1)
R['duelo_margen_mediano_gana']=round(float(d[d.margen>0].margen.median()),1)
R['duelo_margen_mediano_pierde']=round(abs(float(d[d.margen<0].margen.median())),1)
R['duelo_gasto_mediano_pos1']=int(d.gasto_total_declarado.median())
R['duelo_gasto_mediano_plata']=int(d.gasto_total_declarado_c.median())
R['duelo_veces_mas_gasto']=round(d.gasto_total_declarado_c.median()/d.gasto_total_declarado.median(),1)

# regresion
X=np.column_stack([np.ones(len(A)), A.primero, A.share]); y=A.pct_lista.values
beta=np.linalg.lstsq(X,y,rcond=None)[0]
R['reg_efecto_primero_pp']=round(beta[1],2)
R['reg_efecto_1pp_gasto']=round(beta[2],3)
R['tipo_cambio_pp_gasto']=round(beta[1]/beta[2],1)
gml=A.groupby('id_lista')['gasto_lista'].first().median()
R['gasto_mediano_lista']=int(gml)
R['tipo_cambio_pesos']=int(round(beta[1]/beta[2]/100*gml,-5))

# Antofagasta
an=b[b.circunscripcion.str.upper().str.contains('ANTOFAGASTA')]
R['anto_candidatos']=len(an); R['anto_listas']=an.letra_lista.nunique(); R['anto_cupos']=int(an.electo_n.sum())

# cargo previo 2021
def lim(t):
    t=unicodedata.normalize('NFKD',str(t or ''))
    t=''.join(c for c in t if not unicodedata.combining(c))
    return ' '.join(t.upper().replace('.','').split())
e21={lim(r['nombre']) for r in csv.DictReader(open('/home/claude/e5/core2021/_electos2021.csv',encoding='utf-8'))}
c21={lim(r['candidato']) for r in csv.DictReader(open('/home/claude/e5/core2021/_cand2021.csv',encoding='utf-8')) if r['pacto']}
R['electos_2021']=len(e21); R['candidatos_2021']=len(c21)
A['inc']=A.nombre_candidato.map(lambda n: lim(n) in e21)
ip=int(A[A.primero==1].inc.sum()); io=int(A[A.primero==0].inc.sum())
R['inc_primeros']=ip; R['inc_encabeza_listas']=ip
R['inc_primeros_total']=int((A.primero==1).sum()); R['inc_otros']=io
R['inc_otros_total']=int((A.primero==0).sum())
R['inc_personas']=ip+io
R['inc_arriba_pct']=round(100*ip/(ip+io),1)
R['noinc_personas']=len(A)-(ip+io)
R['noinc_arriba_pct']=round(100*(R['inc_primeros_total']-ip)/(len(A)-(ip+io)),1)
R['inc_veces_persona']=round((ip/(ip+io))/((R['inc_primeros_total']-ip)/(len(A)-(ip+io))),1)
incl={l for l,g in A.groupby('id_lista') if g[g.primero==1].inc.any()}
sin=mv[~mv.id_lista.isin(incl)]
R['sin_inc_listas']=len(sin); R['sin_inc_gana']=int(sin.primero.sum())
R['sin_inc_pct']=round(sin.primero.mean()*100,1)
R['sin_inc_azar_pct']=round((1/tam[tam.index.isin(sin.id_lista)]).mean()*100,1)
dn=d[~d.index.isin({l for l,g in A.groupby('id_lista') if g.inc.any()})]
dd=d.join(A[A.primero==1].set_index('id_lista')[['inc']]).join(
   A[A.mayor==1].drop_duplicates('id_lista').set_index('id_lista')[['inc']], rsuffix='_c')
dd=dd[(~dd.inc)&(~dd.inc_c)]
R['duelos_sin_inc']=len(dd); R['duelos_sin_inc_gana']=int((dd.margen>0).sum())
R['duelos_sin_inc_pct']=round((dd.margen>0).mean()*100,1)

pub=json.load(open(WEB+'datos/cifras.json',encoding='utf-8'))
html=open(WEB+'index.html',encoding='utf-8').read()
usadas=set(re.findall(r'data-cifra="([^"]+)"', html))

print(f'{"cifra":34s} {"publicado":>14s} {"recalculado":>14s}')
print('-'*66)
malas=[]
for k in sorted(R):
    if k not in pub: print(f'{k:34s} {"(no está)":>14s} {str(R[k]):>14s}'); continue
    p, v = pub[k], R[k]
    ok = (abs(p-v) < 0.051) if isinstance(p,(int,float)) and isinstance(v,(int,float)) else p==v
    marca = '' if ok else '   <<< DIFIERE'
    if not ok: malas.append(k)
    estrella = '*' if k in usadas else ' '
    print(f'{estrella}{k:33s} {str(p):>14s} {str(v):>14s}{marca}')
print('-'*66)
print('cifras revisadas:', len(R), '| diferencias:', len(malas), malas or '')
print('(* = usada en la página)')


print('\n' + '='*66)
print('PARTE 2 - los números escritos a mano en el texto')
print('='*66 + '\n')

import pandas as pd, numpy as np, unicodedata, json
from scipy import stats
IN='/home/claude/e5/datos_fuente/'
def st(t): return ''.join(c for c in unicodedata.normalize('NFD',str(t)) if unicodedata.category(c)!='Mn')
el=pd.read_csv(IN+'electoral.csv'); ga=pd.read_csv(IN+'gasto.csv')
el.columns=[st(c) for c in el.columns]; ga.columns=[st(c) for c in ga.columns]
b=el.merge(ga[['id_candidato','gasto_total_declarado','declara_gasto','estado_cuenta_auditoria']],on='id_candidato',validate='one_to_one')
b['id_lista']=b.circunscripcion+' | '+b.letra_lista
b['primero']=(b.posicion_lista==1).astype(int); b['electo_n']=(b.electo=='Sí').astype(int)
b=b.rename(columns={'porcentaje_votos_lista':'pct_lista'})
b['gasto_lista']=b.groupby('id_lista')['gasto_total_declarado'].transform('sum')
b['share']=np.where(b.gasto_lista>0,b.gasto_total_declarado/b.gasto_lista*100,np.nan)
b['indice']=b.pct_lista/(100/b.tamano_lista)
A=b[(b.tamano_lista>=3)&(b.share.notna())].copy()

def chk(texto, dicho, real, tol=0.06):
    if isinstance(real, float):
        ok = abs(dicho-real) <= tol; m = round(real, 2)
    else:
        ok = dicho == real; m = real
    print(f'{"OK " if ok else "REVISAR"}  {texto:62s} dice {dicho}  real {m}')

print('— cupos por circunscripción —')
cu=b.groupby('circunscripcion').electo_n.sum()
chk('las más chicas eligen 2 consejeros', 2, int(cu.min()))
chk('las más grandes, 11', 11, int(cu.max()))

print('\n— tamaños de las 435 listas —')
tl=A.groupby('id_lista').tamano_lista.first()
chk('138 listas llevan tres nombres', 138, int((tl==3).sum()))
chk('104 llevan cuatro', 104, int((tl==4).sum()))
chk('y así hasta once (máximo)', 11, int(tl.max()))

print('\n— regiones —')
mv=A.loc[A.groupby('id_lista').votos.idxmax()]
rg=mv.groupby('region').agg(listas=('primero','size'),gana=('primero','sum'))
rg['pct']=rg.gana/rg.listas*100
top=rg.sort_values('pct',ascending=False)
print('   tres más altas:', [(i.split('DE ')[-1].title()[:16], int(r.gana), int(r.listas), round(r.pct,1)) for i,r in top.head(3).iterrows()])
ara=[r for i,r in rg.iterrows() if 'ARAUCAN' in i][0]
chk('La Araucanía gana 25 de 30 listas', (25,30), (int(ara.gana),int(ara.listas)))
chk('seis de las 16 con menos de 20 listas', 6, int((rg.listas<20).sum()))
chk('ninguna región por debajo del azar', True, bool((rg.pct > mv.assign(a=100/mv.tamano_lista).groupby('region').a.mean()).all()))

print('\n— la parte justa —')
chk('el primero obtiene 1,7 veces la parte pareja', 1.7, float(A[A.primero==1].indice.mean()))
g34=A[(A.tamano_lista<=4)&(A.primero==1)]; g8=A[(A.tamano_lista>=8)&(A.primero==1)]
chk('en listas de 3 o 4 nombres, 1,5 veces', 1.5, float(g34.indice.mean()))
chk('en las de 8 o más, casi el doble', 2.0, float(g8.indice.mean()), tol=0.25)

print('\n— duelos y plata —')
A['rank_g']=A.groupby('id_lista').gasto_total_declarado.rank(ascending=False,method='min')
pri=A[A.primero==1].set_index('id_lista'); car=A[A.rank_g==1].drop_duplicates('id_lista').set_index('id_lista')
j=pri[['nombre_candidato','pct_lista','gasto_total_declarado']].join(car[['nombre_candidato','pct_lista','gasto_total_declarado']],rsuffix='_c')
d=j[j.nombre_candidato!=j.nombre_candidato_c]
chk('mediana del gasto del primero: $3,1 millones', 3.1, float(d.gasto_total_declarado.median())/1e6)
chk('mediana del que más gastó: $8,2 millones', 8.2, float(d.gasto_total_declarado_c.median())/1e6)
chk('el que más gastó puso 2,6 veces lo del primero', 2.6, float(d.gasto_total_declarado_c.median()/d.gasto_total_declarado.median()), tol=0.06)
razon=(d.gasto_total_declarado_c/d.gasto_total_declarado.replace(0,np.nan)).dropna()
print('        mediana de la razón lista por lista:', round(float(razon.median()),2))

print('\n— regresión —')
X=np.column_stack([np.ones(len(A)),A.primero,A.share]); y=A.pct_lista.values
be=np.linalg.lstsq(X,y,rcond=None)[0]
chk('ir primero suma 16,8 puntos', 16.8, float(be[1]))
chk('cada punto de gasto suma 0,37', 0.37, float(be[2]), tol=0.006)
chk('45 puntos de gasto para empatar', 45.0, float(be[1]/be[2]), tol=0.5)
gml=A.groupby('id_lista').gasto_lista.first().median()
chk('la lista mediana gastó $19 millones', 19.0, float(gml)/1e6, tol=0.06)
chk('el 45% de eso son $8,6 millones', 8.6, float(be[1]/be[2]/100*gml)/1e6, tol=0.06)
chk('si uno obtiene 15%, el otro 32%', 32, int(round(15+be[1])))

print('\n— electos —')
e=b[b.electo_n==1]
chk('98 electos no iban primeros', 98, int((e.primero==0).sum()))
chk('7 electos vienen de listas de un nombre', 7, int((e.tamano_lista==1).sum()))
chk('98 sobre 295 es 33,2%', 33.2, 100*98/295)

print('\n— cuentas de gasto cero —')
z=b[b.declara_gasto=='No']
vc=z.estado_cuenta_auditoria.value_counts()
print('        estados:', dict(vc))
chk('185 declararon cero gastos', 185, len(z))

print('\n— listas de dos nombres —')
dos=b[b.tamano_lista==2]; mv2=dos.loc[dos.groupby('id_lista').votos.idxmax()]
p=stats.binomtest(int(mv2.primero.sum()), len(mv2), 0.5).pvalue
chk('118 de 157, un 75%', 75.0, float(mv2.primero.mean()*100), tol=0.3)
print(f'        test binomial p = {p:.3g}  → "p < 0,001" {"OK" if p<0.001 else "REVISAR"}')

print('\n— tramos de gasto del gráfico 3 —')
t=pd.read_csv('/home/claude/e5/entrega/docs/datos/vis_03_tramos.csv')
print(t.to_string(index=False))
