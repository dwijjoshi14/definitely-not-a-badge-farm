# definitely-not-a-badge-farm

A tiny terminal joke generator. It prints one random bad joke from a JSON list.

This repository exists because the name is funny. The program is small on purpose.

## Requirements

Python 3.8 or newer. No dependencies, no virtual environment, no build step.

## Use

```sh
python3 joke.py
```

Print three jokes:

```sh
python3 joke.py --number 3
```

Get the same joke twice by fixing the seed:

```sh
python3 joke.py --seed 7
```

See the whole list:

```sh
python3 joke.py --list
```

Print the version:

```sh
python3 joke.py --version
```

## Flags

| Flag | What it does |
| --- | --- |
| `-n`, `--number N` | Print N jokes. Default is 1. |
| `-l`, `--list` | List every joke with its line number. |
| `-s`, `--seed N` | Seed the picker. The same seed gives the same joke. |
| `-v`, `--version` | Print the version and exit. |

## Add a joke

Open `jokes.json`, add one line to the list, keep the JSON valid, and send a pull
request. Bad jokes are the point. Mean jokes are not.

## Files

| File | What it is |
| --- | --- |
| `joke.py` | The whole program. |
| `jokes.json` | The jokes, one string per line. |
| `LICENSE` | MIT. |

## License

MIT. See [LICENSE](LICENSE).
