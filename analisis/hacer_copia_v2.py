"""Hace la copia v2: la copia A (y la apartada) con los cambios vistos al volver a mirar las imágenes
el 1-1-2027 (tarde), cada uno con su motivo. Las copias A y la apartada no se tocan.

Uso: python3 -I analisis/hacer_copia_v2.py
Escribe transcripcion/copia_v2.txt y transcripcion/cambios_v2.tsv.

Signos nuevos de la v2 (ver transcripcion/signos.md):
  8c      8 con un rabo pegado arriba que parece un 6 (en la copia A, «86» junto). Vale s.
  [×36]   signos con la marca de anulado del secretario («//» debajo); no se leen.
  17''    las dos rayitas encima de un signo doblan la letra (ll, ff).
  2|19    la raya vertical solo dice cómo se parte el grupo, cuando la regla voraz lo partiría mal (21 9).
"""
import re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
T = RAIZ / 'transcripcion'

OCHO = '8 con la raya recta (8-) o sin rasgo, no ȣ; la palabra pide s'
OCHO_E = 'es ȣ (8 con trazo de z), no 8-; la palabra pide e'
RABO = '«86» junto: es el 8 con rabo (8c), una s; la v2 lo escribe 8c'
SUELTO = 'el 6 va suelto, no pegado al 8: es s + i'
ANULA = 'el secretario puso «//» debajo: signo anulado'
DOBLE = 'las dos rayitas encima doblan la letra'
PARTE = 'el grupo se parte 2 19 (a n), no 21 9'
GU = '«Gu» en claro, como en las imágenes 175 y 184; se ve en grande'
REGLA = 'regla de la v2: «86» junto en la copia A es el 8 con rabo (8c), una s; renglón no vuelto a mirar'
SIETE = 'es 7 cruzado (7x), no 3 con raya'

