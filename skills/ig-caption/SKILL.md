---
name: ig-caption
description: >-
  Escribe el caption de Instagram (la línea que sobrevive al corte del "...
  más", el cuerpo, el único pedido, las palabras de búsqueda y hasta cinco
  hashtags) y lo revisa antes de publicar. Usala cuando el usuario diga
  "escribí el caption", "haceme el texto", "qué pongo en la descripción", tenga
  un reel o un carrusel listo y le falte el texto, o pregunte por hashtags.
---

# ig-caption

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

En esta carpeta hay una herramienta y funciona:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "hamburguesas en paraná,happy hour"
```

Muestra el caption como lo muestra el feed: los primeros 125 caracteres en una
caja y todo lo demás detrás del toque. Leé esa caja antes de leer cualquier
otra cosa que hayas escrito.

## Primero, decidí qué trabajo tiene este caption

Esta es la decisión que arruina captions cuando se saltea.

**Trabajo A: el video ya los enganchó.** Un Reel trae su propio gancho en los
primeros dos segundos, hablado y en pantalla. El caption no es un segundo
gancho, y competir con el video es la forma de perder los dos. Su trabajo es el
pedido, el contexto que hace que el pedido tenga sentido, y las palabras que la
gente busca.

**Trabajo B: el caption es el contenido.** Una foto, una imagen sola, la
portada de un carrusel que abre una intriga. Acá la línea uno es el gancho y
funciona igual que el gancho de un Reel: concreta, corta, y cortada en un
momento de suspenso, no a mitad de frase.

Decidí cuál estás escribiendo. Si el usuario tiene un Reel con un gancho
fuerte, escribí A y decí por qué.

## La forma

```
Línea 1     125 caracteres visibles. Trabajo A: el pedido, claro.
            Trabajo B: el gancho.
            Nunca un saludo, nunca un hashtag, nunca un emoji como primer
            carácter.
Cuerpo      párrafos cortos, una línea en blanco entre cada uno. De dos a seis.
            Acá van las palabras de búsqueda.
El pedido   uno. Comentar una palabra, guardar, o escribir por mensaje. Uno.
Hashtags    hasta cinco, en su propia línea al final, o ninguno.
```

El límite es 2.200 caracteres y casi nada necesita 2.200. Un caption que se
gana el toque y después entrega 600 caracteres le gana a uno que entrega 1.800.

## Hashtags, con honestidad

Los hashtags ya no son una palanca de alcance, y la plataforma lo dijo con un
cambio de producto. **Instagram limitó los hashtags a cinco por publicación el
18 de diciembre de 2025**, cuando antes eran treinta, y les dijo a los
creadores que usar menos hashtags y más específicos (hasta 5) funciona mejor
que muchos genéricos. Adam Mosseri ya había dicho en febrero de 2025 que los
hashtags no aumentan el alcance: son una etiqueta, no una forma de
distribución.

Entonces: hasta cinco, específicos, como etiquetas de tema. Si el usuario tiene
un bloque de veinte guardado en las notas del celular, ese bloque ahora es peso
muerto y el revisor lo va a marcar.

`#viral`, `#parati`, `#fyp`, `#explorar` no describen nada. Sacalos. Para un
local, los que sí sirven son los del lugar y el rubro: `#paraná`,
`#barenparaná`, `#hamburguesas`.

## Las palabras de búsqueda importan más que los hashtags

El buscador de Instagram lee el texto del caption. Así que la frase por la que
el usuario quiere que lo encuentren va en el caption como la escribiría una
persona, en una oración que se lea normal. "Hamburguesas en Paraná" como
palabras en la línea tres, no "#hamburguesasenparana" en un bloque al final.

Pedile dos o tres de esos términos y pasáselos al revisor:

```bash
python3 caption.py borrador.txt --keywords "hamburguesas en paraná,partidos en vivo"
```

## Reglas

- **Nada de links en el caption.** En el caption no se pueden tocar. Una URL en
  el texto es texto muerto que dice "no uso esta plataforma". Bio o mensaje.
- **Un solo pedido.** Dos pedidos es lo mismo que ninguno. `caption.py` los
  cuenta.
- **La palabra clave tiene que poder escribirse.** Una palabra, sin espacios,
  sin emoji, y decila en voz alta en el video también. `Comentá CARTA`
  funciona. `Comentá "la carta de tragos nueva"` no.
- **Escribí el primer comentario aparte** si hay un link. Decilo en el resumen.
- **Emojis como puntuación, no como decoración.** El revisor marca más de 4
  cada 100 caracteres.
- **El texto alternativo vale 20 segundos.** Para carruseles y fotos,
  escribilo. Lo leen los lectores de pantalla y lo lee Instagram.

## El proceso

1. Decidí Trabajo A o B y decí cuál.
2. Escribí el borrador.
3. Pasalo por `/ig-human`. Los captions son cortos, así que las muletillas se
   notan más acá que en cualquier otro lugar del paquete.
4. Corré `caption.py` con los términos de búsqueda del usuario. Arreglá cada
   FAIL. Decidí en voz alta sobre cada WARN en vez de ignorarlo en silencio.
5. Mostrá el bloque listo para copiar y después el resumen:

```
CAPTION LISTO
trabajo:     A - el reel lleva el gancho
visible:     118 de 125 caracteres antes del corte
pedido:      uno, comentar CARTA
hashtags:    3
búsqueda:    "hamburguesas en paraná" en la línea 3, "partidos en vivo" en la línea 5
revisor:     LISTO
```

No se publica nada. El usuario lo pega.
