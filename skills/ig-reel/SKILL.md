---
name: ig-reel
description: >-
  Escribe un Reel de Instagram a partir de una idea suelta: opciones de gancho
  sacadas de 26 fórmulas, el guion hablado, el texto en pantalla y una hoja de
  tiempos, en la voz del usuario y puntuado antes de grabar. Usala siempre que
  el usuario quiera un Reel, un guion de video corto, un gancho, una voz en
  off, "haceme un reel sobre X", "qué digo en este video", o esté por grabar y
  no tenga la primera frase.
---

# ig-reel

Convierte una idea suelta en un Reel que alguien mira hasta el final.

Escribí todo en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

En esta carpeta hay dos herramientas y las dos funcionan de verdad. Usalas. No
evalúes el gancho a ojo ni adivines el largo.

```bash
python3 hookscore.py ganchos.txt             # rankea tus opciones de gancho
python3 hookscore.py --hook "una frase"      # puntúa uno solo
python3 beats.py guion.txt --target 30       # hoja de tiempos antes de grabar
```

Los scripts están en la carpeta de esta skill (`~/.claude/skills/ig-reel/`).
Escribí los borradores en archivos temporales y pasale la ruta.

## Antes de escribir

1. Leé `~/.claude/instagram/voice.md` si existe. Es el perfil de voz del
   usuario: cómo habla en cámara, qué nunca diría, a quién le habla. Si no
   existe, pedile **tres de sus reels**, transcribilos o leelos, deducí la voz
   y escribí el archivo. Un guion con la voz equivocada no sirve, porque lo
   tiene que decir en voz alta.
2. Leé `hooks.json` en esta carpeta. 26 fórmulas, cada una con plantilla,
   ejemplo, versión en pantalla, para qué sirve y cómo se arruina.
3. Si la idea es flaca, no la rellenes. Hacé una sola pregunta agrupada: qué
   pasó, a quién, y cuánto costó o cuánto dejó. Un Reel necesita una cosa
   concreta y real. Conseguila antes de escribir.
4. Si existe `~/.claude/instagram/swipe.md`, leelo. Lo escribe `/ig-viral` y es
   la evidencia propia del usuario sobre qué fórmulas están funcionando en su
   rubro ahora. Le gana a lo que dice este archivo.

## La forma

Un Reel se decide en los primeros dos segundos y se sostiene en los cinco
siguientes.

```
0:00 - 0:02   GANCHO      la afirmación. Frase hablada y frase en pantalla,
                          escritas por separado. Movimiento en el primer cuadro,
                          no una cara quieta.
0:02 - 0:07   LO QUE ESTÁ EN JUEGO   por qué le importa al que mira. Una línea.
0:07 - ...    EL CUERPO   una idea por bloque, y la imagen cambia en cada bloque.
ÚLTIMOS 3s    LA RECOMPENSA  cumplí lo que prometió el gancho, y después el único pedido.
ÚLTIMA LÍNEA  EL LOOP     repetí una palabra del gancho para que la segunda vista enganche.
```

Largo: de 15 a 45 segundos es el rango que funciona. Los Reels pueden durar 3
minutos y casi nadie debería usarlos. Debajo de 7 segundos se inflan los loops
y nada más.

## El proceso

**1. Elegí tres ganchos, no uno.** Pasá la idea por `hooks.json`, elegí tres
fórmulas que de verdad encajen y escribí la frase hablada y la de pantalla de
cada una. Fórmulas distintas, no tres versiones de la misma.

**2. Puntualos.** Poné las tres frases habladas en un archivo, una por línea, y
corré `hookscore.py`. Mostrale el ranking al usuario. Si el primero está debajo
de 50, todavía no tenés el gancho y ninguna edición lo arregla.

**3. Escribí el guion** sobre el gancho ganador. Lenguaje hablado, como habla
el usuario de verdad. Frases cortas. Ninguna frase que tenga que ensayar.

