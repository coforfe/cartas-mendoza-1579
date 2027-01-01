"""Copia v3 de la cifra de números: la copia v2 con los signos de las imágenes 184-185 vueltos a mirar en la imagen.

Uso: python3 -I analisis/hacer_copia_v3.py .
Lee transcripcion/copia_v2.txt (no la cambia) y escribe transcripcion/copia_v3.txt y transcripcion/cambios_v3.tsv.

Cada cambio dice qué signos se ven en el papel y por qué. Solo se corrige lo que se ve en la imagen del visor de la BNE
(MSS/7549, imágenes 184 y 185, 1-1-2027), no lo que pide el sentido. Los signos que siguen dudosos se dejan como estaban:
por ejemplo, en 185.6 «3= 8=» (eeta, se esperaría esta) y en 185.22 el último 8= (ee-criuiere), porque en el papel se ve
la ȣ (e) y no el 8 con raya (s); y en 185.22 el «86» de ocasion, porque no se ve si el 6 va suelto o pegado.
"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
T = raiz / 'transcripcion'

CRUZ = 'el 8 está cerrado y lo cruza la raya recta (8-, s); no tiene la cabeza abierta de la ȣ (e)'
# (renglón, signos en la v2, signos en la v3, motivo)
CAMBIOS = [
    ('184.1', '18 3=? 136', '18 3 136',
     'tras el 18 se ve un 3 claro (e); la duda de la copia A no se sostiene en la imagen'),
    ('184.2', '21 Z 6 Z? 23', '21 9o 6o 23',
     'tras el 21 va un 9 con su rabillo (9o, u), no una Z; lo que la copia A leyó «Z?» es el rabillo del 6 (6o, i)'),
    ('185.6', '317 8= 8 22', '317 8- 8= 22',
     'el primer 8 lo cruza la raya recta (8-, s); el segundo tiene la cabeza abierta de la ȣ (e): la copia A los trocó'),
    ('185.8', '3= 3 20 7x', '8- 3 20 7x',
     'el primer signo es un 8 cerrado con raya (8-, s), no el 3 abierto por la izquierda que va a su lado'),
    ('185.10', '8= 8= 8 226', '8- 8- 8= 226',
     'los dos primeros 8 están cerrados y cruzados por la raya recta (8-, s); el tercero tiene la cabeza abierta de la ȣ (e)'),
    ('185.13', '3 8= 8= 8 [qu]', '3 8- 8= 8 [qu]',
     'de los tres 8, el primero es igual que el tercero, cerrado y con raya (8-, s); solo el segundo tiene la cabeza abierta de la ȣ'),
    ('185.16', '22 23 8', '22 23 8=',
     'el último signo del renglón tiene la cabeza abierta de la ȣ (e); no es el 8 cerrado'),
    ('185.20', '8= [qu] 26', '8- [qu] 26', 'el 8 antes de [qu]: ' + CRUZ),
    ('185.25', '25 13 66', '25 23 66',
     'el signo antes de 66 empieza con el trazo curvo del 2, como el 25 de su izquierda, no con el 1 recto de 137: es 23'),
    ('185.25', '8c 26 1_', "8c 26 17'' 3=",
     "al final del renglón se ven enteros un 17 con las dos rayitas encima ('') y un 3 con raya; la copia A solo vio el 1"),
    ('185.27', '16 7x 8= 26', '16 7x 8- 26', 'el 8 tras 16 7: ' + CRUZ),
    ('185.27', '14 3= 2_', '14 3= 22 3',
     'al final del renglón se ven enteros el 22 y un 3; la copia A solo vio el primer 2'),
    ('185.28', '19 13 3= 8 13', '19 23 3= 8 13',
     'el segundo signo empieza con el trazo curvo del 2, como el 26 del mismo renglón, no con el 1 recto de 13: es 23'),
]

lineas = (T / 'copia_v2.txt').read_text(encoding='utf-8').splitlines()
pos = {l.split(' ', 1)[0]: i for i, l in enumerate(lineas) if l and not l.startswith('#')}
filas = ['carta\trenglón\tantes\tahora\tmotivo']
for n, antes, ahora, motivo in CAMBIOS:
    i = pos[n]
    clave, signos = lineas[i].split(' ', 1)
    assert signos.count(antes) == 1, f'{n}: «{antes}» no está una sola vez en «{signos}»'
    nuevo = signos.replace(antes, ahora)
    carta, r = n.split('.')
    filas.append(f'{carta}\tL{r}\t{signos}\t{nuevo}\t{motivo}')
    lineas[i] = f'{clave} {nuevo}'

assert lineas[0].startswith('# Copia v2')
lineas[0] = ('# Copia v3 de la cifra de números de MSS/7549, 1-1-2027. Sale de analisis/hacer_copia_v3.py: '
             'la v2 con 184-185 vueltas a mirar en la imagen.')
(T / 'copia_v3.txt').write_text('\n'.join(lineas) + '\n', encoding='utf-8')
(T / 'cambios_v3.tsv').write_text('\n'.join(filas) + '\n', encoding='utf-8')
print(f'{len(CAMBIOS)} cambios en {len({c[0] for c in CAMBIOS})} renglones; escritos copia_v3.txt y cambios_v3.tsv')
