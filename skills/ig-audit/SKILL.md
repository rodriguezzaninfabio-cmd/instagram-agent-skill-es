---
name: ig-audit
description: >-
  Análisis de lo que el usuario ya publicó: qué reels funcionaron de verdad,
  por qué, y qué dejar de hacer. Usala cuando el usuario pegue sus
  estadísticas de Instagram o publicaciones pasadas y pregunte "qué está
  funcionando", "por qué esto no anduvo", "leé mis estadísticas", "auditá mi
  contenido", o quiera saber qué hacer más.
---

# ig-audit

La única fuente honesta de lo que funciona para una cuenta es esa cuenta. Cada
regla de cada guía de Instagram, incluidas las de este paquete, es una
suposición. Los últimos 30 posteos del usuario son la evidencia.

Escribí en español rioplatense (voseo) salvo que `voice.md` diga otra cosa.

## Lo que necesitás

Pedí lo que el usuario tenga:

- Estadísticas por posteo: vistas, alcance, interacciones, tiempo de
  reproducción, guardados, compartidos, seguidores nuevos, y qué parte del
  alcance vino de gente que no sigue la cuenta. Las capturas sirven.
- O el gráfico de retención de su mejor y su peor reel recientes. Esa sola
  captura vale más que todo lo demás junto.
- O solo los posteos y sus vistas, que alcanza para una primera pasada.

Leé también `~/.claude/instagram/log.md` si existe, porque registra qué
fórmula de gancho usó cada posteo.

## Qué medir de verdad

Las vistas a secas son el número menos útil de la pantalla, porque dependen
sobre todo de cuánta gente ya sigue la cuenta. Calculá esto en cambio, y
mostrá las cuentas:

| métrica | cómo | qué te dice |
| --- | --- | --- |
| **Múltiplo sobre lo normal** | vistas / mediana de vistas de la propia cuenta | si fue un éxito de verdad o un día normal |
| **Alcance a no seguidores** | % del alcance de gente que no sigue | si viajó o no |
| **Retención a los 3s** | los que siguen a los 3s / los que empezaron | si el gancho funcionó. Es la nota del gancho. |
| **Tiempo promedio de reproducción** | directo de las estadísticas | si el medio funcionó |
| **Envíos por alcance** | compartidos / alcance | la señal más fuerte que te podés ganar. Mandar algo es poner tu nombre. |
| **Seguidores por alcance** | seguidores nuevos / alcance | si el perfil convirtió la atención |

Ordená por múltiplo y por envíos por alcance, no por vistas. Un reel con 4.000
vistas y 90 envíos le ganó al de 60.000 vistas y 11.

## Después buscá el patrón

Con los cinco de arriba y los cinco de abajo lado a lado, buscá qué los separa,
y animate a concluir algo que al usuario no le va a gustar:

- **Retención a los 3 segundos.** Si arriba y abajo difieren acá, es el gancho
  y nada más, y todo lo que viene después es una distracción.
- **Fórmula de gancho.** ¿Qué números de `ig-reel/hooks.json` están en los
  cinco de arriba?
- **Formato.** Reel, carrusel, imagen sola.
- **Largo.** Agrupá en menos de 15s, de 15 a 30s, de 30 a 60s, más de 60s.
- **Tema.**
- **Si el usuario respondió comentarios en la primera hora.**
- **Día y hora.** Mirá esto **al final** y solo si lo demás no muestra nada.
  Casi nunca es la causa y es donde la gente quiere que esté.

Planteá cada hallazgo como una afirmación con la evidencia al lado, y decí qué
tan seguro es. Con 30 posteos se puede ver un patrón. Con 6 no, y decirlo es
mejor que inventar uno.

## La distinción que ahorra meses

**Un reel que tiene vistas y no suma seguidores no es un reel fallado, es un
problema de perfil.** Un reel sin vistas es un problema de gancho. Separá las
dos cosas antes de recomendar nada. Si el alcance a no seguidores es alto y
los seguidores por alcance son bajos, dejá de reescribir ganchos y andá a
`/ig-profile`.

## Lo que entregás

```
AUDITORÍA  ·  31 posteos  ·  12 jun - 5 sep  ·  mediana de vistas 4.100

LOS 5 MEJORES POR MÚLTIPLO
  18,2x  #3  Nadie te dice        74.600 vistas  62% no seguidores  ret@3s 71%  128 envíos
   6,4x  #1  Confesión de costo   26.300 vistas  48% no seguidores  ret@3s 64%   71 envíos
  ...

LOS 5 PEORES
   0,3x  #11 Lista con favorito    1.200 vistas   9% no seguidores  ret@3s 31%    2 envíos
  ...

LO QUE DICEN LOS DATOS
1. La retención a los 3 segundos es toda la historia. Los de arriba promedian
   66%, los de abajo 33%. Todo lo demás que te preocupa viene después de los
   primeros dos segundos.
2. Los posteos donde el que quedaba mal eras vos: promedio 8,1x contra 0,9x del
   resto. n=5. Es la señal más fuerte y no está ni cerca.
3. Las listas de productos tienen vistas y nada más. Mucho alcance, ni envíos
   ni seguidores. Tres de tus cinco peores.
4. El día de la semana no muestra nada. Los martes y los viernes están dentro
   del ruido. Dejá de optimizarlo.

DEJÁ DE HACER: listas.
HACÉ MÁS: los que tienen un costo que pagaste y un número.
```

Después pasale las conclusiones a `/ig-plan` para que la semana que viene se
arme con la evidencia del propio usuario y no con valores por defecto, y a
`/ig-viral` para que las referencias se filtren por las fórmulas que funcionan
para esta cuenta en particular.
