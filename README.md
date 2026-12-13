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

See the whole list:

```sh
python3 joke.py --list
```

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
