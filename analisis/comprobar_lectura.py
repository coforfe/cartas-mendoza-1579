"""Comprueba renglón a renglón que la lectura por palabras (transcripcion/lectura_v3.txt) dice lo mismo que los signos
de la copia v3 (transcripcion/copia_v3.txt) leídos con la tabla v2, y cuenta las palabras en cifra, enteras y con hueco.
Modelo: el comprobar_lectura.py de la carta de Curiel de 1578.

Uso: python3 -I analisis/comprobar_lectura.py . [v3|v2]     Escribe resultados/recuento_lectura_<versión>.txt
(sin versión, v3, la vigente: 491 de 611 palabras enteras; con v2 repite la v2: 477).

Reglas de la comparación:
- de la lectura se quitan {…} (palabra entendida), (…) (letras suplidas), * (hueco), los corchetes, la puntuación y los acentos;
- el 26 de los signos vale a o z; u y v son la misma letra; ñ es n;
- en cada renglón, cada signo con «?» debe caer en una palabra con hueco (se comprueba que haya al menos tantos * como «?»).
"""
import re, sys, unicodedata
from collections import Counter, OrderedDict
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabla_v2 import lee, tokens, renglones

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
V = sys.argv[2] if len(sys.argv) > 2 else 'v3'
T = raiz / 'transcripcion'
copia = renglones(T / f'copia_{V}.txt')
lect = renglones(T / f'lectura_{V}.txt')
CARTA = OrderedDict([('092', '27-5-1578 (imagen 92)'), ('160', '15-1-1579 (imagen 160)'), ('170', '11-2-1579 (imágenes 170-171)'),
                     ('174', '23-2-1579 (imágenes 174-175)'), ('184', '31-3-1579 (imágenes 184-185)'), ('176', '26-2-1579 (imagen 176, la apartada)')])
DE = {'092': '092', '160': '160', '170': '170', '171': '170', '174': '174', '175': '174', '184': '184', '185': '184', '176': '176'}

def llano(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^a-zª]', '', s.replace('v', 'u'))

def de_signos(s):
    return llano(''.join(lee(t) for t in tokens(s)))

def de_lectura(s):
    return llano(re.sub(r'\{.*?\}|\(.*?\)|\*', '', s))

def igual(a, b):
    patron = ''.join('[az]' if c == 'ª' else re.escape(c) for c in a)
    return re.fullmatch(patron, b) is not None

mal = []
assert list(copia) == list(lect), 'la copia y la lectura no tienen los mismos renglones'
for n in copia:
    a, b = de_signos(copia[n]), de_lectura(lect[n])
    if not igual(a, b):
        mal.append(n); print('DISTINTO', n, a, b, sep='\n  ')
    dud = copia[n].count('?')
    hue = len(re.findall(r'\S*\*\S*', lect[n]))
    if dud > hue:
        mal.append(n); print('DUDOSO SIN HUECO', n, f'{dud} signos con «?», {hue} palabras con hueco')

# Palabras: se juntan los renglones de cada carta (el guion final une la palabra con el renglón siguiente).
por_carta = OrderedDict((c, []) for c in CARTA)
for n in lect:
    por_carta[DE[n.split('.')[0]]].append(lect[n])
def palabras(lineas):
    texto = re.sub(r'-\n', '', '\n'.join(lineas))
    return [p for p in texto.split() if re.search(r'[\wª\[]', p)]
def en_claro(p):
    return not re.search(r'[a-zA-Zñ]', re.sub(r'\[.*?\]|\{.*?\}|[*().,;]', '', p))

sal = []
tot = Counter(); huecos = []; zetas = []; claras = Counter()
sal.append(f'Renglones: {len(copia)}; renglones en que la lectura y los signos no coinciden: {len(set(mal))}')
sal.append('')
sal.append('Carta | palabras en cifra | enteras | con hueco | enteras (%)')
for c, lineas in por_carta.items():
    ps = palabras(lineas)
    cif = [p for p in ps if not en_claro(p)]
    h = [p for p in cif if '*' in p]
    claras[c] = len(ps) - len(cif)
    tot['cifra'] += len(cif); tot['hueco'] += len(h)
    huecos += [f'{c}:{p.strip(".,;")}' for p in h]
    zetas += [p.strip('.,;') for p in cif if 'z' in re.sub(r'\{.*?\}', '', p).lower()]
    sal.append(f'{CARTA[c]} | {len(cif)} | {len(cif) - len(h)} | {len(h)} | {100 * (len(cif) - len(h)) / len(cif):.1f}')
ent = tot['cifra'] - tot['hueco']
sal.append(f'Total | {tot["cifra"]} | {ent} | {tot["hueco"]} | {100 * ent / tot["cifra"]:.1f}')
sin176 = [c for c in CARTA if c != '176']
sal.append('')
sal.append(f'Palabras que van enteras en claro (que, Gu, V.m., Co., fo…), no contadas arriba: {sum(claras.values())}')
sal.append('Palabras con z (todas salen del 26, que también vale a): ' + ' '.join(zetas))
sal.append('Grupos partidos a mano con «|»: ' + ' '.join(f'{n}:{t}' for n in copia for t in tokens(copia[n]) if '|' in t))
sal.append('')
sal.append('Con hueco: ' + ' '.join(huecos))
(raiz / 'resultados' / f'recuento_lectura_{V}.txt').write_text('\n'.join(sal) + '\n', encoding='utf-8')
print('\n'.join(sal))
