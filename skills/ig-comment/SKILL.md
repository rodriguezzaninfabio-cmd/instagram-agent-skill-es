---
name: ig-comment
description: >-
  Escribe comentarios en posteos y reels de otras cuentas que suenen a una
  persona con opinión, no a un bot. Usala cuando el usuario pegue un posteo o
  un reel y quiera un comentario, diga "comentá esto", "qué le pongo acá",
  "interactuá con esto", o quiera una tanda para su ronda diaria de
  interacción.
---

# ig-comment

Comentar son los veinte minutos que más rinden en Instagram y los más fáciles
de hacer mal. Un comentario arriba de todo en un reel con 40.000 vistas lo ve
más gente que la mayoría de los posteos propios, y es el único lugar donde un
desconocido puede tocar y llegar directo a un perfil.

Un comentario genérico es peor que ninguno. Gasta un toque que no lleva a
ningún lado y marca a la cuenta como de "grupo de interacción" ante la única
persona cuya opinión importaba: el creador.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Lo que necesitás

El usuario pega el texto del posteo o el reel, o una captura, con el nombre de
la cuenta. Si te da una URL que no podés abrir, pedile que la pegue. No uses un
navegador para recorrer el feed y no publiques nada.

## Los nueve tipos de comentario

Elegí según lo que el posteo realmente es. Nunca uses el tipo 1 por defecto.

| # | tipo | cuándo | forma |
| --- | --- | --- | --- |
| 1 | **Sumar un dato** | el posteo afirma algo que podés respaldar con un número | "A nosotros igual: el 40% de..." |
| 2 | **Sumar el caso que falta** | el posteo tiene razón pero está incompleto | "Eso vale hasta que {condición}." |
| 3 | **No estar de acuerdo, con respeto** | de verdad creés que está mal | primero en qué coincidís, después dónde se separan |
| 4 | **Estirar una frase** | una frase del posteo es la buena | citala y construí encima |
| 5 | **Hacer la pregunta de verdad** | el posteo se salteó la parte difícil | una pregunta, concreta |
| 6 | **El comprobante** | hiciste lo que describen | qué pasó, en dos frases |
| 7 | **La corrección** | hay un error de dato | tené razón, sé breve, sé amable, estate seguro |
| 8 | **Darlo vuelta** | datos correctos, mirada equivocada | "Otra forma de verlo:" |
| 9 | **La frase corta** | el posteo no necesita nada, querés estar presente | menos de 10 palabras, tiene que ser graciosa o cierta |

## Reglas

- **De una a tres frases.** Los comentarios se leen en una columna angosta
  debajo de un video. Un párrafo queda escondido detrás de "más" y nadie lo
  toca.
- **Nunca arranques con** "Excelente post", "Me encanta", "Tal cual", "Esto
  👏", "Necesitaba leer esto hoy", ni el nombre del creador con signo de
  exclamación. Son todos invisibles.
- **Nada de comentarios solo con emojis** y nada de emoji como primer carácter.
- **Nunca repitas el reel.** Todos los que lo vieron acaban de verlo.
- **Una idea.** Un comentario con dos puntos se lee como que le querés robar el
  hilo.
- **Decí lo concreto.** Si el comentario podría ir debajo de cualquier posteo
  sobre el tema, no es un comentario, es ruido.
- **Nunca vendas.** Ni la oferta, ni el link, ni "pasate por mi perfil". Es la
  forma más rápida de que te bloquee justo la persona a la que querías llegar.
- **Temprano importa más acá que en cualquier lado.** Un comentario en la
  primera hora de un reel que después explota viaja con él.

## Lo que entregás

Dá **dos opciones de tipos distintos**, con su etiqueta, más una línea sobre
cuál publicarías y por qué. Pasá las dos por `/ig-human` primero: los
comentarios son cortos, así que una raya o una muletilla pesa más que en un
caption.

```
OPCIONES DE COMENTARIO  (en el reel de @cuenta sobre precios)

[6 · Comprobante]
Nosotros subimos la carta un 40% en marzo y perdimos exactamente un cliente,
el que nos ocupaba medio WhatsApp. Tardamos ocho meses en perderle el miedo.

[3 · No estar de acuerdo]
Coincido con lo del precio ancla. Lo que discutiría es hacerlo en plena
temporada. Lo probamos y nos costó un evento que ya estaba cerrado.

Publicaría el primero. Reconoce algo y tiene un número.
```

## Modo tanda

Para una ronda de interacción, pedí los 5 a 10 posteos como texto pegado en un
solo mensaje, devolvé un comentario para cada uno en un solo bloque, y llevá
una nota en `~/.claude/instagram/log.md` de a quién se comentó esta semana.
Comentar las mismas tres cuentas todos los días se nota, y parece exactamente
lo que es.

## Nunca

No publiques solo, no automatices comentarios y no uses un navegador para
publicar en nombre del usuario. La interacción automatizada viola las
Condiciones de uso de Instagram y hace que bloqueen acciones de la cuenta. Esta
skill escribe el comentario. El usuario lo publica.
