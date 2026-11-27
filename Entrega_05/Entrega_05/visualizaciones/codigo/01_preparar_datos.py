# -*- coding: utf-8 -*-
"""
01_preparar_datos.py
Proyecto: "Primero en la lista" (COM-208, Entrega 05)
Fernanda Diez y Amanda Gonzalez - Pontificia Universidad Catolica de Chile

Que hace este script:
 1. Cruza las dos bases limpias de la Entrega 02 (resultados+posicion y gasto declarado)
    usando el id_candidato que construimos en esa entrega.
 2. Calcula las dos variables nuevas del analisis: la posicion en la lista y el
    gasto RELATIVO dentro de la lista (que parte del gasto de la lista puso cada candidatura).
 3. Deja fuera las listas de 1 o 2 candidaturas, porque ahi "ir primero" no significa nada.
 4. Genera un CSV por visualizacion y un JSON con las cifras que usamos en los textos,
    para que ninguna cifra de la webstory este escrita a mano.

Como correrlo:  python3 01_preparar_datos.py
Entradas  (carpeta ../base_datos/originales/)
Salidas   (carpeta ../base_datos/)
"""
import pandas as pd, numpy as np, unicodedata, json, os, math

ENTRADA = os.environ.get('E5_IN',  '/home/claude/e5/datos_fuente/')
SALIDA  = os.environ.get('E5_OUT', '/home/claude/e5/entrega/Entrega_05/visualizaciones/base_datos/')
os.makedirs(SALIDA, exist_ok=True)

def sin_tildes(texto):
    """Saca las tildes de los nombres de columna para trabajar mas comodo."""
    return ''.join(c for c in unicodedata.normalize('NFD', str(texto))
                   if unicodedata.category(c) != 'Mn')

# ---------------------------------------------------------------- 1. CARGAR Y CRUZAR
electoral = pd.read_csv(ENTRADA + 'electoral.csv')   # base de Amanda (E02)
gasto     = pd.read_csv(ENTRADA + 'gasto.csv')       # base de Fernanda (E02)
electoral.columns = [sin_tildes(c) for c in electoral.columns]
gasto.columns     = [sin_tildes(c) for c in gasto.columns]

base = electoral.merge(
    gasto[['id_candidato', 'gasto_total_declarado', 'declara_gasto', 'estado_cuenta_auditoria']],
    on='id_candidato', how='left', validate='one_to_one')
assert base.gasto_total_declarado.notna().all(), 'quedaron candidaturas sin cruzar'

# identificador de lista: la misma letra dentro de la misma circunscripcion
base['id_lista']  = base['circunscripcion'] + ' | ' + base['letra_lista']
base['va_primero'] = (base['posicion_lista'] == 1).astype(int)
base['fue_electo'] = (base['electo'] == 'Sí').astype(int)
base = base.rename(columns={'porcentaje_votos_lista': 'pct_votos_lista'})

# ---------------------------------------------------------------- 2. GASTO RELATIVO
# El profesor pidio comparar el gasto "respecto al resto de la lista": no sirve mirar
# pesos absolutos, porque una lista entera puede gastar mucho o poco.
base['gasto_lista']  = base.groupby('id_lista')['gasto_total_declarado'].transform('sum')
base['share_gasto']  = np.where(base.gasto_lista > 0,
                                base.gasto_total_declarado / base.gasto_lista * 100, np.nan)
base['rank_gasto']   = base.groupby('id_lista')['gasto_total_declarado'].rank(ascending=False, method='min')
base['mayor_gasto_lista'] = (base.rank_gasto == 1).astype(int)
# cuanto se lleva cada quien respecto de lo que le tocaria si la lista se repartiera en partes iguales
base['parte_justa'] = 100 / base['tamano_lista']
base['indice_ventaja'] = base['pct_votos_lista'] / base['parte_justa']

# ---------------------------------------------------------------- 3. MUESTRA DE ANALISIS
analisis = base[(base.tamano_lista >= 3) & (base.share_gasto.notna())].copy()

