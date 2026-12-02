#!/usr/bin/env python3
"""
caption.py - revisa un caption de Instagram y muestra exactamente lo que se ve
en el feed antes del "... más".

Adaptación al español rioplatense de la herramienta original de Jake
Schincariol (MIT). Entiende captions en español y en inglés.

Uso
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "hamburguesas en paraná,happy hour"
  python3 caption.py caption.txt --json

--- texto original ---

Instagram gives a caption about 125 characters in the feed and hides the rest
behind a tap. Almost every caption that fails, fails there: the hook is in
sentence three, or the first line is a greeting, or the whole thing opens on a
hashtag. This prints the visible window as a box so you can read it the way a
scrolling stranger does, then checks the eight things that are worth checking.

The 125-character cut is an approximation. The real number moves with the
device, the font size and where your line breaks fall, which is exactly why
you want a margin rather than a caption engineered to end at 125. Change it
with --truncate if you want to test a tighter one.

Usage
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "proposal software,client contract"
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMIT = 2200             # Instagram's hard caption limit.
TRUNCATE = 125           # Roughly where the feed cuts to "... more".
HASHTAG_LIMIT = 5        # Instagram's cap per post or reel since 18 Dec 2025,
                         # down from 30. Announced by the @Creators account:
                         # "using fewer (up to 5) more targeted hashtags,
                         # rather than many generic ones, can improve both your
                         # content's performance and people's experience".

HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9_]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app)/\S*",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}\b", re.MULTILINE)

ASKS = [
    (re.compile(r"(?i)\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "comment a keyword"),
    (re.compile(r"(?i)\b(?:dm|message) me\b"), "DM me"),
    (re.compile(r"(?i)\bsave (?:this|it)\b"), "save this"),
    (re.compile(r"(?i)\bshare (?:this|it)\b"), "share this"),
    (re.compile(r"(?i)\bfollow (?:me|for)\b"), "follow"),
    (re.compile(r"(?i)\blink in (?:my )?bio\b"), "link in bio"),
    (re.compile(r"(?i)\b(?:swipe|tap) (?:through|left|right|for|to)\b"), "swipe or tap"),
    (re.compile(r"(?i)\btell me\b|\bwhat would you\b|\bwhich one\b"), "answer a question"),
    # español (voseo y neutro)
    (re.compile(r"\b(?:[Cc]oment[aá]|[Ee]scrib[ií]|[Cc]omenten|[Ee]scriban|[Pp]on[eé]) (?:la palabra |\")?[A-ZÁÉÍÓÚÑ0-9]{2,}\b"), "comentar una palabra clave"),
    (re.compile(r"(?i)\b(?:mand[aá]me|escrib[ií]me|mandanos|escribinos)\b(?: (?:un )?(?:dm|mensaje|md|privado))?|\bpor (?:dm|md|privado)\b"), "mandame un mensaje"),
    (re.compile(r"(?i)\bcoment[aá] (?:tu|el|la|los|las|cómo|como|abajo|qué|que)\b|\bdejá tu comentario\b"), "comentar"),
    (re.compile(r"(?i)\bguard[aá](?:lo|la|te)?\b|\bguarden\b"), "guardar"),
    (re.compile(r"(?i)\bcompart[ií](?:lo|la)?\b|\bcomp[aá]rtelo\b|\bm[aá]ndaselo\b|\bmandáselo\b"), "compartir"),
    (re.compile(r"(?i)\bsegu[ií](?:me|nos)\b|\bs[ií]gueme\b"), "seguir"),
    (re.compile(r"(?i)\blink en (?:la |mi )?(?:bio|perfil)\b"), "link en la bio"),
    (re.compile(r"(?i)\b(?:deslizá|pasá|tocá)\b"), "deslizar o tocar"),
    (re.compile(r"(?i)\bcontame\b|\bdecime\b|\bcontanos\b|¿cu[aá]l (?:eleg|prefer)|¿qu[eé] har[ií]as\b"), "responder una pregunta"),
    (re.compile(r"(?i)\breserv[aá]\b|\breservá tu\b|\bhac[eé] tu reserva\b|\bped[ií] (?:por|ya)\b"), "reservar o pedir"),
    (re.compile(r"(?i)\betiquet[aá] (?:a|al)\b"), "etiquetar"),
]

FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily",
               "#parati", "#paratii", "#paratipage", "#explorar", "#tendencia", "#tendencias",
               "#viralargentina", "#reelsargentina", "#seguidores", "#megusta", "#instamood",
               "#siguemeytesigo", "#likeforlike", "#follow4follow"}


def visible_window(text, cut):
    """What the feed shows. Instagram cuts mid-word, so this does too."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  LO QUE SE VE EN EL FEED", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... más" if truncated else "(entra todo el caption)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LARGO", "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} de más"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("PRIMERA LÍNEA", "FAIL", "el caption arranca con una línea vacía")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMERA LÍNEA", "FAIL",
            "arranca con un hashtag o una mención, en el único lugar que vale una frase")
    elif len(first_line) > cut:
        add("PRIMERA LÍNEA", "WARN",
            f"{len(first_line)} caracteres, así que se corta en {cut} a mitad de idea. "
            "Bien si el corte deja intriga, mal si corta una frase a la mitad")
    else:
        add("PRIMERA LÍNEA", "PASS", f"{len(first_line)} caracteres, se ve entera")

    add("GANCHO CONCRETO", "PASS" if CONCRETE_RE.search(window) else "WARN",
        f"{len(CONCRETE_RE.findall(window))} número(s) o nombre(s) en la parte visible"
        + ("" if CONCRETE_RE.search(window) else " - nada verificable antes del toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FAIL", f"{len(tags)} hashtags, pasa el límite de Instagram de {HASHTAG_LIMIT}. "
                                "Los que pasan del quinto no cuentan y el bloque se ve viejo")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "WARN", f"{len(tags)} hashtags, en el límite, y "
                                f"{len(filler)} son genéricos. Usá los cinco en temas")
    elif filler:
        add("HASHTAGS", "WARN", f"{len(tags)} hashtags, {len(filler)} genéricos "
                                f"({', '.join(filler[:3])}). Esos no describen nada")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("UBICACIÓN TAGS", "PASS", "no hay hashtags")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("UBICACIÓN TAGS", "WARN", "hay un hashtag en la parte visible, "
                                     "gastando lugar del feed en una etiqueta")
    else:
        add("UBICACIÓN TAGS", "PASS", "los hashtags están debajo del corte")

    add("LINKS", "WARN" if links else "PASS",
        f"{len(links)} link(s) en el caption, y en el caption no se pueden tocar. "
        f"Pasalo a la bio o al mensaje privado" if links else "no hay links muertos en el texto")

    if len(asks) == 1:
        add("UN PEDIDO", "PASS", f"un solo pedido: {asks[0]}")
    elif not asks:
        add("UN PEDIDO", "WARN", "no pide nada. Decidí para qué es este posteo")
    else:
        add("UN PEDIDO", "WARN", f"{len(asks)} pedidos ({', '.join(asks)}). "
                               "Dos pedidos es lo mismo que ninguno")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} cada 100 caracteres"
        + (" - se lee como decoración" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add("BÚSQUEDAS", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} en la parte visible" if found else "")
            + (f". Faltan: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "ARREGLAR" if fails else ("REVISAR" if warns else "LISTO")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"REVISIÓN DE CAPTION  ·  {a['characters']} / {a['limit']} caracteres  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} pedido(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<16} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VEREDICTO  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Lint an Instagram caption.")
    ap.add_argument("input", nargs="?", default="-", help="caption file, or - for stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"characters shown before '... more' (default {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="comma-separated terms you want to be found for")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "LISTO" else 1)


if __name__ == "__main__":
    main()
