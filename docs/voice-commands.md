# Voice commands

<!-- agent-hint
covers: the intent, the category words, the default collection per language and the locales
source: __init__.py, locale/*/joke.intent, locale/*/*.voc, locale/*/*.dialog
generated: no
verify: python3 docs/check_examples.py
see: docs/joke-collections.md
-->

This page lists what you can say to the skill and what it answers.

## Examples

The skill has one intent, `joke.intent`.
The file `locale/<language>/joke.intent` holds its sentences.
These examples are for `en-US`.

| You say | Dialog file | It answers, for example |
|---|---|---|
| "tell me a joke" | `dad_jokes` | "I'll call you later." Don't call me later, call me Dad. |
| "make me laugh" | `dad_jokes` | "I'm sorry." "Hi sorry, I'm dad" |
| "do you know any Chuck Norris jokes" | `chuck_norris_jokes` | A diff between your code and Chuck Norris's is infinite. |
| "do you know any programmer jokes" | `dev_jokes` | !false, it's funny because it's true |
| "tell me a wordplay joke" | `general_jokes` | A farmer is asked how many sheep he has. "No idea. Every time I start counting, I fall asleep." |
| "tell me a joke about dentists" | `no_joke` | i could not find any joke about dentists |
| "tell me a joke about puns" | `no_joke` | i could not find any joke about puns |

The last row shows that a category word must match as a whole word.
The `en-US` words for this category include `pun`, but not `puns`.

## Categories

A sentence can name a category, for example "tell me a joke about blondes".
The skill looks for the words of each category in that part of the sentence.
It ignores case, accents and punctuation.
It tries the categories in the order of this table, and the first match wins.

| Order | Category | `en-US` words | Dialog file |
|---|---|---|---|
| 1 | `chuck_norris` | chuck norris | `chuck_norris_jokes` |
| 2 | `dad` | Dad | `dad_jokes` |
| 3 | `programmer` | Programmer, developer, programmers, developers, coders, coder | `dev_jokes` |
| 4 | `pun` | Wordplay, pun, quip | `puns`, else `general_jokes` |
| 5 | `beauf` | redneck, crude, raunchy | `beauf_jokes` |
| 6 | `blondes` | blonde, blondes, dumb blonde | `blondes_jokes` |
| 7 | `dark` | dark, dark humor, morbid | `dark_jokes` |
| 8 | `edgy` | edgy, dirty, naughty, risque | `edgy_jokes` |

The words of each language are in `locale/<language>/<category>.voc`.

The skill speaks `no_joke.dialog`, which names what you asked for, in two cases:

- The words match no category.
- The category is `beauf`, `blondes`, `dark` or `edgy`, and the language has no dialog file for it.

Only `fr-FR` has `dark_jokes.dialog`.
A request for dark humor in another language gets the `no_joke` answer ([issue 198](https://github.com/OpenVoiceOS/ovos-skill-icanhazdadjokes/issues/198)).
In `pt-BR`, this is not true when the category part of the sentence holds `piada`, a `pun` word.

Some words match two categories, so the second category does not answer to them ([issue 197](https://github.com/OpenVoiceOS/ovos-skill-icanhazdadjokes/issues/197)):

| Language | Word | Categories | Result |
|---|---|---|---|
| `cs-CZ` | peprný | `beauf`, `edgy` | A `beauf` joke |
| `kab` | imcumen | `dark`, `edgy` | The `no_joke` answer |
| `pt-BR` | piada de mau gosto | `pun`, `beauf` | A general joke |
| `pt-BR` | piada de humor negro | `pun`, `dark` | A general joke |
| `pt-BR` | piada picante | `pun`, `edgy` | A general joke |
| `ru-RU` | пошлые | `beauf`, `edgy` | A `beauf` joke |

A `pt-BR` row applies when the category part holds the whole phrase, with `piada` in it.

## Requests without a category

The language of the session selects the collection.

| Language code starts with | Dialog file |
|---|---|
| `pt` | `puns`, else `general_jokes` |
| `cs`, `es`, `eu`, `gl`, `hu`, `it`, `pl`, `sv` | `dev_jokes` |
| any other | `dad_jokes` |

The `else` part applies when the language has no `puns.dialog` file.
Only `pt-PT` has that file.

## Languages

Each sentence in this table asks for a plain joke.
It comes from the `joke.intent` file of that language.

| Language | You say | Dialog file that answers |
|---|---|---|
| `pt-PT` | "faz-me rir" | `puns` |
| `pt-BR` | "me anima com uma piada" | `general_jokes` |
| `es-CO` | "hazme reír" | `dev_jokes` |
| `fr-FR` | "fais-moi rire" | `dad_jokes` |
| `it-IT` | "fammi ridere" | `dev_jokes` |
| `de-DE` | "Erzähl mir einen Witz" | `dad_jokes` |
| `nl-NL` | "vertel eens een mop" | `dad_jokes` |
| `da-DK` | "fortæl mig en vittighed" | `dad_jokes` |
| `kab` | "ini-yi ccetla n baba" | `dad_jokes` |
| `hi-IN` | not supported | not supported |
| `bn-IN` | not supported | not supported |
| `mwr` | not supported | not supported |
| `ca-ES` | "conta un acudit graciós" | `dad_jokes` |
| `cs-CZ` | "rozesměj mě" | `dev_jokes` |
| `en-US` | "crack a joke" | `dad_jokes` |
| `es-ES` | "sabes algún chiste" | `dev_jokes` |
| `eu-ES` | "kontadazu txiste bat" | `dev_jokes` |
| `fa-IR` | "منو بخندون" | `dad_jokes` |
| `gl-ES` | "cóntame un chiste" | `dev_jokes` |
| `hu-HU` | "mondj egy viccet" | `dev_jokes` |
| `lt-LT` | "pasakyk juokelį" | `dad_jokes` |
| `pl-PL` | "rozśmiesz mnie" | `dev_jokes` |
| `ru-RU` | "рассмеши меня" | `dad_jokes` |
| `sv-SE` | "säg ett skämt" | `dev_jokes` |

The `kab` sentence in the table also fits a `{query}` template, with `baba` as the category.
`baba` is the `kab` word for the `dad` category, so the answer is a dad joke in both cases.

---

[Home](index.md) · [Next →](joke-collections.md)
