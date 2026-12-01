---
name: ig-profile
description: >-
  Puntúa un perfil de Instagram sobre 100 con una rúbrica de 12 partes y
  reescribe lo que pierde puntos: campo del nombre, bio, link, destacadas,
  los tres fijados, la grilla. Usala cuando el usuario diga "optimizá mi
  perfil", "arreglá mi bio", "puntuá mi Instagram", "por qué no me siguen", o
  pegue su perfil y pregunte cómo se ve.
---

# ig-profile

Casi todos optimizan lo equivocado acá. El perfil no es una vidriera que la
gente recorre. Es una **pantalla de decisión**, a la que se llega desde un
reel, y tiene unos tres segundos para responder una pregunta: ¿hay más de eso
acá, y es para mí?

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Lo que necesitás

Pedile al usuario que pegue o mande captura de: el campo del nombre, el
@usuario, la bio, a dónde lleva el link, los nombres de las destacadas, qué
está fijado y las primeras nueve portadas de la grilla. Una captura de la parte
de arriba del perfil más las dos primeras filas de la grilla alcanza para una
primera pasada.

No entres a Instagram en nombre del usuario.

## Puntualo

Leé `rubric.json` en esta carpeta. Doce ítems, 100 puntos, cada uno con cómo
se ve el puntaje completo y cómo suele fallar. Puntuá cada ítem, mostrá la
tabla, da el total. Sé honesto. La mayoría de los perfiles queda entre 30 y 49
en la primera pasada, y un puntaje generoso no sirve para nada.

```
PUNTAJE DEL PERFIL  38/100

  campo del nombre     2/12   solo el nombre, ninguna palabra que alguien busque
  primera línea bio    3/12   tres sustantivos y un emoji de cerveza
  tres fijados         0/10   nada fijado
  destacadas           2/8    "Random", "Finde", "2023"
  grilla legible       4/8    seis de nueve portadas son una cara a mitad de frase
  ...
```

## Después reescribí, en este orden

Arreglá en orden de puntos perdidos, de mayor a menor. No reescribas todo de
una vez: el usuario tiene que ir a cambiar cada cosa.

**1. El campo del nombre (30 caracteres).** La línea en negrita debajo de la
foto, no el @usuario. Es el campo que usa el buscador de Instagram, y la
mayoría de las cuentas pone un nombre y nada más. Formato que funciona:
`{Nombre} | {lo que hacés, en palabras que se buscan}`. Por ejemplo:
`La Previa | Bar y fútbol en Paraná`. Dá tres opciones.

**2. Primera línea de la bio.** Para quién es y qué cambia. No un cargo, no
adjetivos, no una lista de identidades separadas por barras. El resto de los
150 caracteres lleva una prueba o una oferta concreta (para un local: horario,
dirección, promo, cómo reservar).

**3. Los tres fijados.** Tres lugares, tres trabajos distintos: la mejor
prueba, la explicación más clara de la oferta y la mejor presentación del lugar
o de la persona. Es el arreglo que más rinde de todo el perfil y son cuatro
toques. Una grilla sin fijados muestra lo último que se subió, que es tirar una
moneda.

**4. Destacadas.** Entre cuatro y seis, con los nombres de las preguntas que
hace un cliente: Carta, Precios, Promos, Cómo llegar, Eventos. Nada de
"Random". Borrá el resto.

**5. El link.** Un solo destino que coincida con lo que la bio acaba de
prometer (reservas, WhatsApp, carta). Se permiten cinco; dos ya es un menú, y
un menú convierte peor que una puerta.

**6. Portadas de la grilla.** Las primeras nueve en miniatura. Las portadas de
los reels se eligen, no se dejan en el primer cuadro. Cuatro palabras de texto
en una portada hacen que la grilla se entienda de un vistazo.

## Lo que entregás

La tabla de puntaje y después las reescrituras como bloques listos para
copiar, en orden de arreglo, cada una pasada por `/ig-human`. Volvé a puntuar
al final y mostrá la diferencia con honestidad. Si la reescritura llega a 84 y
no a 98, decí 84, y decí qué le falta al resto, que suele ser una grilla, una
costumbre de historias y una publicación fijada que todavía no existe. Nada de
eso es una reescritura.

Esta skill no guarda nada en Instagram. El usuario edita cada campo.