# ---------------------------------------------------------------- 4. BASE FINAL
cols = ['id_candidato','nombre_candidato','sexo','region','circunscripcion','letra_lista','id_lista',
        'pacto','partido','numero_papeleta','posicion_lista','va_primero','tamano_lista',
        'numero_listas_circunscripcion','gasto_total_declarado','declara_gasto','estado_cuenta_auditoria',
        'gasto_lista','share_gasto','mayor_gasto_lista','votos','votos_lista','pct_votos_lista',
        'parte_justa','indice_ventaja','electo']
base[cols].to_csv(SALIDA + 'base_core_2024_posicion_y_gasto.csv', index=False)

# ================================================================ VIS 01 - LA PARTE JUSTA
# Promedio de % de votos dentro de la lista segun el lugar que ocupa cada candidatura,
# comparado con la "parte justa" (lo que le tocaria si la lista se repartiera en partes iguales).
def grupo_tamano(n):
    if n <= 4:  return 'Listas de 3 o 4 nombres'
    if n <= 7:  return 'Listas de 5 a 7 nombres'
    return 'Listas de 8 o mas nombres'
analisis['grupo_lista'] = analisis.tamano_lista.apply(grupo_tamano)
analisis['pos_etq'] = np.where(analisis.posicion_lista >= 7, 7, analisis.posicion_lista)

filas = []
for etiqueta, sub in [('Todas las listas', analisis)] + list(analisis.groupby('grupo_lista')):
    for pos, s in sub.groupby('pos_etq'):
        if len(s) < 15:   # no mostramos promedios calculados con muy pocos casos
            continue
        filas.append(dict(grupo=etiqueta, posicion=int(pos),
                          posicion_etq=('7° o más atrás' if pos == 7 else f'{int(pos)}°'),
                          candidaturas=len(s),
                          pct_votos=round(s.pct_votos_lista.mean(), 2),
                          parte_justa=round(s.parte_justa.mean(), 2),
                          pct_electos=round(s.fue_electo.mean() * 100, 1)))
vis01 = pd.DataFrame(filas)
vis01['veces_parte_justa'] = (vis01.pct_votos / vis01.parte_justa).round(2)
vis01.to_csv(SALIDA + 'vis_01_parte_justa.csv', index=False)

# ================================================================ VIS 02 - EL DUELO
# En las listas donde el partido NO puso primero al que mas gasto, enfrentamos a los dos:
# el que iba primero contra el que puso mas plata.
p1    = analisis[analisis.va_primero == 1]
plata = analisis[(analisis.mayor_gasto_lista == 1) & (analisis.va_primero == 0)]
duelo = p1.merge(plata, on='id_lista', suffixes=('_pos1', '_plata'))
duelo['margen']  = (duelo.pct_votos_lista_pos1 - duelo.pct_votos_lista_plata).round(2)
duelo['gano']    = np.where(duelo.votos_pos1 > duelo.votos_plata, 'Ganó el que iba primero', 'Ganó el que más gastó')
duelo['veces_gasto'] = (duelo.gasto_total_declarado_plata / duelo.gasto_total_declarado_pos1.replace(0, np.nan)).round(1)
vis02 = duelo[['id_lista','circunscripcion_pos1','region_pos1','pacto_pos1',
               'nombre_candidato_pos1','gasto_total_declarado_pos1','votos_pos1','pct_votos_lista_pos1','electo_pos1',
               'nombre_candidato_plata','posicion_lista_plata','gasto_total_declarado_plata','votos_plata',
               'pct_votos_lista_plata','electo_plata','tamano_lista_pos1','margen','gano','veces_gasto']].copy()
vis02.columns = ['id_lista','circunscripcion','region','pacto','nombre_pos1','gasto_pos1','votos_pos1','pct_pos1',
                 'electo_pos1','nombre_plata','posicion_plata','gasto_plata','votos_plata','pct_plata','electo_plata',
                 'tamano_lista','margen','gano','veces_gasto']
vis02 = vis02.sort_values('margen', ascending=False).reset_index(drop=True)
vis02['orden'] = vis02.index + 1
vis02.to_csv(SALIDA + 'vis_02_duelo.csv', index=False)

# ================================================================ VIS 03 - ORDEN VS PLATA
vis03 = analisis[['nombre_candidato','region','circunscripcion','pacto','partido','posicion_lista','tamano_lista',
                  'share_gasto','gasto_total_declarado','pct_votos_lista','electo']].copy()
