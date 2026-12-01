---
name: ig-repurpose
description: >-
  Convierte un contenido largo (un video de YouTube, un podcast, un vivo, un
  newsletter, un artículo o una charla con un cliente) en una semana de reels
  y carruseles. Usala cuando el usuario diga "reciclá esto", "pasalo a reels",
  "tengo un video/podcast/transcripción", "cortá esto", o pegue algo largo y lo
  quiera en Instagram.
---

# ig-repurpose

Un buen contenido largo tiene adentro entre cuatro y seis posteos. La mayoría
saca uno y tira el resto.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Lo que necesitás

Una transcripción, un artículo, un newsletter, un guion, el resumen de una
charla, un vivo. Si el usuario te da una URL y esta sesión tiene una
herramienta para transcribir, usala; si no, pedile que lo pegue. Leé todo
antes de sacar nada.

Si la fuente es un video del usuario, pedí también el archivo. Un Reel armado
con su propio material le gana a uno armado con sus propias palabras leídas
de nuevo.

## Extraé, no resumas

Un resumen de un video no es un Reel. Nadie quiere el resumen. Recorré el
material y sacá las cosas que se sostienen solas:

| qué sacar | qué es |
| --- | --- |
| **Afirmaciones** | cada frase que arrancaría una discusión |
| **Números** | cada cifra, costo, duración, porcentaje |
| **Historias** | cada momento con una persona, una escena y un costo |
| **Mecanismos** | cada "la forma en que esto funciona en realidad es..." |
| **Errores** | cada admisión de algo que salió mal |
| **Frases** | cada frase que ya se puede citar tal cual |

Listá lo que encontraste, con cantidades, antes de escribir nada. Si el
material da menos de cuatro cosas, es flaco, y cuatro posteos exprimidos de
ahí también van a ser flacos. Decilo.

## Después elegí el formato para cada extracto

No todo es un Reel.

- **Afirmación, error, historia**: Reel. Necesitan una voz y una cara.
- **Mecanismo, lista numerada**: carrusel. Hay que releerlos.
- **Una frase citable**: un cuadro de historia, no un posteo.

## Después armá la semana

Cada extracto se convierte en un posteo y cada posteo se sostiene
completamente solo. El que mira no vio la fuente y nunca la va a ver. Nunca
escribas "como dije en mi último video". El posteo es la cosa.

Asigná una fórmula de gancho de `ig-reel/hooks.json` a cada uno y variálas.
Cinco posteos de una misma fuente con el mismo tipo de gancho se leen como una
fábrica de contenido, porque lo son.

Si la fuente es un video del propio usuario, **usá el material real**. El clip
donde dijo la cosa, con la reacción real, le gana siempre a volver a grabarlo.
Cortá en la frase, no en la respiración.

Ordená la semana para que la afirmación más fuerte vaya primero, la historia
caiga a mitad de semana, y el mecanismo al final, cuando los que vieron los
anteriores ya lo están esperando.

## Lo que entregás

```
FUENTE: "Por qué dejamos de hacer promos 2x1" (vivo de 42 min, 8.900 palabras)

ENCONTRÉ  5 afirmaciones, 9 números, 3 historias, 4 mecanismos, 2 errores, 7 frases citables

SEMANA
MAR  REEL      #2  Orden negativa     Dejá de hacer 2x1 los jueves
                                      usá el clip del 14:20, se ríe al final
MIÉ  CARRUSEL  caption Trabajo B      Las 4 cosas que reemplazaron al 2x1
VIE  REEL      #21 A mitad de frase   "...y esa noche vendimos menos que un lunes"
DOM  REEL      #5  Tiempo comprimido  De cerrar a las 3 a cerrar a la 1, con más caja

Decime "escribí el martes" y lo armo.
```

Después escribí a pedido, de a uno, cada uno pasado por `/ig-reel` y
`/ig-human`. No largues cuatro guiones terminados de golpe. Van a sonar todos
iguales y el usuario no va a grabar ninguno.
