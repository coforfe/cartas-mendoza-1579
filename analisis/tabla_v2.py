"""Lee un grupo de la copia v2 con la tabla v2.  lee('2022') -> 'par'.

Reglas de partir el grupo (como en la v1): un 1 empieza siempre 11-19; un 2 seguido de 0-6 forma 20-26;
lo demás va solo; dos 6 seguidos que quedan sueltos son un solo signo, 66 = i (así 266 es 26 6 y 1266 es 12 66). «|» corta el grupo donde la regla voraz lo partiría mal. 26 sale «ª» (a o z).
"""
import re
SIGNO = re.compile(r"\[×[^\]]*\]|8c|8=|8-|7=|7x|3=|6o|9o|2e|Z|''|[0-9]|_|\|")
LETRA = {'2': 'a', '2e': 'a', 'Z': 'a', '4': 'a', '26': 'ª', '3': 'e', '3=': 'e', '8=': 'e',
         '6': 'i', '6o': 'i', '66': 'i', '7': 'o', '7=': 'o', '7x': 'o', '9': 'u', '9o': 'u',
         '8': 's', '8-': 's', '8c': 's', '11': 'b', '12': 'c', '13': 'd', '14': 'f', '15': 'g', '16': 'h',
         '17': 'l', '18': 'm', '19': 'n', '20': 'p', '21': 'q', '22': 'r', '23': 't', '24': 'x', '25': 'y',
         '1': '', '_': ''}
CLARO = {'[qu]': 'que', '[1.]': ''}

def signos(grupo):
    g = grupo.replace('?', '')
    out = SIGNO.findall(g)
    resto = SIGNO.sub('', g)
    if resto.strip('.,;'):
        raise ValueError(f'signo desconocido en {grupo!r}: {resto!r}')
    return out

def fichas(grupo):
    s = [x for x in signos(grupo) if not x.startswith('[×')]
    out, i = [], 0
    while i < len(s):
        a = s[i]; b = s[i + 1] if i + 1 < len(s) else None
        if a == '|':
            i += 1; continue
        if a == '1' and b is not None and b in '0123456789':
            out.append('1' + b); i += 2
        elif a == '2' and b is not None and b in '0123456':
            out.append('2' + b); i += 2
        elif a == "''":
            if out: out.append(out[-1])
            i += 1
        elif a == '6' and out and out[-1] == '6':
            out[-1] = '66'; i += 1
        else:
            out.append(a); i += 1
    return out

def lee(tok):
    if tok.startswith('[') and not tok.startswith('[×'):
        t = tok.rstrip('.,;')
        if t in CLARO: return CLARO[t]
        return re.sub(r'[^a-zA-Z]', '', t).lower()
    return ''.join(LETRA[f] for f in fichas(tok))

def renglones(ruta):
    """{'092.1': 'texto de la copia', ...}; los corchetes con espacios se juntan en un solo token."""
    out = {}
    for l in open(ruta, encoding='utf-8').read().splitlines():
        if not l or l[0] == '#': continue
        n, _, s = l.partition(' ')
        out[n] = s
    return out

def tokens(s):
    s = re.sub(r'\[[^\]]*\]', lambda m: ' ' + m.group(0).replace(' ', '~') + ' ', s)
    return [t for t in s.split() if t.strip('.,;')]
