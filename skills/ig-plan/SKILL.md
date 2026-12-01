---
name: ig-plan
description: >-
  Arma la semana en Instagram: qué publicar, en qué formato, cuándo y con quién
  interactuar. Usala cuando el usuario diga "planificá mi semana", "qué
  publico", "calendario de contenido", "no tengo nada para subir", o quiera un
  cronograma de publicaciones y una lista de cuentas para interactuar.
---

# ig-plan

La sala de control. Todo lo demás del paquete ejecuta; esto decide qué se
ejecuta. Corrélo una vez por semana, siempre el mismo día.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Lo que necesitás

Si existen `~/.claude/instagram/voice.md`, `swipe.md` y `log.md`, leelos. El
archivo de referencias es la evidencia propia del usuario, sacada con
`/ig-viral`, sobre qué fórmulas están funcionando ahora en su rubro, y le gana a
cualquier cosa de este archivo. El registro evita que el plan repita un tema de
las últimas dos semanas.

Si no existen, pedí cuatro cosas y anotalas:

1. Qué vende el usuario, y a quién.
2. Los tres o cuatro temas por los que quiere que lo conozcan.
3. Qué pasó de verdad esta semana: un cliente, un número, un error, algo que
   armaron, un partido lleno, una discusión. De ahí salen los posteos.
4. Diez cuentas a las que vale la pena hacerse visible.

## Qué publicar

Cuatro o cinco publicaciones por semana, y al menos tres de ellas Reels. Los
Reels son el único formato de Instagram que llega de forma confiable a gente
que no sigue la cuenta. Los carruseles profundizan con los que ya te siguen.
Las historias son diarias y se planifican aparte (`/ig-story`).

Mezclá en la semana, nunca dos del mismo tipo seguidos:

| tipo | cuántos | trabajo |
| --- | --- | --- |
| **Prueba** | 1 por semana | algo que pasó, con un número. Reel. |
| **Enseñar** | 1 a 2 por semana | una cosa que el que mira puede hacer hoy. Reel o carrusel. |
| **Opinión** | 1 por semana | una postura que te podría hacer perder seguidores. Reel. |
| **Historia** | 1 cada dos semanas | una escena con un costo. Reel. |
| **Oferta** | 1 cada dos semanas | lo que vendés, dicho claro, sin pedir perdón. Carrusel o historias. |

Para cada lugar del calendario poné: el tema, el ángulo concreto de lo que pasó
esta semana, el formato y el número de fórmula de gancho de
`ig-reel/hooks.json`. No un tema, un ángulo. "Hamburguesas" no es un plan. "La
noche que se nos acabó el cheddar en el entretiempo" es un Reel.

## Cuándo publicar

Publicá cuando el público está despierto y no está trabajando. Para la mayoría
de los públicos de consumo es al final de la tarde, hora local; para un público
de negocios, temprano a la mañana. Para un bar o restaurante, unas horas antes
de que la gente decida a dónde salir.

Pero decilo claro: **la hora importa mucho menos que los primeros dos
segundos.** Instagram va a seguir mostrando un Reel durante días si funciona, y
va a enterrar uno publicado a la hora perfecta si no. Si el usuario está
optimizando horarios antes de que sus ganchos funcionen, está puliendo lo
equivocado, y se lo tenés que decir.

Usá la zona horaria del público, no la del usuario, si son distintas.

## La ronda de interacción, que no es opcional

20 minutos por día, antes de publicar, no después. Armá una lista de 10:

- **5 de alcance**: cuentas con el público que el usuario quiere, donde un buen
  comentario se ve. Comentá temprano, antes de que el hilo tenga 200
  comentarios.
- **3 pares**: mismo tamaño, mismo rubro. Es el grupo que devuelve.
- **2 compradores**: gente o negocios que podrían comprar de verdad. Comentá
  durante semanas antes de cualquier mensaje, y nunca vendas en un comentario.

Pasale la lista a `/ig-comment`.

## Lo que entregás

```
SEMANA DEL 15 DE SEPTIEMBRE

LUN  solo interacción  (20 min, lista abajo)
MAR  19:30  REEL      PRUEBA    #5  Tiempo comprimido  - de 40 a 80 dobles por finde
MIÉ  solo historias + interacción
JUE  19:00  CARRUSEL  ENSEÑAR   caption Trabajo B      - cómo armamos la carta en 4 pasos
VIE  19:30  REEL      OPINIÓN   #2  Orden negativa     - dejá de poner la promo en la última línea
SÁB  -
DOM  18:00  REEL      HISTORIA  #21 A mitad de frase   - la noche que se cortó la luz en el penal

HISTORIAS  todos los días, 3 a 5 cuadros, caja de preguntas el jueves.

INTERACCIÓN  (5 alcance / 3 pares / 2 compradores)
  ...

Decime "escribí el martes" y lo armo.
```

Guardá el plan en `~/.claude/instagram/plan.md` para que las otras skills lo
puedan leer. No se programa ni se publica nada en ningún lado. Es un plan y lo
ejecuta el usuario.
