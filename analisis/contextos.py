"""Enseña cada aparición de un signo con las letras de alrededor, para revisar la tabla a mano.

Uso: python3 -I analisis/contextos.py tabla.tsv signo [signo...]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from partir import fichas
from alinear import leer_tabla, descifrar

tabla = leer_tabla(sys.argv[1])
rutas = sorted(pathlib.Path('transcripcion').glob('copiaA_*.txt'))
seq = []; donde = []
for nombre, et, fila in fichas(rutas, claro=True):
    for t in fila:
        seq.append(t); donde.append(nombre[7:10] + et)
letras = descifrar(seq, tabla)
for s in sys.argv[2:]:
    idx = [i for i, t in enumerate(seq) if t == s]
    print(f'== {s} ({len(idx)} veces, ahora «{tabla.get(s, "?")}»)')
    for i in idx:
        a = ''.join(letras[max(0, i-6):i]); b = ''.join(letras[i+1:i+7])
        print(f'   {donde[i]:>9} {a:>14} [{letras[i]}] {b}')
