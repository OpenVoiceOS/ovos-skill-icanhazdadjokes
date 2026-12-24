#!/usr/bin/env python3
"""Compare the tables and lists in the pages with the source files.

Reads __init__.py, pyproject.toml and locale/ as text. Imports only the
standard library. Exits 1 on a difference.
"""
import ast
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "locale"
SKILL = (ROOT / "__init__.py").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
INDEX = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
VOICE = (ROOT / "docs" / "voice-commands.md").read_text(encoding="utf-8")
FILES = (ROOT / "docs" / "joke-collections.md").read_text(encoding="utf-8")

LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
# README "Result" column
RESULTS = {"Dad joke": "dad_jokes", "Chuck Norris joke": "chuck_norris_jokes",
           "Programmer joke": "dev_jokes", "General joke": "general_jokes",
           "No joke": "no_joke"}
# voice-commands "Result" column of the shared words
SHARED_RESULTS = {"A `beauf` joke": "beauf_jokes",
                  "A general joke": "general_jokes",
                  "The `no_joke` answer": "no_joke"}
SMALL = 20

LANGS = sorted(d.name for d in LOCALE.iterdir() if d.is_dir())
errors = []


def same(label, documented, actual):
    print(f"checked {label}")
    if documented != actual:
        errors.append(f"{label}: page has {documented!r}, source has {actual!r}")


def lines(path):
    if path.suffix == ".voc" and not path.is_file():
        return []  # voc_match gives False for a missing .voc file
    text = path.read_text(encoding="utf-8")
    return [s for s in (l.strip() for l in text.splitlines())
            if s and not s.startswith("#")]


def rows(page, header):
    """Cells of the table whose header row starts with ``header``."""
    body = page.split(f"\n{header}", 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    return [[c.strip() for c in line.strip("|").split("|")] for line in body]


def code(cell):
    return re.findall(r"`([^`]+)`", cell)


def function(name):
    for node in ast.walk(ast.parse(SKILL)):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    raise SystemExit(f"no function {name} in __init__.py")


def constant(name):
    for node in ast.parse(SKILL).body:
        if isinstance(node, ast.Assign) and node.targets[0].id == name:
            return ast.literal_eval(node.value)
    raise SystemExit(f"no constant {name} in __init__.py")


def category_order():
    """[(category, dialog)] in the order _handle_category tries them."""
    out = []
    node = next(n for n in function("_handle_category").body
                if isinstance(n, ast.If) and "voc_match" in ast.dump(n.test))
    while isinstance(node, ast.If):
        voc = next(k.value.value for k in node.test.keywords
                   if k.arg == "voc_filename")
        call = node.body[0].value
        if call.func.attr == "_speak_puns":
            out.append((voc, "puns, else general_jokes"))
        else:
            out.append((voc, call.args[0].value))
        if len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If):
            node = node.orelse[0]
        else:
            break
    return out + [(n, f"{n}_jokes") for n in constant("LOCAL_CATEGORIES")]


def default_rule():
    """(prefix that selects puns, languages that select dev_jokes)."""
    node = function("_speak_default_joke").body[0]
    pun_prefix = node.test.args[0].value
    dev = node.orelse[0]
    same("default rule dialogs",
         ["_speak_puns", "dev_jokes", "dad_jokes"],
         [node.body[0].value.func.attr, dev.body[0].value.args[0].value,
          dev.orelse[0].value.args[0].value])
    return pun_prefix, [e.value for e in dev.test.comparators[0].elts]


ORDER = category_order()
PUN_PREFIX, DEV_LANGS = default_rule()


def default_dialog(lang):
    if lang.startswith(PUN_PREFIX):
        return "puns" if (LOCALE / lang / "puns.dialog").is_file() else "general_jokes"
    return "dev_jokes" if lang.split("-")[0] in DEV_LANGS else "dad_jokes"


def plain(text):
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn"
                   and c not in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")


def template(line):
    out = ""
    for char in line:
        out += {"(": "(?:", "[": "(?:", ")": ")", "]": ")?", "|": "|",
                " ": " *"}.get(char, re.escape(char))
    # {query} takes whole words only
    return out.replace(re.escape("{") + "query" + re.escape("}"),
                       r"(?<![^ ])(?P<query>\S.*?)(?![^ ])")


def templates_matching(sentence, lang):
    found = (re.fullmatch(f" *{template(t)} *", sentence, re.I)
             for t in lines(LOCALE / lang / "joke.intent"))
    return [m.groupdict().get("query") for m in found if m]


def matches(words, text):
    """voc_match: a word matches as whole words inside the text."""
    return any(re.search(rf"\b{re.escape(plain(w))}\b", plain(text), re.I)
               for w in words)


def category_dialog(query, lang):
    """The dialog the skill speaks for a category request."""
    for name, dialog in ORDER:
        if matches(lines(LOCALE / lang / f"{name}.voc"), query):
            if dialog.startswith("puns"):
                dialog = "puns" if (LOCALE / lang / "puns.dialog").is_file() else "general_jokes"
            if (LOCALE / lang / f"{dialog}.dialog").is_file():
                return dialog
            break
    return "no_joke"


