"""Lee la copia A y devuelve, por renglón, la lista de grupos (cadenas de signos).

Un grupo es lo que va junto en el original, sin hueco. Cada signo es una cifra
0-9 o una marca: 8=, 8-, 7=, 7x, 3=, 2e, Z, 6o, 9o. Lo que va entre corchetes es texto
en claro y se devuelve como ['[qu]'].
"""
import re, sys, pathlib

SIGNO = re.compile(r'8=|8-|7=|7x|3=|6o|9o|2e|Z|[0-9]|_')

def signos(grupo):
    g = grupo.replace('?', '')
    out = SIGNO.findall(g)
    resto = SIGNO.sub('', g)
    if resto.strip('.,'):
        raise ValueError(f'signo desconocido en {grupo!r}: {resto!r}')
    return out

def leer(ruta):
    filas = []
    for linea in pathlib.Path(ruta).read_text(encoding='utf-8').splitlines():
        linea = linea.split('#')[0].strip()
        if not linea.startswith('L'):
            continue
        etiqueta, _, resto = linea.partition(' ')
        resto = re.sub(r'\[[^\]]*\]', lambda m: ' ' + m.group(0).replace(' ', '') + ' ', resto)
        grupos = []
        for tok in resto.split():
            if tok.startswith('['):
                grupos.append([tok.strip('.,')])
                continue
            for trozo in re.split(r'[.,]', tok):
                if trozo:
                    grupos.append(signos(trozo))
        filas.append((etiqueta, grupos))
    return filas

if __name__ == '__main__':
    from collections import Counter
    rutas = sorted(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'transcripcion').glob('copiaA_*.txt'))
    c = Counter(); ng = 0; lg = Counter()
    for r in rutas:
        for _, gs in leer(r):
            for g in gs:
                if g and g[0].startswith('['):
                    c[g[0]] += 1; continue
                ng += 1; lg[len(g)] += 1
                c.update(g)
    print('archivos:', [r.name for r in rutas])
    print('grupos:', ng, 'signos:', sum(v for k, v in c.items() if not k.startswith('[')))
    print('largo de los grupos:', sorted(lg.items()))
    for k, v in c.most_common():
        print(f'{k:>5} {v}')
