# Joke collections

<!-- agent-hint
covers: the dialog files, the small collections and the origin of the translations
source: locale/*/*.dialog, locale/*/*.voc, __init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/voice-commands.md, README.md
-->

This page describes the files that hold the jokes.
It helps you to know what a user can hear in each language.

## Files

The jokes are in `locale/<language>/<name>.dialog`, one joke on each line.
The skill speaks one line at random.

| Dialog file | What it holds | Languages that have it |
|---|---|---|
| `dad_jokes` | Dad jokes | all 21 |
| `dev_jokes` | Programmer jokes | all 21 |
| `chuck_norris_jokes` | Chuck Norris jokes | all 21 |
| `general_jokes` | General jokes | all 21 |
| `puns` | Puns | `pt-PT` |
| `beauf_jokes` | Crude jokes | all 21 |
| `blondes_jokes` | Blonde jokes | all 21 |
| `edgy_jokes` | Sexual jokes | all 21 |
| `dark_jokes` | Dark humor | `fr-FR` |

A request without a category never uses `beauf_jokes`, `blondes_jokes`, `edgy_jokes` or `dark_jokes`.

## Small collections

Each of these files holds fewer than 20 jokes, so a user hears the same jokes again soon:

- `cs-CZ`: `chuck_norris_jokes` (12).
- `es-CO`: `chuck_norris_jokes` (16).
- `es-ES`: `chuck_norris_jokes` (16).
- `eu-ES`: `dev_jokes` (2), `general_jokes` (3).
- `fr-FR`: `chuck_norris_jokes` (12), `dad_jokes` (12).
- `gl-ES`: `dev_jokes` (14).
- `hu-HU`: `chuck_norris_jokes` (1), `dev_jokes` (8).
- `ru-RU`: `general_jokes` (14).

For example, a Basque request without a category has two possible jokes ([issue 198](https://github.com/OpenVoiceOS/ovos-skill-icanhazdadjokes/issues/198)).

## Translations

The French files are the source of the `beauf`, `blondes` and `edgy` collections.
The other languages have machine translations of these collections.
The `es-CO` `.dialog` files are copies of the `es-ES` files, but `dad_jokes.dialog` has one line less.
The `fa-IR` `.dialog` files are machine translations of the `en-US` files.
The words of the `beauf`, `blondes`, `dark` and `edgy` categories are machine translations in each language.
No native speaker vouches for these translations.

To correct a translation, use OVOS Localize, or edit the files under `locale/` and open a pull request.

---

[← Prev](voice-commands.md) · [Home](index.md)