def resolve(sentence, lang="en-US"):
    """(dialog the skill speaks, query) for a sentence of joke.intent."""
    queries = templates_matching(sentence, lang)
    if not queries:
        errors.append(f"{sentence!r} matches no template of {lang}/joke.intent")
        return None, None
    if None in queries:
        return default_dialog(lang), None
    return category_dialog(queries[0], lang), queries[0]


def answers(dialog, query, lang="en-US"):
    found = lines(LOCALE / lang / f"{dialog}.dialog")
    return [l.replace("{query}", query.lower()) if query else l for l in found]


for page, header, label in ((README, "| You say | Result |", "README"),
                            (VOICE, "| You say | Dialog file | It", "voice-commands")):
    for said, result, answer in rows(page, header):
        dialog, query = resolve(said.strip('"'))
        documented = RESULTS.get(result) if label == "README" else code(result)[0]
        same(f"{label} dialog of {said}", documented, dialog)
        if dialog:
            same(f"{label} answer to {said}", True,
                 answer in answers(dialog, query))

for said, lang in re.findall(r'"([^"]+)" \(`([\w-]+)`\)', README):
    same(f"README sentence of {lang}", True,
         said in lines(LOCALE / lang / "joke.intent"))

documented = [(int(n), code(c)[0], w, code(d)) for n, c, w, d in
              rows(VOICE, "| Order | Category |")]
actual = [(i, name, ", ".join(lines(LOCALE / "en-US" / f"{name}.voc")),
           d.split(", else ")) for i, (name, d) in enumerate(ORDER, 1)]
same("category table", documented, actual)

prefixes, dialogs = zip(*rows(VOICE, "| Language code starts with |"))
same("default table prefixes", [code(p) for p in prefixes],
     [[PUN_PREFIX], DEV_LANGS, []])
same("default table dialogs", [code(d) for d in dialogs],
     [["puns", "general_jokes"], ["dev_jokes"], ["dad_jokes"]])

table = rows(VOICE, "| Language | You say |")
same("language table order", [code(r[0])[0] for r in table],
     LEADERS + [l for l in LANGS if l not in LEADERS])
for cell, said, dialog in table:
    lang = code(cell)[0]
    if lang not in LANGS:
        same(f"language {lang}", [said, dialog], ["not supported"] * 2)
        continue
    said = said.strip('"')
    same(f"sentence of {lang}", True, said in lines(LOCALE / lang / "joke.intent"))
    same(f"default dialog of {lang}", code(dialog), [default_dialog(lang)])
    # a sentence that also fits a {query} template gets the same collection
    for query in filter(None, templates_matching(said, lang)):
        same(f"{lang} sentence read as category {query!r}",
             code(dialog), [category_dialog(query, lang)])

categories = [name for name, _ in ORDER]
shared = []
for lang in LANGS:
    vocs = {n: lines(LOCALE / lang / f"{n}.voc") for n in categories}
    for word in dict.fromkeys(w.lower() for n in categories for w in vocs[n]):
        found = [n for n in categories if matches(vocs[n], word)]
        if len(found) > 1:
            shared.append((lang, word, found, category_dialog(word, lang)))
same("shared words",
     [(code(l)[0], w, code(c), SHARED_RESULTS.get(r)) for l, w, c, r in
      rows(VOICE, "| Language | Word |")], shared)

same("dark_jokes languages", ["fr-FR"],
     [l for l in LANGS if (LOCALE / l / "dark_jokes.dialog").is_file()])
same("puns languages", ["pt-PT"],
     [l for l in LANGS if (LOCALE / l / "puns.dialog").is_file()])

file_table = {}
for name, _, where in rows(FILES, "| Dialog file |"):
    file_table[code(name)[0]] = (LANGS if where == f"all {len(LANGS)}"
                                 else code(where))
collections = sorted({p.stem for p in LOCALE.glob("*/*.dialog")} - {"no_joke"})
same("dialog file table", dict(sorted(file_table.items())),
     {n: [l for l in LANGS if (LOCALE / l / f"{n}.dialog").is_file()]
      for n in collections})

documented = {}
for item in re.findall(r"^- `([\w-]+)`: (.+)\.$", FILES, re.M):
    documented[item[0]] = [(n, int(c)) for n, c in
                           re.findall(r"`(\w+)` \((\d+)\)", item[1])]
actual = {}
for lang in LANGS:
    small = [(n, len(lines(LOCALE / lang / f"{n}.dialog")))
             for n in collections if (LOCALE / lang / f"{n}.dialog").is_file()]
    small = [(n, c) for n, c in small if c < SMALL]
    if small:
        actual[lang] = small
same("small collections", documented, actual)

same("locale count on the index",
     int(re.search(r"(\d+) locales", INDEX).group(1)), len(LANGS))

project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
name = re.search(r'^name = "([^"]+)"', project, re.M).group(1)
same("install line", re.search(r"^uv pip install .* (\S+)$", README, re.M).group(1), name)
entry = re.search(r'entry-points\."ovos\.plugin\.skill"\]\n"([^"]+)"', project).group(1)
same("skill ID", re.search(r"skill ID is `([^`]+)`", README).group(1), entry)

for error in errors:
    print(f"DIFF {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
