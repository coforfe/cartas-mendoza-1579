# Bernardino de Mendoza's numbers cipher (London, 1578-1579)

**English** · [Español](README.es.md)

> **Status: read.** The key was rebuilt from the cipher alone and then tested on a whole letter set aside before any key was sought. With the key as it stood, **74 of the 84 words (88 %)** of that letter come out as Spanish words of the period with at most one doubtful number, and 63 (75 %) with none. None of 1,000 shuffles of its numbers gets close.
> **All six letters** are now read word by word, in Spanish and English: **491 of the 611 words in cipher (80.4 %) come out whole**; the other 120 have at least one supplied, corrected or doubtful letter. A program checks that the reading comes from the signs. **We have found no earlier reading of these ciphers.**

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these letters, almost 450 years old.

## What it is

- **Biblioteca Nacional de España, MSS/7549**: letters of **Bernardino de Mendoza**, Philip II's ambassador in London, to **Alonso de Curiel**, 1578-1579. Licence of the images according to the BNE: CC BY 4.0.
- The images are **linked, not copied** (BNE Digital viewer):

| Image | Date | Lines in cipher | Use |
|:-:|:-:|:-:|:--|
| [92](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=92) | 27 May 1578 | 10 | working part |
| [160](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=160) | 15 Jan 1579 | 9 | working part |
| [170](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=170) and [171](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=171) | 11 Feb 1579 | 18 + 2 | working part |
| [174](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=174) and [175](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=175) | 23 Feb 1579 | 4 + 16 | working part |
| [**176**](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=176) | **26 Feb 1579** | **14** | **held-out letter** |
| [184](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=184) and [185](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=185) | 31 Mar 1579 | 2 + 29 | working part |

