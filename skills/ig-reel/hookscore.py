#!/usr/bin/env python3
"""
hookscore.py - puntúa la primera frase de un Reel en las cinco cosas que tienen
en común los ganchos fuertes, y rankea varios entre sí.

Adaptación al español rioplatense de la herramienta original de Jake
Schincariol (MIT). Entiende ganchos en español y en inglés.

Qué es:  cinco heurísticas locales, calculadas en tu máquina solo a partir del
texto. Miden propiedades que suelen compartir los ganchos que retienen: un
largo que se dice en menos de tres segundos, algo concreto, algo en juego, lo
importante adelante y no al final, y alguien a quien se le habla.

Qué NO es:  un predictor de vistas. El autor original lo probó con 74 ganchos
reales (en inglés): separa bien un gancho real de uno escrito para ser malo
(AUC 0,83), pero casi no distingue los éxitos de un creador de sus fracasos
(AUC 0,56, donde 0,50 es tirar una moneda). Las listas en español son una
adaptación y no fueron medidas contra un corpus. Usalo para matar ganchos
flojos antes de grabar; para elegir entre dos buenos, confiá en tu gráfico de
retención.

Cada chequeo devuelve de 0 a 100. Más alto es mejor.

Uso
  python3 hookscore.py ganchos.txt            # un gancho por línea, rankeados
  python3 hookscore.py --hook "Perdí $1.800.000 por una cláusula."
  python3 hookscore.py ganchos.txt --json
"""

import argparse
import json
import re
import statistics
import sys

L = "A-Za-zÁÉÍÓÚÜÑáéíóúüñ"
WORD_RE = re.compile(rf"[{L}0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"\$\s?\d[\d,.]*"                                   # plata
    r"|\b\d[\d,.]*\s?"                                  # una cifra, con o
    r"(?:%|k\b|x\b|hrs?\b|hs\b|hours?\b|horas?\b|mins?\b|minutes?\b|minutos?\b"
    r"|days?\b|d[ií]as?\b|weeks?\b|semanas?\b|months?\b|mes(?:es)?\b|years?\b|a[nñ]os?\b"
    r"|lucas?\b|palos?\b|mil\b)?",                      # sin unidad
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Los ganchos hablados dicen los números en voz alta. "Cero pesos" y "veinte
# lucas" son tan concretos como "$0" y "$20.000". "Uno/una" y "primero" quedan
# afuera a propósito: casi siempre son relleno.
SPOKEN_NUMBERS = {
    # inglés
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
    # español
    "cero", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
    "diez", "once", "doce", "quince", "veinte", "treinta", "cuarenta",
    "cincuenta", "sesenta", "setenta", "ochenta", "noventa", "cien", "ciento",
    "cientos", "doscientos", "trescientos", "quinientos", "mil", "millón",
    "millon", "millones", "docena", "mitad", "doble", "triple",
}
MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
    "pesos", "peso", "dólares", "dolares", "dólar", "dolar", "lucas", "luca",
    "palos", "palo", "mangos", "guita", "plata", "facturación", "facturacion",
    "facturé", "facturamos", "ganancia", "ganancias", "sueldo", "alquiler",
    "porciento",
}

# Palabras que ponen algo en juego. Un gancho sin ninguna es una afirmación;
# con una, es una razón para seguir mirando.
STAKES = {
    # inglés
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first", "banned", "illegal", "worst", "hate", "hated", "wasted",
    "waste", "scam", "lie", "lied", "lying", "truth", "secret", "hidden",
    "stole", "stolen", "before", "until", "instead", "but", "except", "unless",
    "problem", "risk", "danger", "warning", "regret", "wish", "should",
    "shouldn't", "still", "already", "only", "without", "versus", "vs",
    "actually",
    # español
    "dejá", "deja", "pará", "basta", "nunca", "jamás", "jamas", "mal", "error",
    "errores", "perdí", "perdi", "perdimos", "perder", "pierden", "perdiendo",
    "costó", "costo", "cuesta", "cuestan", "fundí", "fundido", "fundimos",
    "quebré", "fracasé", "fracaso", "fracasó", "nadie", "ni", "renuncié",
    "despedido", "despidieron", "borré", "borrá", "cerré", "cerramos",
    "reemplazó", "reemplacé", "gratis", "pagué", "pagamos", "cobré", "cobran",
    "cobrás", "ahorré", "ahorramos", "primero", "primera", "prohibido",
    "ilegal", "peor", "odio", "odiaba", "desperdicié", "estafa", "mentira",
    "mentí", "verdad", "secreto", "oculto", "robé", "antes", "hasta", "pero",
    "excepto", "salvo", "sin", "problema", "riesgo", "peligro", "cuidado",
    "ojo", "arrepiento", "arrepentí", "ojalá", "deberías", "todavía", "ya",
    "solo", "sólo", "contra", "realmente", "posta", "nadie",
}

