"""Prueba de la tabla v1 en la carta apartada (imagen 176), escrita en CLAUDE.md antes de copiarla.

Uso: python3 -I analisis/prueba_apartada.py
1) Medida automática: parte de las letras cubiertas por palabras de 3 letras o más del vocabulario
   del Quijote (el mejor reparto sin solaparse), sobre la lectura de la carta real.
2) Control negativo: lo mismo con los números barajados dentro de la carta, 1.000 veces (semilla 1579).
   El texto en claro ([qu], [Gu]) se queda en su sitio.
3) Control positivo: un trozo del Quijote con tantas letras como la carta, cifrado con la tabla
   (homófono al azar), con un 5 % de números cambiados por otros; se lee y se cuentan las palabras
   con 0 o 1 letras mal. Debe pasar del 90 %.
"""
import random, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from partir import fichas
from alinear import leer_tabla, descifrar

RAIZ = pathlib.Path(__file__).resolve().parent.parent
tabla = leer_tabla(RAIZ / 'resultados/tabla_v1.tsv')
texto = (RAIZ / 'datos/referencia/quijote_norm.txt').read_text()
vocab = {w for w in texto.split() if len(w) >= 3}
LMAX = max(len(w) for w in vocab)

def cobertura(s):
    s = re.sub('[^a-z]', '', s.lower())
    n = len(s); best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = best[i + 1]
        for L in range(3, min(LMAX, n - i) + 1):
            if s[i:i + L] in vocab:
                b = max(b, L + best[i + L])
        best[i] = b
    return best[0] / n if n else 0.0

seq = []
for _, _, fila in fichas([RAIZ / 'transcripcion/apartada_176.txt'], claro=True):
    seq += fila
real = ''.join(descifrar(seq, tabla))
c_real = cobertura(real)
print(f'Carta real: {len(re.sub("[^a-z]", "", real.lower()))} letras; cobertura {c_real:.3f}')

rng = random.Random(1579)
pos = [i for i, t in enumerate(seq) if not t.startswith('[')]
nums = [seq[i] for i in pos]
res = []
for _ in range(1000):
    rng.shuffle(nums); s2 = list(seq)
    for i, t in zip(pos, nums): s2[i] = t
    res.append(cobertura(''.join(descifrar(s2, tabla))))
res.sort()
print(f'Barajadas (1.000): mediana {res[500]:.3f}, máximo {res[-1]:.3f}; llegan a la real: {sum(r >= c_real for r in res)}')

# control positivo
inv = {}
for s, l in tabla.items():
    if l != '?' and s not in ('2e', '8-'):
        inv.setdefault(l, []).append(s)
cambia = {'v': 'u', 'j': 'x', 'k': 'c', 'w': 'u', 'ñ': 'n'}
nlet = len(re.sub('[^a-z]', '', real.lower()))
a = rng.randrange(0, len(texto) - 5000)
palabras = []; total = 0
for w in texto[a:].split()[1:]:
    w = ''.join(cambia.get(c, c) for c in w)
    if not all(c in inv for c in w):
        continue
    palabras.append(w); total += len(w)
    if total >= nlet: break
cif = [[rng.choice(inv[c]) for c in w] for w in palabras]
signos = [s for s in tabla if tabla[s] != '?']
todos = [(i, j) for i, w in enumerate(cif) for j in range(len(w))]
for i, j in rng.sample(todos, round(0.05 * len(todos))):
    cif[i][j] = rng.choice([s for s in signos if s != cif[i][j]])
ok = sum(sum(tabla[s] != c for s, c in zip(w, p)) <= 1 for w, p in zip(cif, palabras))
print(f'Control positivo: {len(palabras)} palabras, {total} letras; leídas con 0 o 1 letras mal: {ok} = {100*ok/len(palabras):.1f} %')
