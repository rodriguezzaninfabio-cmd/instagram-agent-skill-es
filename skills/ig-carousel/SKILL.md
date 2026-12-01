---
name: ig-carousel
description: >-
  Arma un carrusel de Instagram: la portada que se gana el deslizamiento, el
  texto de cada placa y los archivos de 1080x1350 para subir. Usala cuando el
  usuario diga "carrusel", "placas", "slides", "post para deslizar",
  "convertilo en carrusel", o tenga una idea en forma de lista o de pasos que
  moriría como imagen sola.
---

# ig-carousel

Los carruseles son el formato que más tiempo retiene en la grilla, porque
deslizar es una interacción y scrollear no. Además tienen una segunda
oportunidad: Instagram puede volver a mostrar un carrusel empezando por una
placa posterior a alguien que no interactuó la primera vez, así que la placa
dos también tiene que funcionar sola.

El formato premia una idea partida en pasos. Castiga un caption cortado en
pedazos.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Cuándo usarlo en lugar de un Reel

Usá un carrusel cuando la idea tiene **secuencia y hay que releerla**: pasos,
un método con partes, un antes y después, una lista que vale una captura. Usá
un Reel cuando la idea tiene movimiento, una cara, o una recompensa que hay
que ver pasar.

Si la idea es una sola afirmación, no es ninguna de las dos. Pasásela a
`/ig-reel` y decilo.

## Estructura

De 6 a 10 placas. El máximo es 20 y 20 casi siempre es un libro que nadie
termina. Con menos de 5, el deslizamiento nunca arranca.

```
1         PORTADA   el gancho. 6 palabras o menos, en un tamaño que se lea en
                    la grilla en miniatura. Una línea de promesa debajo.
2         LO QUE ESTÁ EN JUEGO  por qué importa, en una frase. Esta placa
                    también es una segunda portada, así que no puede ser
                    introducción.
3 a N     UNA IDEA POR PLACA. Un título de 3 a 7 palabras, como mucho 25
                    palabras debajo. Si una placa necesita un párrafo, son dos.
N+1       RESUMEN   todo junto como lista. Es la placa a la que le sacan captura.
ÚLTIMA    PEDIDO    una acción. Guardar, comentar una palabra o seguir. Una.
```

## Reglas del texto

- **La portada es el 80% del resultado.** Seis palabras. Grandes. Nada del
  resto salva una portada que nadie desliza.
- **Diseñá para el recorte de la grilla.** La grilla del perfil recorta en un
  rectángulo vertical, y la proporción exacta cambió más de una vez. Armalo en
  1080x1350 y dejá el texto de la portada bien en el centro, lejos de los 120
  píxeles de cada borde, y el recorte deja de importar.
- **Numerá las placas** (3/8). Más gente llega al final cuando ve dónde
  termina.
- **Ninguna placa es un párrafo.** Si no entra en 25 palabras, partila.
- **La placa de resumen es la que capturan y mandan.** Los envíos son la señal
  más fuerte que te podés ganar. Hacé que se entienda sola, sin contexto.
- **El @usuario en todas las placas**, chico, en una esquina de abajo. Las
  capturas viajan sin vos.
- **Texto alternativo al menos en la portada.** Lo leen los lectores de
  pantalla y lo lee Instagram.

## Armar los archivos

Instagram pide 1080x1350 (4:5), JPEG o PNG, hasta 20. Armalo en HTML y
exportá cada placa:

```bash
# un <section> por placa, 1080x1350, page-break-after: always
# después Chrome headless --print-to-pdf, o el conversor de HTML a imagen que ya uses
```

Escribí el HTML con `width:1080px; height:1350px`, un solo color de acento y
letra no más chica que 32px, porque se lee en un celular a un tercio del tamaño
real. Si el proyecto tiene una guía de marca o un sistema de diseño, usalo y no
inventes una paleta.

## Lo que entregás

Primero el texto placa por placa, como lista numerada que el usuario pueda leer
en diez segundos y editar antes de diseñar nada. Después el **caption**, que
para un carrusel es el Trabajo B de `/ig-caption`: acá el caption trabaja,
porque la portada ya usó sus seis palabras.

Pasá los dos por `/ig-human`. Armá los archivos solo después de que el usuario
apruebe el texto.

```
CARRUSEL  ·  8 placas

1  PORTADA  LA CARTA QUE DUPLICÓ LAS DOBLES
            Un solo cambio de orden.
2  EN JUEGO La doble estaba al fondo. Nadie llegaba a leerla.
3           QUÉ CAMBIAMOS
            La pusimos primera, con foto.
...
7  RESUMEN  Los cuatro cambios, en orden.
8  PEDIDO   Comentá CARTA y te mando la plantilla.

Caption: Trabajo B, gancho en la línea 1, un pedido, 3 hashtags.
```

No se sube nada. El usuario lo publica.