# Aperturas que gastan el primer segundo sin decir nada.
WEAK_OPENERS = [
    # inglés
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
    # español
    "hola", "holis", "buenas", "buen día", "buen dia", "bueno", "che",
    "chicos", "chicas", "gente", "hoy", "bienvenidos", "bienvenidas",
    "básicamente", "basicamente", "sinceramente", "la verdad", "escuchá",
    "eh", "o sea", "así que", "asi que", "quería", "queria", "quiero",
    "les quiero", "te quiero", "vamos a", "sabías", "sabias", "sabían",
    "alguna vez", "esto es", "hay", "en este", "en el", "uno de", "una de",
    "el tema", "les cuento", "te cuento", "como saben",
]

# Imperativos que se ganan el primer lugar.
IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
    "pará", "frená", "dejá", "robate", "copiá", "borrá", "probá", "mirá",
    "leé", "guardá", "guardalo", "usá", "armá", "hacé", "escribí", "mandá",
    "tomá", "empezá", "nunca", "siempre", "no", "poné", "fijate", "vení",
    "cambiá", "subí", "cobrá", "pedí", "olvidate", "anotá", "andá",
}

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll|dej[aá] de scrollear|no scrollees|no sigas (?:deslizando|scrolleando))"),
     "Arranca con \"dejá de scrollear\". Pedir atención demuestra que no te la ganaste."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how"
                r"|en (?:este|el) (?:video|reel)(?: de hoy)? (?:te|les) (?:voy|vamos) a"
                r"|hoy (?:te|les) voy a (?:mostrar|enseñar|contar)|(?:te|les) voy a mostrar c[oó]mo)\b"),
     "Introducción de video. Borrala y arrancá por la recompensa."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome |hola\b|holis\b|buenas\b|buen d[ií]a\b|qu[eé] tal\b|bienvenid[oa]s\b)"),
     "Saludo. Nadie entró al feed para que lo saluden."),
    (HASHTAG_RE,
     "Hashtag en el gancho. Los hashtags van al final del caption, si es que van."),
    (EMOJI_RE,
     "Emoji en el gancho. El texto en pantalla a tamaño gancho tiene lugar para palabras o para un emoji, no para los dos."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "$18.000" se dice como una palabra, así que acá también es una.
    return WORD_RE.findall(re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", text))


def norm(token):
    return token.lower().strip("'’")


def check_length(text):
    """El gancho tiene que llegar antes de que se mueva el pulgar. Unos dos segundos."""
    w = words(text)
    n = len(w)
    secs = n / 2.75                      # ~165 palabras por minuto, habladas
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > 60:                       # dos renglones de texto grande en pantalla
        score -= 12
    return clamp(score), f"{n} palabras, {chars} caracteres, ~{secs:.1f}s hablado (ideal 5-12 palabras)"


def check_specificity(text):
    """Una cosa concreta le gana a tres abstractas."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [norm(w) for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} dato(s) concreto(s)" + (f": {found}" if found else
                   " - ni un número, ni un nombre, nada verificable"))


def check_stakes(text):
    """Tensión, costo, negación. Algo que el que mira podría perder."""
    hits = [x for x in (norm(w) for w in words(text)) if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"\$\s?\d", text):
        markers.append("un precio")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marca(s) de tensión" + (f": {', '.join(markers[:4])}" if markers else
                                           " - no hay nada en juego en esta frase")
    return clamp(score), detail


def check_frontload(text):
    """La palabra interesante no puede estar en el lugar nueve."""
    w = words(text)
    if not w:
        return 0.0, "vacío"
    low = [norm(x) for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener == weak or opener.startswith(weak + " ") or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (token in STAKES or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "no hay ninguna palabra fuerte en la frase"
    elif payload <= 3:
        base = 100.0
        where = f"lo fuerte está en la palabra {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"lo fuerte está en la palabra {payload + 1}, se puede adelantar"
    else:
        base = 40.0
        where = f"lo fuerte está en la palabra {payload + 1}, demasiado tarde"
    detail = where + (f"; arranque flojo \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


SECOND_PERSON = re.compile(
    r"\b(?:you|your|you're|youre|yourself|vos|te|tu|tus|ti|contigo|ustedes|les"
    r"|ten[eé]s|sos|est[aá]s|quer[eé]s|pod[eé]s|sab[eé]s|hac[eé]s|necesit[aá]s|cobr[aá]s)\b",
    re.IGNORECASE)
FIRST_PERSON = re.compile(
    r"\b(?:i|my|me|we|our|yo|mi|mis|nosotros|nosotras|nuestro|nuestra|nuestros|nuestras|nos|conmigo)\b",
    re.IGNORECASE)
# El español no necesita decir "yo": "Perdí", "Vendimos", "Cerré" ya son
# primera persona. Pretérito en -é/-í y plural en -amos/-emos/-imos.
FIRST_PERSON_VERB = re.compile(r"\b[a-záéíóúñ]{2,}(?:[ée]|[íi])\b|\b[a-záéíóúñ]{2,}(?:amos|emos|imos)\b",
                               re.IGNORECASE)
NOT_VERBS = {"café", "aquí", "así", "allí", "ahí", "sí", "maní", "rubí", "también", "bebé",
             "primos", "próximos", "últimos", "mínimos", "óptimos", "legítimos", "décimos", "intimos", "proximos", "ultimos", "máximos", "íntimos", "ramos", "temos",
             "the", "she", "he", "we", "me", "be", "are", "were", "here", "there", "where",
             "one", "time", "like", "make", "take", "more", "some", "home", "were", "same",
             "este", "ese", "aquel", "que", "porque", "le", "se", "de", "te", "me", "mi", "ti",
             "si", "ni", "ji", "hoy", "muy", "noche", "leche", "nadie", "mientras", "tarde",
             "siempre", "grande", "sobre", "entre", "mente", "gente", "nombre", "hombre",
             "postre", "parte", "suerte", "fuerte", "torre", "carne", "frase", "base"}


def first_person_verbs(text):
    return [m.group(0) for m in FIRST_PERSON_VERB.finditer(text)
            if m.group(0).lower() not in NOT_VERBS
            and not m.group(0).lower().endswith(("mente", "nte", "che", "re", "de", "se", "le", "ne", "me", "te", "ve", "pe", "be", "ce", "ge", "que"))]


# Voseo: "acertás", "tenés", "venís" (presente) y "acertá", "vení" (imperativo).
NOT_VOSEO = {"más", "mas", "después", "despues", "además", "jamás", "atrás", "país", "través",
             "inglés", "francés", "interés", "café", "aquí", "así", "allí", "ahí", "está",
             "también", "mamá", "papá", "sofá", "menú", "maní", "ají", "bebé", "recién", "quién",
             "según", "algún", "ningún", "acá", "allá", "mitá", "está", "será", "habrá", "irá"}
VOSEO_RE = re.compile(r"\b[a-záéíóúñ]{3,}(?:ás|és|ís)\b", re.IGNORECASE)


def voseo(text):
    return [m.group(0) for m in VOSEO_RE.finditer(text) if m.group(0).lower() not in NOT_VOSEO]


def voseo_imperative(token):
    t = token.lower()
    return len(t) > 3 and t[-1] in "áéí" and t not in NOT_VOSEO


def check_address(text):
    """Le habla a alguien, o queda flotando en el aire."""
    w = [norm(x) for x in words(text)]
    if SECOND_PERSON.search(text) or voseo(text):
        return 100.0, "le habla al que mira"
    if w and (w[0] in IMPERATIVES or voseo_imperative(w[0])):
        return 90.0, f"arranca con un imperativo (\"{w[0]}\")"
    if FIRST_PERSON.search(text) or first_person_verbs(text):
        return 70.0, "primera persona, sin nombrar al que mira"
    return 35.0, "tercera persona, no le habla a nadie"


CHECKS = ["LARGO", "CONCRETO", "EN JUEGO", "ARRANQUE", "DESTINATARIO"]


def run(text):
    results = {
        "LARGO": check_length(text),
        "CONCRETO": check_specificity(text),
        "EN JUEGO": check_stakes(text),
        "ARRANQUE": check_frontload(text),
        "DESTINATARIO": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # La propiedad más débil pone el techo: con una sola mala, el pulgar sigue.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FUERTE" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "DÉBIL")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nPUNTAJE DEL GANCHO", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'TOTAL':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DESCALIFICA  {f}", file=out)
    if verdict != "FUERTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Lo más flojo: {weakest}. Arreglá eso y volvé a correrlo.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nRANKING DE GANCHOS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        más flojo: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        descalifica: {f}", file=out)
    print("\nGrabá el primero. Si el primero está debajo de 50, ninguno de estos es el gancho.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Puntúa un gancho de Reel en cinco propiedades.")
    ap.add_argument("input", nargs="?", default="-", help="archivo con un gancho por línea, o -")
    ap.add_argument("--hook", help="puntuar un solo gancho pasado por línea de comandos")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("no hay nada para puntuar", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
