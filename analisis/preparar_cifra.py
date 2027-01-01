"""Escribe la copia partida en números en el formato de buscar_tabla.

Uso: python3 -I analisis/preparar_cifra.py salida.txt [archivos...]
[qu] va como letras fijas «=q =u»; con QUE=1, como «=q =u =e» (la raya de
abreviatura encima de la q se lee «que»). Otro texto en claro y «_» cortan («??»).
"""
import os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from partir import fichas

salida = sys.argv[1]
rutas = [pathlib.Path(p) for p in sys.argv[2:]] or sorted(pathlib.Path('transcripcion').glob('copiaA_*.txt'))
with open(salida, 'w') as f:
    for nombre, et, fila in fichas(rutas, claro=True):
        toks = []
        for t in fila:
            if t == '[qu]' or t == '[Gu]':
                toks += (['=q', '=u'] + (['=e'] if os.environ.get('QUE') == '1' else [])) if t == '[qu]' else ['=g', '=u']
            elif t.startswith('[') or t == '_':
                toks.append('??')
            else:
                toks.append('n' + t if t[0].isdigit() else t)
        f.write(nombre.replace('copiaA_', '').replace('.txt', '') + et + ' ' + ' '.join(toks) + '\n')
print('escrito', salida)
