# Bernardino de Mendoza's numbers cipher (London, 1578-1579)

**English** · [Español](README.es.md)

> **Status: read.** The key was rebuilt from the cipher alone and then tested on a whole letter set aside before any key was sought. With the key as it stood, **74 of the 84 words (88 %)** of that letter come out as Spanish words of the period with at most one doubtful number, and 63 (75 %) with none. None of 1,000 shuffles of its numbers gets close. **We have found no earlier reading of these ciphers.**

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these letters, almost 450 years old.

## What it is

- **Biblioteca Nacional de España, MSS/7549**: letters of **Bernardino de Mendoza**, Philip II's ambassador in London, to **Alonso de Curiel**, 1578-1579. Licence of the images according to the BNE: CC BY 4.0.
- The images are **linked, not copied** (BNE Digital viewer):

| Image | Date | Lines in cipher | Use |
|:-:|:-:|:-:|:--|
| [92]() | 27 May 1578 | 10 | working part |
| [160]() | 15 Jan 1579 | 9 | working part |
| [170]() and [171]() | 11 Feb 1579 | 18 + 2 | working part |
| [174]() and [175]() | 23 Feb 1579 | 4 + 16 | working part |
| [**176**]() | **26 Feb 1579** | **14** | **held-out letter** |
| [184]() and [185]() | 31 Mar 1579 | 2 + 29 | working part |

- The same volume holds two other ciphers (Mendoza's cipher of signs and Don Juan of Austria's). They are studied elsewhere and are not copied here.
- *CODOIN* 51 printed these letters but left the cipher blank. A note in Cyphersolver (`research/hunt_2026-12-22/print/README.md`) says the originals had not been located. MSS/7549 is not in Cyphersolver's catalogue (checked on 1 January 2027).

## The key (table v1)

Vowels and **s** have one digit each, with marked variants; the consonants are the numbers **11 to 26 in alphabetical order**.

| a | e | i | o | u/v | s | b | c | d | f | g | h | l | m | n | p | q | r | t | x | y | z |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2, 2 with a loop, z with a tail | 3, 3 with a bar, 8 with a z on top | 6, 6 with a loop | 7, 7 crossed, 7 with crossed tail | 9, 9 with a loop | 8, 8 crossed | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |

- The numbers are written together without spaces (`20222` = 20 22 2 = *p r a*). A 1 always starts a number from 11 to 19; a 2 followed by 0-6 makes 20-26.
- **que** is written in clear as *qu* with an abbreviation stroke; a few other syllables are also in clear (*Gu*, *ra*, *fo*, *Na*, *Co*, *Gi*).
- Full table with notes: [`resultados/tabla_v1.tsv`](resultados/tabla_v1.tsv). Sign inventory: [`transcripcion/signos.md`](transcripcion/signos.md).

## The held-out letter (26 February 1579), read with the key as it stood

> … al particular de … cuñado … no se ha podido saber, y a sido Dios seruido que se muriese ayer y casi supito, quien me aduirtio de esto como de otras cosas de harta ymportancia, cosa que siento mucho por la falta que me hara, aunque por mi parte no aura descuydo en aclarar el negocio el que trata … Plega a Dios tenga buen suceso, que pues se le emprenda se puede esperar que tendra buen fin, y hasta agora el es seruido de ayudar con el tienpo.

*(“… it has pleased God that he died yesterday, almost suddenly, the man who warned me of this and of other very important matters; I feel it much for the want he will be to me, though on my side there will be no neglect …”)*. Word-by-word check: [`resultados/prueba_apartada_palabras.tsv`](resultados/prueba_apartada_palabras.tsv).

## A taste of the working letters (raw reading, not yet edited)

- 15 Jan 1579: “… por las demostraciones que aquí se ven, que son bastantísimas para dar harta sospecha … porque yo no duermo en este particular, que me a costado harto trabajo.”
- 11 Feb 1579: “… dado orden con gran secreto que de ninguna manera dexen sacar del reyno … castigando a los que las lleuan y prendiendo a los yngleses que pasaren … por no tener cifra no se lo digo …”
- The clear parts of the same letters speak of *Mons. de Simier* and the coming of the Duke of Alençon to England (1579).
- Raw reading of all working lines: [`resultados/lectura_entrenamiento_v1.txt`](resultados/lectura_entrenamiento_v1.txt).

## How it was done and tested

1. Copy A by the form of each sign, line by line, in the BNE viewer (nothing downloaded): [`transcripcion/`](transcripcion/). 3,238 signs in the working part.
2. The letter of 26 Feb 1579 (image 176) was set aside by decision taken before any key was sought. It was copied only after table v1 was closed and committed (commit `add5ff3`), and its copy was frozen with SHA-256 ([`resultados/SHA256_apartada.txt`](resultados/SHA256_apartada.txt)).
3. Key search on the working part only: simulated annealing over “number → letter” tables, no word spaces, scored with a 5-gram model of the *Quijote* ([`analisis/resolver.c`](analisis/resolver.c)). Then hand checks with the contexts of each sign ([`analisis/contextos.py`](analisis/contextos.py)).
4. Test, written before the held-out letter was copied ([`analisis/prueba_apartada.py`](analisis/prueba_apartada.py), output in [`resultados/prueba_apartada_salida.txt`](resultados/prueba_apartada_salida.txt)):
   - words read with at most one doubtful number: **88.1 %** (threshold to pass: 75 %; refuted below 60 %);
   - automatic measure (share of letters covered by words of 3 or more letters): real letter **0.667**; 1,000 shuffles: median 0.230, maximum 0.336, none reaches it;
   - positive control (a *Quijote* passage enciphered with the table, 5 % of numbers changed): 98.8 % of words read.

## What is checked, inferred and not verified

- **Checked:** the copy against the images; the key on the held-out letter; the controls above.
- **Inferred:** that the “2 with a loop” and the “z with a tail” are variants of *a*, and that *26* is *z* (from *hazer*; in the held-out letter one *26* stands for *a*, in *falta*). In copy A of the working letters, “2 with a loop” was copied as *26*; from the held-out letter on they are kept apart.
- **Doubtful:** after a crossed 8 there is often an extra *i* (*sie* for *se*, *siento* as *siiento*); the crossed 8 may carry a flourish that was copied as a 6. To be checked on the images.
- **NOT VERIFIED:** who Alonso de Curiel was (a royal official in the Low Countries, according to secondary notes we have not checked); who died “ayer” in the held-out letter.
- Still to do: a blind copy B, an edited and translated reading of all the letters.

## Licence

Code: MIT ([LICENSE](LICENSE)). Text, transcriptions and results: CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)). The images belong to the Biblioteca Nacional de España.
