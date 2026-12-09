#!/usr/bin/env python3
"""Junta las corridas de producción del modelo de tres accesos (2026-12-09) en un solo archivo para el análisis.

Entradas, en la carpeta del modelo, si existen:
  corridas_peatonales.csv               PeatonalCorridasJuan    E0 y E1, días 1-15
  corridas_peatonales_matias.csv        PeatonalCorridasMatias  E0 y E1, días 16-30
  corridas_peatonales_rapida.csv        PeatonalRapidaJuan      E3 y E13, días 1-15
  corridas_peatonales_rapida_matias.csv PeatonalRapidaMatias    E3 y E13, días 16-30
y sus *_ventanas.csv. Salida: corridas_produccion_final.csv y corridas_produccion_final_ventanas.csv.
Si un (escenario, semilla) aparece dos veces (corrido en las dos máquinas), se queda el primero y avisa si difieren.

Uso: python3 juntar_corridas.py
"""
from pathlib import Path

MODELO = Path(__file__).resolve().parents[1]
FUENTES = ['corridas_peatonales', 'corridas_peatonales_matias', 'corridas_peatonales_rapida', 'corridas_peatonales_rapida_matias']


def juntar(sufijo, prefijos, salida):
    vistas, filas, dup = {}, [], 0
    for base in FUENTES:
        ruta = MODELO / f'{base}{sufijo}.csv'
        if not ruta.exists():
            continue
        n = 0
        for linea in ruta.read_text(encoding='utf-8').splitlines():
            if not linea.startswith(prefijos):
                continue
            c = linea.split(';')
            clave = (c[0], c[1], c[2])
            if clave in vistas:
                dup += 1
                if vistas[clave] != linea:
                    print(f'  AVISO: {clave} difiere entre máquinas; se usa la primera')
                continue
            vistas[clave] = linea; filas.append(linea); n += 1
        print(f'  {ruta.name}: {n} filas')
    (MODELO / salida).write_text('\n'.join(filas) + '\n', encoding='utf-8')
    print(f'  -> {salida}: {len(filas)} filas ({dup} repetidas descartadas)')


if __name__ == '__main__':
    juntar('', ('CSV_PEATONAL;', 'CSV_PEATONAL_INCOMPLETO;'), 'corridas_produccion_final.csv')
    juntar('_ventanas', ('VENTANAS_PEATONAL;',), 'corridas_produccion_final_ventanas.csv')
