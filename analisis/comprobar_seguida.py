"""Comprueba que la lectura seguida (transcripcion/lectura_seguida_v3.md) dice, letra por letra, lo mismo que la lectura
por palabras (transcripcion/lectura_v3.txt). Modelo: el comprobar_seguida.py de la carta de Curiel de 1578.

Uso: python3 -I analisis/comprobar_seguida.py . [v3|v2]   (sin versión, v3, la vigente)
En la lectura por palabras, cada palabra con {…} se cambia por lo que va entre llaves, se quitan los * y lo que va en claro ([…]).
En la seguida se quita lo que va en cursiva (en claro) y los encabezados. Después se comparan las letras (u = v, sin acentos).
"""
import re, sys, unicodedata
from pathlib import Path
T = Path(sys.argv[1] if len(sys.argv) > 1 else '.') / 'transcripcion'
V = sys.argv[2] if len(sys.argv) > 2 else 'v3'

def llano(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', s.replace('v', 'u'))

a = '\n'.join(l.split(' ', 1)[1] for l in (T / f'lectura_{V}.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#')
a = re.sub(r'-\n', '', a)
a = ' '.join(re.sub(r'^.*\{(.*)\}(.*)$', r'\1\2', p) for p in a.split())
a = re.sub(r'\[.*?\]', '', a)
b = (T / f'lectura_seguida_{V}.md').read_text(encoding='utf-8').split('\n## ', 1)[1]
b = re.sub(r'(?m)^## .*$', '', '## ' + b)
b = re.sub(r'\*[^*]+\*', '', b)
la, lb = llano(a), llano(b)
if la == lb:
    print(f'{len(la)} letras; iguales')
else:
    i = next((k for k, (x, y) in enumerate(zip(la, lb)) if x != y), min(len(la), len(lb)))
    print(f'NO iguales ({len(la)} y {len(lb)} letras); primera diferencia en la letra {i}:')
    print('  palabras:', la[max(0, i - 30):i + 30]); print('  seguida: ', lb[max(0, i - 30):i + 30])
    sys.exit(1)
