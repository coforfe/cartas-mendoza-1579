"""Aplica una tabla «signo -> letra» a la copia y enseña, renglón a renglón, los números y las letras.

Uso: python3 -I analisis/alinear.py tabla.tsv [archivos de la copia...]
tabla.tsv: «signo<TAB>letra» por línea (# para notas). [qu] se lee «que».
Un signo que no está en la tabla sale como «?».
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from partir import fichas

def leer_tabla(ruta):
    t = {}
    for l in pathlib.Path(ruta).read_text(encoding='utf-8').splitlines():
        l = l.split('#')[0].rstrip()
        if not l.strip():
            continue
        p = l.split('\t')
        t[p[0].strip()] = p[1].strip() if len(p) > 1 else '?'
    return t

CLARO = {'[qu]': 'que', '[Gu]': 'gu', '[Ga]': 'ga', '[Na]': 'na', '[na]': 'na', '[Co]': 'co',
         '[ra]': 'ra', '[fo]': 'fo', '[Gi]': 'gi', '[1.]': '.'}

def descifrar(fila, tabla):
    out = []
    for t in fila:
        if t.startswith('['):
            out.append(CLARO.get(t, '[' + t[1:-1] + ']').upper())
        elif t == '_':
            out.append('_')
        else:
            out.append(tabla.get(t, '?'))
    return out

if __name__ == '__main__':
    tabla = leer_tabla(sys.argv[1])
    rutas = [pathlib.Path(p) for p in sys.argv[2:]] or sorted(pathlib.Path('transcripcion').glob('copiaA_*.txt'))
    for nombre, et, fila in fichas(rutas, claro=True):
        letras = descifrar(fila, tabla)
        print(f'{nombre[7:10]} {et:>4}  ' + ''.join(letras))