# (carta, renglón, renglón v2, motivo). Lo que no está aquí se copia tal cual de la copia A.
CAMBIOS = [
 ('092', 'L1', '[Gu] 18 3 8=8 12 [×36] 226 9 3=. 8 7. 11 223. 8 17 8-2 17 66 23 22 8=.', GU + '; ' + ANULA + ' (3 y 6 de «1236»); ' + OCHO),
 ('092', 'L2', '25129 3 22 13 26. 25 127. 18 7x 23 3 19 16 7= Z9 6. 82 13 7=', 'tras 18 va un 7 cruzado (7x), no 8='),
 ('092', 'L3', '20722 7= 23 222. 8- 197 38 207 8c6 20173 8- Z 12 26 22.', 'falta un 2 antes del punto («222.»); ' + OCHO + '; ' + RABO),
 ('092', 'L4', '17 7. 19 6 172 129 8= 22 13 Z 8 6o 197 3 8c 12 7= 19 13.', RABO),
 ('092', 'L6', '9 1216 28 9 8= 123 8-. [V.m.] 183 2 96 8-8=. Z 219', OCHO),
 ('092', 'L7', '6o 3 19 8 8= 2 13 3= 223 18 6 23 66 22. 25 20 6o 22 [qu]', 'el primero de «8= 8=» es un 8 sin rasgo'),
 ('092', 'L8', '129 3 19 23 Z. 20 2 22 26 [qu] 83 162 16 26 3 19 8= 17', 'no hay 9 antes de «qu»: era el rasgo de la q'),
 ('092', 'L9', '7 17 7= [qu]. 8-8= 20 9 126 3 22 8=. 25 7= 17 8= 8 12 22', OCHO),
 ('160', 'L2', '17 3= 209 3 13 8= 2022 7x 9 Z 22, 18 Z 17. 192 13 Z. 8 6 19 7x 3 8- 20 7x 22.', SIETE + ' (tres veces); ' + SUELTO + '; ' + OCHO),
 ('160', 'L4', '11Z8 23Z19. 23 6o 8 6 18 Z 8c. 20 26 222. 13 Z 22 Z 22 23 Z. 8 7x 8- 203.', 'falta una z con lazo en «23Z19»; ' + SUELTO + '; ' + RABO + '; ' + OCHO),
 ('160', 'L6', 'Z17 159 192, 22 9 2519 13Z13. 19 7x 13 9 13 7x. 8 6 19 7x [qu] Z13 9 6 3 22 23 3=', SUELTO),
 ('160', 'L7', '13 3= 17 7x [qu] Z 25. 20 Z 8-2 20 7x 22 [qu] 25 7x 19 7x 139 322 18 7x 3= 19 3 8- 23 3=', OCHO),
 ('160', 'L8', '20 Z 22 236 129 17 Z 22. [qu] 18 [×7x] 3 2. 12 7x 8 23 Z 13 7. Z 22 23 7x 23 22 Z', ANULA),
 ('170', 'L1', '3= 8=? 23 Z [Ci.]. 2 1326 13 7x 7 22 13 3 19. 12 7= 19 15 22 Z 19. 8 3= 12 22 3', 'el segundo signo parece ȣ; la palabra pide s: dudoso'),
 ('170', 'L2', '12 23 7x. [qu]. 133 19 6 19 159 19 Z. 18 Z 19 3= 222. 13 3= 24 319. 82.', 'es 3 con raya (3=), no ȣ'),
 ('170', 'L3', '12 2|22. 13317. 22 3= 25 19 7x. 9 6 23 9 Z 17\'\' 2 8, 19 6o 12 7x 8- Z 19 66', DOBLE + '; ' + OCHO + '; el grupo «222» se parte 2 22 (a r, sacar), no 22 2'),
 ('170', 'L5', '[qu]. 17 Z 8c. 17\'\' 3 9Z19. 25. 2022 3 19 13 6 3= 19 13 7x Z 17 7= 8. 2519', RABO + '; ' + DOBLE),
 ('170', 'L6', '15173 8- 3= 8c [qu] 20Z 82 22319 319 [qu], [qu] 3 8 20 3= 22 8- 9. Z', OCHO + '; ' + RABO + '; faltaba «319» antes de «qu»'),
 ('170', 'L7', '12 6 7x 19 13 3= 19 [Ga]. 25 133 17 7x8 [qu]. Z 2196 23 6o 3 19 3= 19. 1', 'no hay 9 antes de «qu»: era el rasgo de la q'),
 ('170', 'L9', '219 219 13 3= 9 3= 22 Z 8-. 26 2022 6 3 23 Z [fo]. 26 17 7x 8. 15 Z 19.', OCHO),
 ('170', 'L10', '23 3= 83 8c, 25 8= 17 83 22 9 6 12 66 7x [qu]. 16 Z 26 3. 223 139 126', RABO),
 ('170', 'L11', '319 13 7x 23 7 13 7 8 17 7 8. 133 18 Z 8c. 2|17 133 [Na]. 9. 18, 83 17 7x.', OCHO + '; ' + RABO + '; el grupo «217» se parte 2 17 (a l), no 21 7'),
 ('170', 'L12', 'Z 96 8c 3. [qu]. Z 919 9 [qu]. 173 8c 12 22 69 7x 207 22 19 7= 233 19 3= 22', 'el primer signo es z con lazo, no 3=; ' + RABO),
 ('170', 'L13', '126 14 22 Z 19 7x 83 17 7x 136 15 7. 25. Z 19 8 66 18 3 8 18 7x [qu] 17 2 8-', OCHO),
 ('170', 'L14', '23 22 Z 1826 82 [qu] [Ga] 319 11 6 7x Z 122 8 66 186 [×20] 22 7x 19 7= 2|19.', 'el 8 no lleva rasgo; ' + ANULA + ' (el 20); el último grupo se parte 2 19 (a n), no 21 9'),
 ('170', 'L16', 'Z172 [Co]. [qu] 25 7x 23 22 Z 232 9 26?. 12 7x 19 [fo]. [qu]. 173. 23 7x 18 Z', 'el signo bajo la mancha parece 26, no 7=: dudoso'),
 ('170', 'L18', '19 Z 9 6 7x 8=?. 8 9o 25 7 8c. . 25 8 6 25 7x. 197 3= 8 239. 9o 6 3= 22 Z', RABO + ' (suyos); ' + SUELTO + ' (si); el signo tras «nauio» parece ȣ y la palabra pide s: dudoso'),
 ('171', 'L2', '22 13 66 13 7x 236 3= 19 20 7x 3 19 3= 17\'\' 7x', DOBLE),
 ('174', 'L1', '3= 19 7x 23 22 28 16 3 Z 8- 6 8c 26 13 7. 17 Z [qu] 1226 8 66 186 22 7x. 26', 'el primer signo es 3 con raya, no ȣ; ' + RABO),
 ('174', 'L2', '163 12 16 7x 2 21 [×6o] 96. [qu] 19 7x 2 8- 6o 13 7x 127 8c Z 13 8= 25 18,', ANULA + ' (el 6o); tras 13 va 7x, no z; ' + RABO),
 ('174', 'L4', '19 8= 22 7x [qu] 17\'\' 8= 9o Z 9 26. 207 22 8 8= 22 8 7= 17 7x 8= 17 13 8=.', DOBLE + '; «8= Z» es «8 7=» (so-lo)'),
 ('175', 'L1', '17 7x 8 2022 8= 8c 3= 19 233 8-. [qu] 17 3= 26 19 16 3= 12 16 7x, 25_', RABO + '; ' + OCHO),
 ('175', 'L2', '169. 9o 6 3= 222. 3 8 23 Z 13 7x 23 2|19 133 8c 129 25 13 Z 13 7_', PARTE + '; ' + RABO),
 ('175', 'L3', 'Z 13 9o 8= 22 23 66 22. 26 [Gu]. Z 2022 8= 23 7=? 8 3= 192 9o 6 7x 8c_', RABO),
 ('175', 'L4', '[qu] 20 7x 138 17\'\' 3. 16 Z 23 3= 22 Z 17 15 9o 19 Z 179 22 17 26. 8 6 19', DOBLE + '; ' + SUELTO),
 ('175', 'L5', '[×3=] 18 8= 172 16 9o 9 66 8= 22 Z 19 132 13 7x [qu] 8 17 118 17\'\' Z 12 7x?', ANULA + ' (el primer 3=); ' + DOBLE),
 ('175', 'L6', '267 13 8= 266 22 179 8= 15 7x 127 18 8= 17\'\' 3 15 7x Z 2196. Z [Co]. [qu]', DOBLE),
 ('175', 'L7', '23222 2326 9Z 237 18 Z 22 26 8c 9o 11 9 8= 17 23 26. 25 [qu] 20 7x 2_', RABO + '; es 11 (b), no 12'),
 ('175', 'L8', '23 Z 122 9o 8 26. 19 7x 207 13 66 Z. 9 7x 17 9o 8= 22 8- 6 19 [×36] [×8] 3. 1_', SUELTO + '; ' + ANULA + ' (36 y 8)'),
 ('175', 'L9', '9 6o 7 8 8= 9o 25 7x 8 25 207 22 26 8- 8= 159 2226 17 8. 17 Z [Co] [qu]', OCHO),
 ('175', 'L13', '3 19 20 7x 23 22 Z 23 2|19 13 7= 17 7x 209 8 8 3= 19 317 20 7x 127 [qu] 16_', PARTE),
 ('184', 'L1', '16 26 19 18 3=? 136 12 16 7x [qu] [Gu]. 25 12 7x 19 189 12 16 26 222. 26 7x', 'tras 12 va 7x, no z'),
 ('185', 'L1', '15 17 3= 8- 3 8c 26 189 14 3 23 3= 8 6 16 7 9o 66 8= 22 3 13 3= 13 Z?', RABO + ' (yngleses); ' + SUELTO + ' (si)'),
 ('185', 'L2', '17\'\' 3= 8 12 26 206 23 4 19 13 3 172 18 3= 8 18 26 19 26 12 6o 7x 199', DOBLE + '; ' + OCHO + ' (mesma)'),
 ('185', 'L5', "26 2196 9o 19 11 4 Z 26 17'' 3 22 7x 4 19 14 13 8= 8= 4 2196", 'la copia A anota «\'\'» encima del 17: ' + DOBLE),
 ('185', 'L15', "19 7x 133 24 3= 133 23 7x 22 19 26 22 4 203 136 17'' 3= 189 25 3= 4", 'la copia A anota «\'\'» encima del 17: ' + DOBLE + ' (pedille)'),
 ('176', 'L2', '19 Z 13 7x 13 3= 20 Z 8=? 12 Z 8c 7x 19 7 8c 3 16 Z 207 136 13 Z 8 Z', '«8- 6» es un 8 con rabo pegado (8c), dos veces'),
 ('176', 'L3', '11 3= 22. 25 Z 8 6 13 7x 13 6o 7x 8 8c 3= 229 6 13 Z. [qu] 83 189 22 6 3=', '«8- 6» de «sieruida» es 8 con rabo pegado (8c); el «8 6» de «sido» sigue suelto'),
 ('176', 'L4', '8 3= Z 25 3= 22 25 12 Z 8- 6 8c 9 20 6 23 7x 2196 3= 19 18 3= Z 13 9.', 'el segundo «8- 6» es 8 con rabo pegado (8c); el primero, s + i suelta'),
]

