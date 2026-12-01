# Skills de Instagram para Claude, en español

Adaptación al español rioplatense de
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
de Jake Schincariol (licencia MIT). El original en inglés está en `README.en.md`.

Trece skills que te ayudan a manejar una cuenta de Instagram. **No publican nada:
escriben, y vos publicás.** No piden contraseñas, no se conectan a Instagram y
los scripts no usan internet.

## Qué cambió respecto del original

- Las 13 skills están traducidas, con voseo y ejemplos locales.
- `hookscore.py`, `beats.py`, `caption.py`, `detect.py` y `swipe.py` entienden
  español (números hablados como "lucas" o "palos", precios tipo `$18.000`,
  saludos, voseo, "dejá de scrollear", etc.) sin perder el inglés, y muestran
  los resultados en español.
- `slop.json` (la lista del humanizador) es nueva, con muletillas típicas en
  español. Ya no limpia muletillas en inglés.
- Las 26 fórmulas de ganchos (`hooks.json`) y la rúbrica del perfil
  (`rubric.json`) están traducidas.
- Las listas en español son una adaptación: no se midieron contra un corpus
  como hizo el autor con el inglés.

## Comandos

| comando | qué hace |
| --- | --- |
| `/ig-reel` | Una idea en un Reel: tres ganchos puntuados, guion, texto en pantalla y tiempos. |
| `/ig-viral` | Busca qué está funcionando en tu rubro y arma referencias. |
| `/ig-caption` | El caption, revisado: muestra lo que se ve antes del "... más". |
| `/ig-carousel` | Carruseles: portada, texto de cada placa y archivos de 1080x1350. |
| `/ig-story` | La secuencia de historias del día y qué sticker va en cada una. |
| `/ig-profile` | Puntúa tu perfil sobre 100 y reescribe lo que pierde puntos. |
| `/ig-plan` | La semana: qué publicar, cuándo y con quién interactuar. |
| `/ig-human` | El humanizador: saca muletillas y marcas de IA, y puntúa el texto. |
| `/ig-comment` | Comentarios en posteos ajenos que no suenan a bot. |
| `/ig-reply` | Respuestas a los comentarios de tus posteos, ordenadas por valor. |
| `/ig-dm` | Mensajes privados: entrega por palabra clave, colaboraciones, seguimientos. |
| `/ig-repurpose` | Un video, podcast o newsletter en una semana de reels y carruseles. |
| `/ig-audit` | Analiza lo que ya publicaste y dice qué hacer más y qué dejar. |

## Instalación

```bash
cp -r skills/ig-* ~/.claude/skills/
mkdir -p ~/.claude/instagram && cp -n templates/voice.md ~/.claude/instagram/voice.md
```

Después completá `~/.claude/instagram/voice.md` (o mandale a Claude tres de tus
reels o captions y pedile que lo arme). Todas las skills lo leen.
