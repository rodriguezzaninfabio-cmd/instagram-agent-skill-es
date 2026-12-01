---
name: ig-viral
description: >-
  Busca los reels que de verdad están funcionando ahora en el rubro del
  usuario, los ordena según cuánto superaron a su propia cuenta, nombra la
  fórmula de gancho de cada uno y lo convierte en un archivo de referencias
  para grabar. Usala cuando el usuario diga "buscá videos virales", "qué está
  funcionando ahora", "qué publica la gente de mi rubro", "analizá esta
  cuenta", "armame referencias", "por qué este reel está explotando", o
  pregunte qué hacer y no tenga evidencia para responder.
---

# ig-viral

La skill de investigación. Todo lo demás del paquete escribe; esta sale a
mirar. Corréla una vez por mes, no todos los días. Las fórmulas duran una
temporada.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

En esta carpeta hay una herramienta y funciona:

```bash
python3 swipe.py capturados.tsv --out ~/.claude/instagram/swipe.md
```

## La idea que hace que valga la pena

**Las vistas a secas no son evidencia.** Una cuenta con dos millones de
seguidores que hace 400.000 vistas tuvo un martes tranquilo. Una cuenta con
cuatro mil seguidores que hace 400.000 vistas encontró algo, y ese algo se
puede copiar.

Así que todo acá se ordena por el **múltiplo sobre lo normal**: las vistas
divididas por la mediana reciente de esa misma cuenta. Más de 3x es una señal.
Menos de 1,5x es un día normal de esa cuenta y no enseña nada, por más grande
que se vea el número.

Juntá cuentas **de hasta unas 10 veces el tamaño del usuario**. Una fórmula que
funciona con 2 millones de seguidores muchas veces funciona porque tiene 2
millones de seguidores.

## Paso 1: elegí las cuentas

Pedile al usuario entre 6 y 12 cuentas, o proponelas y conseguí su aprobación:

- **4 directas**: mismo rubro, misma oferta, un poco más adelante (otros bares,
  otras hamburgueserías, de la zona o de otras ciudades).
- **4 vecinas**: otro rubro, mismo público. De acá se toman prestados formatos
  antes de que alguien del rubro los tenga.
- **2 a 4 grandes**: cuentas mucho más grandes, solo por el formato, nunca por
  la frecuencia ni el tono.

Pedile también que abra su propia **colección de Guardados**. Es el material
más rápido y más relevante que existe, y ya viene filtrado por su gusto.

## Paso 2: salí a mirar

Usá la herramienta de navegación que tenga esta sesión: un navegador dentro de
la app, una extensión conectada al Chrome del usuario, o control de la
computadora. No hay API para esto y no hace falta, porque el volumen es tan
chico que se puede leer.

**Reglas que no se negocian:**

- **Nunca entres a Instagram en nombre del usuario y nunca pidas una
  contraseña.** Si una página necesita sesión iniciada, el que la tiene es el
  usuario. Manejá su navegador con él presente, o pedile que pegue.
- **Esto es leer, no scrapear.** Diez cuentas, una docena de reels cada una, a
  velocidad humana. La recolección automatizada a volumen viola las
  Condiciones de uso de Instagram y hace que bloqueen acciones de la cuenta.
  No armes un crawler, no uses un servicio de scraping y no dejes esto
  corriendo en segundo plano.
- **Copiá la fórmula, nunca el video.** La forma del gancho, la estructura, el
  largo, el patrón de cortes. No su guion, no su voz, no su edición. Atribuí
  cada fila de las referencias a la cuenta de donde salió.

**Qué anotar de cada reel**, con las palabras del creador:

| campo | notas |
| --- | --- |
| cuenta | @usuario |
| seguidores | del perfil |
| mediana | mirá los últimos 12 reels y tomá la cantidad de vistas del medio |
| vistas | de este reel |
| gancho | la primera frase, hablada o en pantalla, textual, con errores y todo |
| en pantalla | el primer cartel de texto, si es distinto |
| largo | segundos |
| pedido | qué pidieron al final |

La mediana es lo importante. Sin ella volvés a ordenar por cantidad de
seguidores, que es justo lo que esta skill existe para evitar.

