# Jokes

<!-- agent-hint
covers: what the joke skill does, how to install it, what to say and what it answers
source: __init__.py, locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md, docs/voice-commands.md, docs/joke-collections.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill tells a joke when you ask for one.
You can ask for a dad joke, a programmer joke, a Chuck Norris joke, a pun or [another category](docs/voice-commands.md#categories).
The jokes are files inside the package.
The skill needs no API key, and it makes no network request.

The `beauf`, `blondes` and `edgy` collections hold crude and sexual jokes.
Other collections can also use strong language.
The skill has no setting that filters jokes ([issue 48](https://github.com/OpenVoiceOS/ovos-skill-icanhazdadjokes/issues/48)).

## Install

```bash
uv pip install --prerelease=allow ovos-skill-icanhazdadjokes
```

The command allows prereleases, because the stable release on PyPI needs an older `ovos-workshop` and has fewer categories.
Run it in the environment that runs OpenVoiceOS, and then restart OpenVoiceOS.
The skill ID is `ovos-skill-icanhazdadjokes.openvoiceos`.

## What to say

These examples are for `en-US`.
The skill picks one line of the collection at random, so the answers show one possible line.

| You say | Result | It answers, for example |
|---|---|---|
| "tell me a joke" | Dad joke | "I'll call you later." Don't call me later, call me Dad. |
| "do you know any Chuck Norris jokes" | Chuck Norris joke | A diff between your code and Chuck Norris's is infinite. |
| "do you know any programmer jokes" | Programmer joke | !false, it's funny because it's true |
| "tell me a wordplay joke" | General joke | A farmer is asked how many sheep he has. "No idea. Every time I start counting, I fall asleep." |
| "tell me a joke about dentists" | No joke | i could not find any joke about dentists |

In other languages you can say "faz-me rir" (`pt-PT`), "hazme reír" (`es-CO`), "fais-moi rire" (`fr-FR`) or "Erzähl mir einen Witz" (`de-DE`).
The collection that answers a request without a category [depends on the language](docs/voice-commands.md#requests-without-a-category).

## Settings

The skill has no settings.

## Documentation

| Page | What you get there |
|---|---|
| [Voice commands](docs/voice-commands.md) | Sentences, categories, answers and languages |
| [Joke collections](docs/joke-collections.md) | The joke files, their limits and their translations |
| [OVOS technical manual: fun and trivia skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | This skill next to the other fun skills of OpenVoiceOS |

## Credits

- [icanhazdadjoke](https://icanhazdadjoke.com) scraped by [ShivamJoker](https://gist.github.com/ShivamJoker/2ca8daacab7a4fe0615f535cd9d7fd78)
- [mshwery/dad-jokes-api](https://github.com/mshwery/dad-jokes-api)
- [pyjokes](https://github.com/pyjokes/pyjokes)
- Jokes from [The Internet Chuck Norris DB (ICNDB)](http://www.icndb.com/), provided under CC BY-SA 3.0
- Programmer jokes from [Stack Overflow](http://stackoverflow.com/questions/234075/what-is-your-best-programmer-joke?page=4&tab=votes#tab-top), provided under CC BY-SA 3.0
- [Blagues-API](https://github.com/Blagues-API/blagues-api/) (French)
- [Puntuguese dataset](https://github.com/Superar/Puntuguese) (Portuguese puns)

## License

[Apache-2.0](LICENSE)