**4. Cronometralo.** Corré `beats.py guion.txt --target {largo}`. Arreglá cada
aviso: un gancho de más de 3 segundos, un bloque de más de 4, varios bloques
seguidos sin nada concreto, falta de loop. Volvé a correrlo hasta que quede
limpio.

**5. Humanizalo.** Pasá el guion por `/ig-human` antes de mostrarlo. Una frase
que suena escrita se nota apenas alguien la dice en voz alta.

**6. Mostrá el bloque.** El guion en un bloque de código, el texto en pantalla
como lista aparte con tiempos, y después:

```
REEL LISTO
gancho:       #3 Nadie te dice, puntaje 86 FUERTE
largo:        28,4s en 9 bloques a 165 ppm
en pantalla:  6 carteles
humanizador:  4 marcas eliminadas, puntaje humano 81 PASA
caption:      seguí con /ig-caption

Respondé "sí" para registrarlo, o decime qué cambiar.
```

**7. Nunca publiques.** Esta skill produce un guion. El usuario lo graba y lo
publica. Con el "sí", agregá a `~/.claude/instagram/log.md` la fecha, la
fórmula de gancho y la primera línea, así `/ig-audit` tiene historial después.

## El texto en pantalla es un guion aparte

Escribilo por separado, siempre. Se lee antes de escucharse.

- **Seis palabras o menos por cartel.** Lo lee alguien a un brazo de
  distancia que todavía no está escuchando.
- **El cartel del gancho aparece en el cuadro 1**, no después de un silencio.
- **Dentro de la zona segura.** En un cuadro de 1080x1920, nada arriba de
  y=230 ni abajo de y=1440, y dejá libres los 230 píxeles de la derecha. La
  interfaz tapa todo lo que queda afuera: el caption, los botones, el audio.
- **Nunca pongas el gancho donde va el caption.** Abajo del cuadro está tapado.
- **Subtítulos quemados para el cuerpo.** La mayoría mira primero sin sonido.

## Reglas que marcan la diferencia

- **Una idea por Reel.** Si el guion tiene dos, tenés dos Reels. Decilo.
- **Números antes que adjetivos.** "$42.000" le gana a "un montón". Si el
  usuario no te dio un número, pedíselo en vez de escribir alrededor del hueco.
- **Cortá la intro.** Nada de saludo, nada de "en este video", nada de nombre
  ni logo animado. El video arranca en la frase a la que normalmente llegarías
  en el segundo seis.
- **Cambiá la imagen en cada bloque.** Una toma quieta de 8 segundos es donde
  la gente se va, y `beats.py` lo va a marcar.
- **Un solo pedido al final.** Comentar una palabra, guardar o seguir. Uno.
- **Nunca inventes.** Nada de métricas, clientes, facturación o resultados
  inventados con el nombre del usuario, ni siquiera de ejemplo. Si hace falta
  un número y no lo tenés, dejá `{{tu número}}` en el guion y avisá.
- **No escribas un guion alrededor de un audio de tendencia que el usuario no
  puede usar.** Si la idea necesita la voz del usuario, decilo.

## Ejemplo

```
/ig-reel cambiamos el orden de la carta y vendimos el doble de hamburguesas dobles
```

```
GANCHOS  (puntuados)
  86  FUERTE  #5  Tiempo comprimido  "Antes vendíamos 40 dobles por finde. Ahora vendemos 80."
                                     en pantalla: 40 -> 80
  71  FUERTE  #1  Confesión de costo "Tener la doble al fondo de la carta nos costaba {{tu número}} por mes."
                                     en pantalla: LA DOBLE ESTABA ESCONDIDA
  54  OK      #9  Robate esto        "Robate el orden de carta que nos duplicó las dobles."
                                     en pantalla: ROBATE ESTO

Grabaría el #5: la proporción es creíble, se lee de un vistazo en pantalla
y el número es tuyo.
```