vis03['grupo'] = np.where(analisis.va_primero == 1, 'Va primero en su lista', 'Va más atrás')
vis03['share_gasto'] = vis03.share_gasto.round(2)
vis03.to_csv(SALIDA + 'vis_03_orden_vs_plata.csv', index=False)

# ================================================================ VIS 04 - REGIONES (norte a sur)
orden_regiones = ['REGIÓN DE ARICA Y PARINACOTA','REGIÓN DE TARAPACÁ','REGIÓN DE ANTOFAGASTA','REGIÓN DE ATACAMA',
 'REGIÓN DE COQUIMBO','REGIÓN DE VALPARAÍSO','REGIÓN METROPOLITANA DE SANTIAGO',
 "REGIÓN DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS",'REGIÓN DEL MAULE','REGIÓN DE ÑUBLE','REGIÓN DEL BIOBÍO',
 'REGIÓN DE LA ARAUCANÍA','REGIÓN DE LOS RÍOS','REGIÓN DE LOS LAGOS',
 'REGIÓN DE AYSÉN DEL GENERAL CARLOS IBÁÑEZ DEL CAMPO','REGIÓN DE MAGALLANES Y DE LA ANTÁRTICA CHILENA']
corto = ['Arica y Parinacota','Tarapacá','Antofagasta','Atacama','Coquimbo','Valparaíso','Metropolitana',
         "O'Higgins",'Maule','Ñuble','Biobío','La Araucanía','Los Ríos','Los Lagos','Aysén','Magallanes']
mapa_corto = dict(zip(orden_regiones, corto))
# en cada lista, quien fue el mas votado
mas_votado = analisis.loc[analisis.groupby('id_lista')['votos'].idxmax()]
reg = mas_votado.groupby('region').agg(listas=('va_primero','size'), gano_el_primero=('va_primero','sum')).reset_index()
azar = analisis.groupby('id_lista')['tamano_lista'].first()
azar_reg = mas_votado.assign(azar=1/mas_votado.tamano_lista).groupby('region')['azar'].mean()*100
reg = reg.merge(azar_reg.rename('azar').reset_index(), on='region')
reg['pct'] = (reg.gano_el_primero/reg.listas*100).round(1)
reg['azar'] = reg.azar.round(1)
reg['region_corta'] = reg.region.map(mapa_corto)
reg['orden_norte_sur'] = reg.region.apply(lambda r: orden_regiones.index(r)+1)
reg = reg.sort_values('orden_norte_sur')
reg.to_csv(SALIDA + 'vis_04_regiones.csv', index=False)

# ================================================================ CIFRAS PARA LOS TEXTOS
electos = base[base.fue_electo == 1]
tm = mas_votado.va_primero
X = np.column_stack([np.ones(len(analisis)), analisis.va_primero, analisis.share_gasto])
y = analisis.pct_votos_lista.values
beta = np.linalg.lstsq(X, y, rcond=None)[0]
resid = y - X@beta
ee = np.sqrt(np.diag((resid@resid/(len(y)-3))*np.linalg.inv(X.T@X)))
tipo_cambio_pp = beta[1]/beta[2]
gasto_mediano_lista = analisis.groupby('id_lista')['gasto_lista'].first().median()