- The same volume holds two other ciphers (Mendoza's cipher of signs and Don Juan of Austria's). They are studied elsewhere and are not copied here.
- *CODOIN* 51 prints **two** of these letters, only their clear parts, without the cipher. They are the letter of 15 January 1579 (pp. 204-205; the OCR text has no note of the cipher) and the letter of 23 February 1579, under the heading "Londres 25 de febrero de 1579" (pp. 211-212, with the note "Sigue en cifra un párrafo bastante largo"). The clear text before and after the cipher is the same as in MSS/7549, and the manuscript clearly has "Londres 23 de hebrero 1579". It does not have the letters of 27 May 1578, 11 February 1579 or 26 February 1579. Cyphersolver pointed this out ([issue #5997](https://github.com/dbourdeau/cyphersolver/issues/5997)), and we checked it on 1 January 2027 in the Internet Archive OCR text ([`coleccindedocu51madruoft`](https://archive.org/details/coleccindedocu51madruoft)), not on the page images. We wrongly said here before that it printed them all. A note in Cyphersolver (`research/hunt_2026-12-22/print/README.md`) says the originals had not been located. MSS/7549 is not in Cyphersolver's catalogue (checked on 1 January 2027).
- **Printed proof of the key**, pointed out by Cyphersolver (issue #5997). *CODOIN* 91 prints two deciphered letters of Mendoza (Simancas, Estado, leg. 832):
  - p. 332, to the king, London, 8 February 1579 (f. 14): "Casimiro hizo decir á la Reina que yo trataba con Mos de la Mota procurase tomarle á su vuelta". Our letter of 23 February 1579 says the same in lines 175.5-7, and so does the letter of 11 February;
  - pp. 347-350, to Zayas, London, 26 February 1579 (f. 19): a man who worked in Walsingham's office died within two days, "lo cual he sentido en extremo". This is the death in our held-out letter of the same day.
  - Checked by us on 1 January 2027 in the Internet Archive OCR text ([`coleccindedocu91madruoft`](https://archive.org/details/coleccindedocu91madruoft)), not on the page images.

## Reading of the six letters (copy v3, table v2)

- Word-by-word reading, line by line: [`transcripcion/lectura_v3.txt`](transcripcion/lectura_v3.txt). Continuous reading in Spanish: [`transcripcion/lectura_seguida_v3.md`](transcripcion/lectura_seguida_v3.md). The v2 files are kept: [`lectura_v2.txt`](transcripcion/lectura_v2.txt), [`lectura_seguida_v2.md`](transcripcion/lectura_seguida_v2.md). English translation: [`transcripcion/lectura_en.md`](transcripcion/lectura_en.md).
- Rule: any letter supplied, corrected or doubtful makes its word a **gap** (marked `*`). Words written wholly in clear (*que*, *Gu.*, *V.m.* …) are not counted: 78 of them.
- [`analisis/comprobar_lectura.py`](analisis/comprobar_lectura.py) checks, line by line, that the reading gives the same letters as the signs of copy v3 read with table v2 (0 lines differ), and counts the words: [`resultados/recuento_lectura_v3.txt`](resultados/recuento_lectura_v3.txt). Command: `python3 -I analisis/comprobar_lectura.py .` (and the same with `comprobar_seguida.py`); on their own they read v3. With `v2` as second argument they repeat v2 (477 whole words). [`analisis/comprobar_seguida.py`](analisis/comprobar_seguida.py) checks that the continuous reading says, letter by letter, the same as the word reading (2,490 letters, equal).

| Letter | Words in cipher | Whole | With a gap | Whole (%) |
|:--|:-:|:-:|:-:|:-:|
| 27 May 1578 (image 92) | 60 | 53 | 7 | 88.3 |
| 15 Jan 1579 (image 160) | 53 | 53 | 0 | 100.0 |
| 11 Feb 1579 (images 170-171) | 129 | 118 | 11 | 91.5 |
| 23 Feb 1579 (images 174-175) | 113 | 86 | 27 | 76.1 |
| 31 Mar 1579 (images 184-185) | 173 | 116 | 57 | 67.1 |
| 26 Feb 1579 (image 176, held out) | 83 | 65 | 18 | 78.3 |
| **Total** | **611** | **491** | **120** | **80.4** |

- The held-out letter gives 78.3 % here and 88.1 % in the test below because the rules differ: the test allowed one doubtful number per word; here any corrected letter makes a gap, and its copy is copy v2 (the same in v3).
- Image 185 is the weak page: the hand is fast and copy A often mixes up the 8 with a z on top (*e*) and the plain 8 (*s*). On 1 January 2027 its lines with gaps, and the two of image 184, were checked again on the image, sign by sign (copy v3): 13 signs change in 11 lines, each with its reason in [`transcripcion/cambios_v3.tsv`](transcripcion/cambios_v3.tsv), and 14 more words come out whole (from 102 to 116). Only what is seen on the paper is corrected: *eeta* (one would expect *esta*) and *ee-criuiere*, for example, keep their gap, because the 8 with a z on top (*e*) is what is seen there. How its unread letters are cut into words is our estimate, so its count of words is approximate.
- **Images 174-175 checked again** (1 January 2027, as asked in issue #5997). The signs of 13 words with gaps were looked at again: [`transcripcion/repaso_174_175.tsv`](transcripcion/repaso_174_175.tsv). **No sign changes.** Eight are slips of the encipherer: the paper has what we copied (*asisado, hater, lurla, come, nenian, cuesen, asetos*, and *slbsllaco*). The last letter of *poa* and *ms* runs into the binding, and an ink blot covers *apretose*. The letter stays at 86 of 113 (76.1%). Without the words where 26 is read *z* from the sense (here only *dezir*), as Cyphersolver counts, it is 85 of 113 (75.2%).
  - **175.5-6, "el bellaco hizo dezir luego".** This is what the sense asks for, as Cyphersolver proposed. The deciphered letter of 8 February 1579 supports it (*CODOIN* 91, p. 332: "Casimiro hizo decir á la Reina…"). But both 8s of *slbsllaco* have the round loop of the plain 8 (*s*), not the z stroke of the 8= (*e*) that occurs twice in the same line, and *hizo* is written only "26 7". So it stays **inferred**: the encipherer would have written the 8 for the 8= twice and left out the *hi*. It stays a gap.

A few passages (spelling of the time):

- 27 May 1578: «Gu. me escrive sobre el salitre y cuerda, y como tengo avisado por otras, no es posible sacarlo ni la cuerda sino es con dificultad, poco a poco, en muchas veces.»
- 11 Feb 1579: «… las tramas a que Ga. enbió a Casimiro no an rugido hasta agora.»
- 23 Feb 1579: «En otras he avisado lo que Casimiro a hecho aquí, que no a sido cosa de ymportancia, ni cantidad la del dinero que llevava, por ser solo el de los presentes que le an hecho …»
- 31 Mar 1579: «Han me dicho que Gu., y con mucha razón, a quitado la conpañía de yngleses a Mufete.»

## The key and the cipher system

Vowels and **s** have one digit each, with marked variants; the consonants are the numbers **11 to 26 in alphabetical order**.

| a | e | i | o | u/v | s | b | c | d | f | g | h | l | m | n | p | q | r | t | x | y | z |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2, 2 with a loop, z with a tail | 3, 3 with a bar, 8 with a z on top | 6, 6 with a loop | 7, 7 crossed, 7 with crossed tail | 9, 9 with a loop | 8, 8 crossed | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |

- The numbers are written together without spaces (`20222` = 20 22 2 = *p r a*). A 1 always starts a number from 11 to 19; a 2 followed by 0-6 makes 20-26.
- **que** is written in clear as *qu* with an abbreviation stroke; a few other syllables are also in clear (*Gu*, *ra*, *fo*, *Na*, *Co*, *Gi*).
- Full table with notes: [`resultados/tabla_v1.tsv`](resultados/tabla_v1.tsv). Sign inventory: [`transcripcion/signos.md`](transcripcion/signos.md).

**Table v2** ([`resultados/tabla_v2.tsv`](resultados/tabla_v2.tsv), reader in [`analisis/tabla_v2.py`](analisis/tabla_v2.py)) keeps every value of v1 and adds what was seen when copy A was checked again against the images:

- **The “extra *i*” after the 8 is a stroke of the *s*, not a letter.** Many 8s carry a flag on top that looks like a 6; copy A wrote it `86`. On the images it is one sign (`8c` in copy v2) and reads *s*: *las, mas, es, cosa, demas, Ganteses, suyos, presentes, descuydado*, and in the held-out letter *caso, se, seruido, supito*. A loose 8 followed by a 6 is *s* + *i* (*sino, si, sido, casi*).
- **“2 with a loop” and 26 cannot be told apart with certainty** on the images. 26 is read *a*, and *z* only where the word asks for it: *hazer, haze, hizo, dezir, razon* (twice). In the held-out letter a 26 with a tall 6 stands for *a* (*falta*).
- Two small strokes over a sign double its letter (*ll* in *lleuan, vituallas, ello, lleuaua, llego, pedille*). Two strokes under signs (“//”) cancel them: the secretary's correction, not read.
- Two 6s together are one *i*. Five groups are split by hand where the greedy rule splits them wrongly: `2|22` (*sacar*), `2|17` (*al*), `2|19` three times (*an*).
- The clear syllables are abbreviations whose meaning is not settled: *Gu.* (perhaps the governor of Gravelines; NOT VERIFIED), *Ga.*, *Co.*, *fo.*, *Na.*, *na.*, *ra*, *Ci.* V.m. (*Vuestra merced*) is also written in cipher, as 9 18.

**Copy v2** ([`transcripcion/copia_v2.txt`](transcripcion/copia_v2.txt)) is made by [`analisis/hacer_copia_v2.py`](analisis/hacer_copia_v2.py) from copy A. 63 lines change, each with its reason in [`transcripcion/cambios_v2.tsv`](transcripcion/cambios_v2.tsv). Copy A and the frozen copy of the held-out letter are not touched. Lines not checked again only get the rule “`86` written together is `8c`”, marked as such.

**Copy v3** ([`transcripcion/copia_v3.txt`](transcripcion/copia_v3.txt)) is made by [`analisis/hacer_copia_v3.py`](analisis/hacer_copia_v3.py) from copy v2, which is not changed: only the signs of images 184-185 checked again on the image change (13 signs in 11 lines; reasons in [`transcripcion/cambios_v3.tsv`](transcripcion/cambios_v3.tsv)).

## The held-out letter (26 February 1579), read with the key as it stood

> … al particular de … cuñado … no se ha podido saber, y a sido Dios seruido que se muriese ayer y casi supito, quien me aduirtio de esto como de otras cosas de harta ymportancia, cosa que siento mucho por la falta que me hara, aunque por mi parte no aura descuydo en aclarar el negocio el que trata … Plega a Dios tenga buen suceso, que pues se le emprenda se puede esperar que tendra buen fin, y hasta agora el es seruido de ayudar con el tienpo.

*(“… it has pleased God that he died yesterday, almost suddenly, the man who warned me of this and of other very important matters; I feel it much for the want he will be to me, though on my side there will be no neglect …”)*. Word-by-word check: [`resultados/prueba_apartada_palabras.tsv`](resultados/prueba_apartada_palabras.tsv).

## Context

- **Alonso de Curiel** carried the king's money and messages from Calais to Gravelines, the Flemish coastal town that had just come back to Philip II with its governor, La Motte. See the two studies of the same volume: [carta-curiel-1578](https://github.com/coforfe/carta-curiel-1578) and [cartas-mendoza-1578](https://github.com/coforfe/cartas-mendoza-1578). In the latter, Mendoza's cipher of signs already speaks of saltpetre and of captain Moffet (*Mufete*) taking English soldiers over.
- **Casimiro** is, we infer, John Casimir of the Palatinate, who was in England in January and February 1579. **Fresingas** is, we infer, Flushing (Vlissingen).
- The clear parts of these letters speak of *Mons. de Simier* and the coming of the Duke of Alençon to England (1579).
- Raw reading of the working lines with table v1, before copy v2: [`resultados/lectura_entrenamiento_v1.txt`](resultados/lectura_entrenamiento_v1.txt).

## How it was done and tested

1. Copy A by the form of each sign, line by line, in the BNE viewer (nothing downloaded): [`transcripcion/`](transcripcion/). 3,238 signs in the working part.
2. The letter of 26 Feb 1579 (image 176) was set aside by decision taken before any key was sought. It was copied only after table v1 was closed and committed (commit `add5ff3`), and its copy was frozen with SHA-256 ([`resultados/SHA256_apartada.txt`](resultados/SHA256_apartada.txt)).
3. Key search on the working part only: simulated annealing over “number → letter” tables, no word spaces, scored with a 5-gram model of the *Quijote* ([`analisis/resolver.c`](analisis/resolver.c)). Then hand checks with the contexts of each sign ([`analisis/contextos.py`](analisis/contextos.py)).
4. Test, written before the held-out letter was copied ([`analisis/prueba_apartada.py`](analisis/prueba_apartada.py), output in [`resultados/prueba_apartada_salida.txt`](resultados/prueba_apartada_salida.txt)):
   - words read with at most one doubtful number: **88.1 %** (threshold to pass: 75 %; refuted below 60 %);
   - automatic measure (share of letters covered by words of 3 or more letters): real letter **0.667**; 1,000 shuffles: median 0.230, maximum 0.336, none reaches it;
   - positive control (a *Quijote* passage enciphered with the table, 5 % of numbers changed): 98.8 % of words read.

## What is checked, inferred and not verified

- **Checked:** the copy against the images (copies v2 and v3 and their reasons); the key on the held-out letter; the controls above; that the reading of the six letters comes from the signs (two programs).
- **Inferred:** that the “2 with a loop” and the “z with a tail” are variants of *a*; that *26* is *z* in the six words listed above; that the 8 with a flag is *s*; who *Casimiro*, *Fresingas* and *Mufete* are.
- **NOT VERIFIED:** the meaning of the clear abbreviations (*Gu.*, *Ga.*, *Co.*, *fo.*, *Na.*, *ra*, *Ci.*); who died “ayer” in the held-out letter.
- Still to do: check again on the image the lines with gaps of images 174-175; a blind copy B.

## Licence

Code: MIT ([LICENSE](LICENSE)). Text, transcriptions and results: CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)). The images belong to the Biblioteca Nacional de España.
