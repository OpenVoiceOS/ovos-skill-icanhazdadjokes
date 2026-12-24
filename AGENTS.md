# AGENTS.md

`ovos-skill-icanhazdadjokes` is an OpenVoiceOS skill that speaks jokes from local dialog files.
It has one class, `JokingSkill`, and one intent, `joke.intent`.

## Map

| Path | What it holds |
|---|---|
| `__init__.py` | The skill: category order, default collection per language |
| `locale/<lang>/` | `joke.intent`, `query.entity`, category `.voc` files, joke `.dialog` files, `skill.json` |
| `pyproject.toml` | Package metadata, the `ovos.plugin.skill` entry point, the `test` extra |
| `version.py` | The version. The release workflows write it |
| `test/` | Unit tests for the handler and the locale files |
| `test/end2end/` | ovoscope tests, golden and negative utterances |
| `docs/` | User documentation and `check_examples.py` |
| `.github/workflows/` | Callers of the shared `OpenVoiceOS/gh-automations` workflows, and `conventional-label.yml`, which labels pull requests |

## Commands

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow '.[test]'
.venv/bin/pytest test/ -v            # build-tests.yml and coverage.yml
.venv/bin/pytest test/end2end/ -v    # ovoscope.yml
uvx ruff check                       # lint.yml
python3 docs/check_examples.py       # tables in the pages against the source
```

The tests import the installed package, so install it again after a change.
The end-to-end tests load intent models, which need a network connection on the first run.

## Rules that tests and workflows enforce

- A `.dialog`, `.voc`, `.intent`, `.entity`, `.blacklist` or `.value` file is not empty (`test/test_locale_nonempty.py`).
- Each dialog line of each locale expands with `ovos_spec_tools` (`test/test_dialog_metachars.py`).
- An `en-US` dialog line has no `( ) [ ] { } |` outside a `{name}` slot (same file).
- Each locale ships each `en-US` `.intent` file (`test/end2end/test_golden_utterances.py`).
- Each locale with an intent has a `golden_utterances_<lang>.jsonl` file with a row for each intent (same file).
- A golden row that misses its intent is skipped and counted as a miss (same file).
- A negative row that reaches an intent of the skill is skipped and counted as a miss (same file).
- The run fails when the routing rate is below `ovoscope_min_routing_rate` in `pyproject.toml`.
- The `fr-FR` category collections share no line (`test/end2end/test_local_categories.py`).
- The `en-US` `dad`, `chuck_norris`, `dev` and `general` collections share no line (`test/end2end/test_intents_en_us.py`).
- The `locale/en-US/` directory must exist (`skill-check.yml`, `fail_on_missing_en_us`).

## To add a category

1. Add `<name>.voc` and `<name>_jokes.dialog` to a locale.
2. Add `<name>` to `LOCAL_CATEGORIES` in `__init__.py`.
3. Update the tables in `docs/`, then run `python3 docs/check_examples.py`.