cifras = {
 "candidaturas_total": int(len(base)),
 "electos_total": int(base.fue_electo.sum()),
 "circunscripciones": int(base.circunscripcion.nunique()),
 "listas_total": int(base.id_lista.nunique()),
 "papeleta_mas_larga": int(base.groupby('circunscripcion').size().max()),
 "papeleta_mas_larga_lugar": base.groupby('circunscripcion').size().idxmax().title(),
 "gasto_total_declarado": int(base.gasto_total_declarado.sum()),
 "gasto_mediano_candidatura": int(base.gasto_total_declarado.median()),
 "no_declara_gasto": int((base.declara_gasto == 'No').sum()),
 "electos_que_iban_primeros": int(electos.va_primero.sum()),
 "pct_electos_que_iban_primeros": round(electos.va_primero.mean()*100, 1),
 "pct_candidaturas_que_iban_primeras": round(base.va_primero.mean()*100, 1),
 "muestra_listas": int(analisis.id_lista.nunique()),
 "muestra_candidaturas": int(len(analisis)),
 "listas_donde_gano_el_primero": int(tm.sum()),
 "pct_listas_donde_gano_el_primero": round(tm.mean()*100, 1),
 "pct_esperado_por_azar": round((1/azar).mean()*100, 1),
 # cuantas listas ganaria el primero si el orden no influyera, y cuantas de mas gano
 "listas_esperadas_azar": int(round((1/azar).mean() * analisis.id_lista.nunique())),
 "listas_de_mas": int(tm.sum() - round((1/azar).mean() * analisis.id_lista.nunique())),
 "pct_votos_primero": round(analisis[analisis.va_primero==1].pct_votos_lista.mean(), 1),
 "pct_votos_segundo": round(analisis[analisis.posicion_lista==2].pct_votos_lista.mean(), 1),
 "indice_ventaja_primero": round(analisis[analisis.va_primero==1].indice_ventaja.mean(), 2),
 "pct_primero_es_mayor_gastador": round(analisis[analisis.va_primero==1].mayor_gasto_lista.mean()*100, 1),
 "duelos": int(len(vis02)),
 "duelos_gana_primero": int((vis02.gano=='Ganó el que iba primero').sum()),
 "pct_duelos_gana_primero": round((vis02.gano=='Ganó el que iba primero').mean()*100, 1),
 "duelo_electos_pos1": int((vis02.electo_pos1=='Sí').sum()),
 "duelo_electos_plata": int((vis02.electo_plata=='Sí').sum()),
 "duelo_gasto_mediano_pos1": int(vis02.gasto_pos1.median()),
 "duelo_gasto_mediano_plata": int(vis02.gasto_plata.median()),
 "duelo_veces_mas_gasto": round(vis02.gasto_plata.median()/vis02.gasto_pos1.median(), 1),
 "reg_efecto_primero_pp": round(beta[1], 2),
 "reg_ee_primero": round(ee[1], 2),
 "reg_efecto_1pp_gasto": round(beta[2], 3),
 "reg_r2": round(1 - resid@resid/((y-y.mean())@(y-y.mean())), 3),
 "tipo_cambio_pp_gasto": round(tipo_cambio_pp, 1),
 "gasto_mediano_lista": int(gasto_mediano_lista),
 "tipo_cambio_pesos": int(round(tipo_cambio_pp/100*gasto_mediano_lista, -5)),
 "region_mas_alta": reg.loc[reg.pct.idxmax(),'region_corta'], "region_mas_alta_pct": float(reg.pct.max()),
 "region_mas_baja": reg.loc[reg.pct.idxmin(),'region_corta'], "region_mas_baja_pct": float(reg.pct.min()),
 "electos_no_primeros": int((electos.va_primero==0).sum()),
}
with open(SALIDA + 'resumen_cifras.json', 'w', encoding='utf-8') as f:
    json.dump(cifras, f, ensure_ascii=False, indent=2)

print('Listo. Archivos en', SALIDA)
for k, v in cifras.items(): print(f'  {k}: {v}')

# --------------------------------------------------------------------------------
# VIS 03 - tramos de gasto
# Partimos la muestra en cinco tramos segun que parte del gasto de su lista
# financio cada candidatura, y promediamos su votacion dentro de cada tramo,
# separando a los que iban primeros de los que iban mas atras.
# --------------------------------------------------------------------------------
TRAMOS = ['0 a 10%', '10 a 20%', '20 a 30%', '30 a 50%', 'más de 50%']
_m = muestra.copy()
_m['tramo'] = pd.cut(_m['share_gasto'], bins=[-0.01, 10, 20, 30, 50, 100.01], labels=TRAMOS)
_g = (_m.groupby(['tramo', 'va_primero'], observed=True)
        .agg(candidaturas=('votos', 'size'), pct=('pct_votos_lista', 'mean'))
        .reset_index())
_g['grupo'] = np.where(_g['va_primero'] == 1, 'Va primero en su lista', 'Va más atrás')
_g['pct'] = _g['pct'].round(1)
_g['orden'] = _g['tramo'].map({t: i for i, t in enumerate(TRAMOS)})
_g[['tramo', 'grupo', 'candidaturas', 'pct', 'orden']].sort_values(['orden', 'grupo']) \
    .to_csv(SALIDA + 'vis_03_tramos.csv', index=False)
print('guardado: vis_03_tramos.csv')
