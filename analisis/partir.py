"""Parte cada grupo de la copia en números, de forma voraz.

Regla (hipótesis de trabajo, no comprobada): un 1 siempre empieza un número de
dos cifras (10-19); un 2 seguido de 0-6 forma 20-26; el resto de cifras y las
marcas van solos. Devuelve la lista de fichas por renglón.
"""
import sys, pathlib
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from leer_copia import leer

def partir(grupo):
    out, i = [], 0
    while i < len(grupo):
        s = grupo[i]
        nx = grupo[i+1] if i + 1 < len(grupo) else None
        if s == '1' and nx is not None and nx.isdigit():
            out.append('1' + nx); i += 2
        elif s == '2' and nx is not None and nx in '0123456':
            out.append('2' + nx); i += 2
        else:
            out.append(s); i += 1
    return out

def fichas(rutas, claro=False):
    res = []
    for r in rutas:
        for et, gs in leer(r):
            fila = []
            for g in gs:
                if g and g[0].startswith('['):
                    if claro: fila.append(g[0])
                    continue
                fila.extend(partir(g))
            res.append((r.name, et, fila))
    return res

if __name__ == '__main__':
    rutas = sorted(pathlib.Path('transcripcion').glob('copiaA_*.txt'))
    c = Counter()
    for _, _, f in fichas(rutas):
        c.update(f)
    n = sum(c.values())
    print('fichas', n, 'distintas', len(c))
    ic = sum(v*(v-1) for v in c.values())/(n*(n-1))
    print('IC', round(ic, 4))
    for k, v in sorted(c.items(), key=lambda x: -x[1]):
        print(f'{k:>4} {v:4d} {100*v/n:5.1f}')