ORDEN = ['092', '160', '170', '171', '174', '175', '184', '185', '176']
FECHA = {'092': '27-5-1578', '160': '15-1-1579', '170': '11-2-1579', '171': '11-2-1579', '174': '23-2-1579',
         '175': '23-2-1579', '184': '31-3-1579', '185': '31-3-1579', '176': '26-2-1579 (apartada)'}

def renglones(nombre):
    f = T / (f'copiaA_{nombre}.txt' if nombre != '176' else 'apartada_176.txt')
    out = {}
    for l in f.read_text(encoding='utf-8').splitlines():
        c = l.split('#')[0].strip()
        if c.startswith('L'):
            et, _, resto = c.partition(' ')
            out[et] = resto.strip()
    return out

JUNTO = re.compile(r'(?<![12])(8[-=]?)6(?!o)')

def rabo(s):
    """En un renglón no repasado, «86» escrito junto pasa a 8c (regla de la v2). Devuelve (nuevo, n)."""
    partes, n = [], 0
    for tok in s.split(' '):
        if tok.startswith('['):
            partes.append(tok); continue
        nuevo, k = JUNTO.subn('8c', tok)
        partes.append(nuevo); n += k
    return ' '.join(partes), n

def main():
    cambios = {(c, r): (nuevo, m) for c, r, nuevo, m in CAMBIOS}
    usados = set()
    lineas = ['# Copia v2 de la cifra de números de MSS/7549, 1-1-2027. Sale de analisis/hacer_copia_v2.py.',
              '# Signos: ver transcripcion/signos.md. 8c = 8 con rabo; [×..] = anulado; \'\' = letra doble; | = cómo se parte el grupo.']
    tsv = ['carta\trenglón\tantes\tahora\tmotivo']
    for c in ORDEN:
        lineas.append(f'# Imagen {int(c)} ({FECHA[c]})')
        for r, s in renglones(c).items():
            if (c, r) in cambios:
                nuevo, m = cambios[(c, r)]; usados.add((c, r))
            else:
                nuevo, k = rabo(s)
                m = REGLA if k else ''
            if nuevo != s:
                tsv.append(f'{c}\t{r}\t{s}\t{nuevo}\t{m}')
            lineas.append(f'{c}.{r[1:]} {nuevo}')
    falta = set(cambios) - usados
    assert not falta, falta
    (T / 'copia_v2.txt').write_text('\n'.join(lineas) + '\n', encoding='utf-8')
    (T / 'cambios_v2.tsv').write_text('\n'.join(tsv) + '\n', encoding='utf-8')
    print(f'{len(tsv) - 1} renglones cambiados; copia_v2.txt con {sum(1 for l in lineas if not l.startswith("#"))} renglones')

if __name__ == '__main__':
    main()