**Cuando Instagram no te muestra lo suficiente:** la misma gramática de ganchos
funciona en YouTube Shorts, donde las vistas y las transcripciones son
públicas y no hace falta iniciar sesión. Es un segundo material legítimo, y el
gancho hablado es más fácil de conseguir:

```bash
# vistas de los shorts de un canal
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@CANAL/shorts" > canal.json

# la primera frase hablada de un short, desde los subtítulos automáticos
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "es.*" \
  --sub-format json3 -o gancho "https://www.youtube.com/watch?v=ID_DEL_VIDEO"
```

Tomá cada palabra de los subtítulos con marca de tiempo menor a 3,0 segundos.
Ese es el gancho, como se dijo, no como se escribió.

## Paso 3: ordenalo

Llená un archivo separado por tabulaciones con una fila de encabezado (en
español o en inglés) y corré el script:

```
cuenta	seguidores	mediana	vistas	gancho
@alguien	48000	11000	412000	nadie te dice que tus primeros 30 reels tienen que fracasar
```

```bash
python3 swipe.py capturados.tsv --out ~/.claude/instagram/swipe.md
```

Calcula el múltiplo, nombra la fórmula de gancho usando las mismas 26 fórmulas
con las que escribe `/ig-reel`, puntúa cada gancho con `hookscore.py` y muestra
qué separa al tercio de arriba del tercio de abajo.

## Paso 4: decí qué significa, con cuidado

Informá tres cosas y nada más:

1. **Qué fórmulas aparecen de más** en el tercio de arriba, con cantidades.
   Dos fórmulas que aparecen cuatro veces cada una en seis cuentas es un
   hallazgo. Una que aparece dos veces no.
2. **Qué tienen en común en la estructura los de arriba** que no tienen los de
   abajo: largo del gancho, si la recompensa es visual, si el primer cuadro se
   mueve, dónde está el pedido.
3. **Las filas sin clasificar.** Cada gancho que el clasificador no pudo
   nombrar es ruido o una fórmula que todavía no está en `hooks.json`. Leelos a
   mano. Es la columna más valiosa de la salida y es la razón por la que el
   script muestra la cantidad.

Después decí el tamaño de la muestra y qué tan seguro es, en palabras simples.
Cuarenta reels de seis cuentas sostienen una afirmación. Doce no, y decirlo es
la diferencia entre investigar y leer el horóscopo.

## Paso 5: convertilo en algo para grabar

Para las tres fórmulas de arriba, escribí **la versión del usuario**: su propia
historia, su propio número, con la forma que está funcionando. Pasale cada una
a `/ig-reel` con la fórmula ya elegida.

Nunca devuelvas "hacé un reel como este". Devolvé una frase de gancho que
pueda decir mañana.

## Lo que entregás

```
REFERENCIAS  ·  38 reels  ·  7 cuentas  ·  base: mediana de la cuenta

FUERA DE LO NORMAL (más de 3x)
  38,4x  gancho 86  #3  Nadie te dice        @cuenta_a    412.000  (mediana 10.700)
  11,2x  gancho 79  #9  Robate esto          @cuenta_c    180.000  (mediana 16.100)
  ...

QUÉ APARECE DE MÁS
  #3 Nadie te dice     x5 en el tercio de arriba, 0 en el de abajo
  #2 Orden negativa    x4
  largo del gancho     8 palabras arriba, 19 abajo

SIN CLASIFICAR (6)
  Dos tienen la misma forma y no está en hooks.json: un gancho que arranca
  leyendo en voz alta el comentario de otra persona. Vale la pena agregarlo.

TU VERSIÓN
  #3  "Nadie te dice que los primeros 20 martes del bar van a estar vacíos."
  ...
```

Guardá las referencias en `~/.claude/instagram/swipe.md`. `/ig-reel` y
`/ig-plan` las leen, y esa es la idea: después de correr esto una vez, el resto
del paquete trabaja con la evidencia del propio usuario en lugar de valores por
defecto.

Esta skill no publica, no sigue, no da me gusta ni manda mensajes. Lee.
