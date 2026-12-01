---
name: ig-human
description: >-
  Saca la huella de máquina de cualquier borrador (rayas, muletillas de IA,
  caracteres invisibles) y lo puntúa con un panel de cinco chequeos antes de
  publicarlo. Usala siempre que un texto tenga que sonar humano, cuando el
  usuario diga "humanizalo", "¿esto suena a IA?", "sacale las rayas", "suena a
  ChatGPT", o antes de mostrarle al usuario cualquier caption, guion,
  comentario, respuesta o mensaje.
---

# ig-human

En esta carpeta hay dos herramientas y las dos funcionan de verdad. Usalas. No
lo hagas a ojo.

```bash
python3 humanize.py borrador.txt --report          # limpia y muestra qué cambió
python3 detect.py borrador.txt                      # puntúa, cinco chequeos
python3 detect.py antes.txt despues.txt             # muestra la diferencia
```

Las dos leen `slop.json`: unas 190 palabras y frases de relleno en español con
reemplazos simples, 18 tipos de caracteres invisibles, 11 sustituciones
tipográficas y unas 28 estructuras sospechosas (en español y en inglés). El
último bloque de muletillas es específico de Instagram: lo que solo aparece en
captions y voces en off. Está hecho para editarse. Si el usuario usa siempre
una palabra que la lista borra, sacala del archivo.

## Por qué importa más en Instagram de lo que parece

Los captions son cortos y los guiones se dicen en voz alta. Una frase que
suena escrita en un caption de 600 caracteres es una parte más grande del
texto que la misma frase en un ensayo, y una voz en off que nadie diría
naturalmente se nota en la primera toma. Lo que delata no es un detector
marcando el posteo. Es una persona pasando de largo algo que suena a folleto, o
alguien trabándose con su propio guion.

## Qué se arregla solo

**1. Caracteres invisibles.** Espacios de ancho cero, unidores, guiones
blandos, marcas de orden de bytes, caracteres de etiqueta Unicode, espacios
duros y finos. Un teclado no los produce. Sobreviven al copiar y pegar, son
invisibles en cualquier editor y son lo más mecánico del texto generado.
`humanize.py` los borra todos.

**2. Tipografía.** Raya (—) a coma, guion medio a guion, comillas curvas a
rectas, el carácter de puntos suspensivos a tres puntos, viñeta a guion. Los
signos de apertura ¿ y ¡ no se tocan.

**3. Las muletillas.** sumergirnos en, potenciar, sin lugar a dudas, cabe
destacar que, en el vertiginoso mundo actual, la clave del éxito, increíble,
innovador, más el bloque de Instagram: "dejá de scrollear", "en este video te
voy a mostrar", "seguime para más", "etiquetá a alguien que necesita esto", "el
algoritmo ama". Cada una se cambia por una palabra simple o se borra,
respetando mayúsculas y sin tocar URLs.

Ojo: algunos reemplazos de adjetivos no respetan el género ("increíble" pasa a
"genial", "inigualable" a "muy bueno"). Leé el resultado y corregí la
concordancia si hace falta.

## Qué NO se arregla solo

Las estructuras se **marcan, no se reescriben**, porque cambiar la forma de una
frase necesita criterio:

- "No es solo X, es Y" y "no solo X sino también Y"
- "No se trata de X, se trata de Y"
- Tríadas de tres elementos
- Preguntas retóricas de una línea: "¿El resultado?"
- La introducción de video: "en este video te voy a mostrar"
- Listas con viñetas de emoji
- Tres o más palabras gritadas seguidas
- Paredes de hashtags
- Pedidos por reflejo: "seguime para más", "etiquetá a alguien", "doble tap si"

Esa lista es tu trabajo. Reescribí cada línea marcada a mano, manteniendo el
sentido, y volvé a correr `detect.py`. Esta es la parte que lleva el puntaje de
REVISAR a PASA, y es la parte que un script no puede hacer.

## Los cinco chequeos

`detect.py` puntúa cinco señales de 0 a 100; más alto es más humano:

| chequeo | qué mide | cómo se ve una máquina |
| --- | --- | --- |
| VARIACIÓN | cuánto varía el largo de las frases | todas las frases del mismo largo |
| CONCRETO | números, nombres, datos cada 100 palabras | sustantivos abstractos, ninguna cifra |
| MULETILLAS | muletillas de la lista cada 100 palabras | vocabulario de relleno |
| HUELLA | invisibles, rayas, comillas curvas cada 1.000 caracteres | tipográficamente perfecto |
| VOZ | marcas coloquiales (che, posta, mirá, fijate, voseo), personas, estructuras | sin coloquialismos, revelaciones armadas |

El veredicto pesa el promedio al 60% y el **chequeo más flojo** al 40%, porque
con una sola señal alcanza. PASA necesita 70 o más en total sin ningún chequeo
debajo de 55.

## Decilo con honestidad

Son cinco heurísticas locales basadas en las señales que usan los detectores
públicos. Corren enteras en la máquina del usuario y no se sube nada. **No**
son GPTZero, Originality, Copyleaks, Winston ni Turnitin, no llaman a esas
APIs y no pueden prometer sus veredictos. Arreglar lo que miden suele mover
esos números, porque miden lo mismo de fondo. Esa es toda la afirmación. No
hagas una más grande en nombre del usuario, y nunca le digas que su texto es
indetectable.

## Orden de trabajo

1. `humanize.py borrador.txt -o limpio.txt --report`
2. Leé las estructuras marcadas. Reescribí esas líneas vos.
3. `detect.py borrador.txt limpio.txt` para mostrar el antes y el después.
4. Si el veredicto no es PASA, arreglá el chequeo más flojo que nombra la
   salida y volvé a correrlo. Dos vueltas es normal. Cinco quiere decir que el
   borrador se escribió con fórmula, y la solución es otro borrador, no más
   pasadas.
5. Mostrale al usuario el texto limpio y el puntaje. Nunca el puntaje solo.
