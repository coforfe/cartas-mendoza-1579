# La cifra de números de Bernardino de Mendoza (Londres, 1578-1579)

[English](README.md) · **Español**

> **Estado: leída.** La tabla se ha rehecho solo con la cifra y se ha probado en una carta entera apartada antes de buscar ninguna tabla. Con la tabla tal cual, **74 de las 84 palabras (88 %)** de esa carta salen como palabras castellanas de la época con un número dudoso como mucho, y 63 (75 %) sin ninguno. Ninguna de 1.000 barajadas de sus números se acerca. **No hemos encontrado ninguna lectura anterior de estas cifras.**

Es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estas cartas, de hace casi 450 años.

## Qué es

- **Biblioteca Nacional de España, MSS/7549**: cartas de **Bernardino de Mendoza**, embajador de Felipe II en Londres, a **Alonso de Curiel**, 1578-1579. Licencia de las imágenes según la BNE: CC BY 4.0.
- Las imágenes **se enlazan, no se copian** (visor de BNE Digital):

| Imagen | Fecha | Renglones en cifra | Uso |
|:-:|:-:|:-:|:--|
| [92]() | 27-5-1578 | 10 | trabajo |
| [160]() | 15-1-1579 | 9 | trabajo |
| [170]() y [171]() | 11-2-1579 | 18 + 2 | trabajo |
| [174]() y [175]() | 23-2-1579 | 4 + 16 | trabajo |
| [**176**]() | **26-2-1579** | **14** | **carta apartada** |
| [184]() y [185]() | 31-3-1579 | 2 + 29 | trabajo |

- El mismo tomo tiene otras dos cifras (la de signos de Mendoza y la de don Juan de Austria). Se estudian aparte y aquí no se copian.
- La *CODOIN* 51 imprimió estas cartas dejando la cifra en blanco. Una nota de Cyphersolver (`research/hunt_2026-12-22/print/README.md`) dice que no se habían localizado los originales. MSS/7549 no está en el catálogo de Cyphersolver (comprobado el 1-1-2027).

## La tabla (v1)

Las vocales y la **s** llevan una cifra cada una, con variantes marcadas; las consonantes son los números **del 11 al 26 por orden alfabético**.

| a | e | i | o | u/v | s | b | c | d | f | g | h | l | m | n | p | q | r | t | x | y | z |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2, 2 con lazo, z con cola | 3, 3 con raya, 8 con trazo de z | 6, 6 con lazo | 7, 7 cruzado, 7 con el rabo cruzado | 9, 9 con lazo | 8, 8 atravesado | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |

- Los números van juntos, sin huecos (`20222` = 20 22 2 = *p r a*). Un 1 siempre empieza un número del 11 al 19; un 2 seguido de 0-6 forma del 20 al 26.
- **que** va en claro, como *qu* con raya de abreviatura; hay pocas sílabas más en claro (*Gu*, *ra*, *fo*, *Na*, *Co*, *Gi*).
- Tabla completa con notas: [`resultados/tabla_v1.tsv`](resultados/tabla_v1.tsv). Inventario de signos: [`transcripcion/signos.md`](transcripcion/signos.md).

## La carta apartada (26-2-1579), leída con la tabla tal cual

> … al particular de … cuñado … no se ha podido saber, y a sido Dios seruido que se muriese ayer y casi supito, quien me aduirtio de esto como de otras cosas de harta ymportancia, cosa que siento mucho por la falta que me hara, aunque por mi parte no aura descuydo en aclarar el negocio el que trata … Plega a Dios tenga buen suceso, que pues se le emprenda se puede esperar que tendra buen fin, y hasta agora el es seruido de ayudar con el tienpo.

Comprobación palabra a palabra: [`resultados/prueba_apartada_palabras.tsv`](resultados/prueba_apartada_palabras.tsv).

## Una muestra de las cartas de trabajo (lectura en bruto, sin editar)

- 15-1-1579: «… por las demostraciones que aquí se ven, que son bastantísimas para dar harta sospecha … porque yo no duermo en este particular, que me a costado harto trabajo.»
- 11-2-1579: «… dado orden con gran secreto que de ninguna manera dexen sacar del reyno … castigando a los que las lleuan y prendiendo a los yngleses que pasaren … por no tener cifra no se lo digo …»
- Las partes en claro de esas cartas hablan de *Mons. de Simier* y de la venida del duque de Alençon a Inglaterra (1579).
- Lectura en bruto de todos los renglones de trabajo: [`resultados/lectura_entrenamiento_v1.txt`](resultados/lectura_entrenamiento_v1.txt).

## Cómo se hizo y se comprobó

1. Copia A por la forma de cada signo, renglón a renglón, en el visor de la BNE (sin descargar nada): [`transcripcion/`](transcripcion/). 3.238 signos en la parte de trabajo.
2. La carta del 26-2-1579 (imagen 176) se apartó antes de buscar ninguna tabla. Se copió solo después de cerrar la tabla v1 con commit (`add5ff3`), y su copia se congeló con SHA-256 ([`resultados/SHA256_apartada.txt`](resultados/SHA256_apartada.txt)).
3. Búsqueda de la tabla solo con la parte de trabajo: recocido simulado sobre tablas «número → letra», sin espacios, puntuado con un modelo de 5 letras del *Quijote* ([`analisis/resolver.c`](analisis/resolver.c)). Después, revisión a mano con los contextos de cada signo ([`analisis/contextos.py`](analisis/contextos.py)).
4. Prueba, escrita antes de copiar la carta apartada ([`analisis/prueba_apartada.py`](analisis/prueba_apartada.py); salida en [`resultados/prueba_apartada_salida.txt`](resultados/prueba_apartada_salida.txt)):
   - palabras leídas con un número dudoso como mucho: **88,1 %** (pasa con el 75 %; se refuta por debajo del 60 %);
   - medida automática (parte de las letras cubiertas por palabras de 3 letras o más): carta real **0,667**; 1.000 barajadas: mediana 0,230, máximo 0,336, ninguna llega;
   - control positivo (un trozo del *Quijote* cifrado con la tabla y un 5 % de números cambiados): 98,8 % de las palabras leídas.

## Comprobado, inferido y NO VERIFICADO

- **Comprobado:** la copia frente a las imágenes; la tabla en la carta apartada; los controles de arriba.
- **Inferido:** que el «2 con lazo» y la «z con cola» son variantes de la *a*, y que el *26* es la *z* (por *hazer*; en la carta apartada un *26* vale *a*, en *falta*). En la copia A de las cartas de trabajo el «2 con lazo» se copió como *26*; desde la carta apartada se separan.
- **Dudoso:** tras un 8 atravesado sale a menudo una *i* de más (*sie* por *se*, *siiento* por *siento*); puede que el 8 atravesado lleve un rasgo que se copió como 6. Hay que mirarlo en las imágenes.
- **NO VERIFICADO:** quién era Alonso de Curiel (un oficial del rey en Flandes, según notas secundarias que no hemos comprobado); quién murió «ayer» en la carta apartada.
- Queda por hacer: una copia B a ciegas y una lectura editada y traducida de todas las cartas.

## Licencia

Código: MIT ([LICENSE](LICENSE)). Textos, transcripciones y resultados: CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)). Las imágenes son de la Biblioteca Nacional de España.
