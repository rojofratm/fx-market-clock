# fx-market-clock

Run `python market_clock.py`. Indicative nine-hour local weekday sessions, not exchange opening guarantees; holidays are not modeled. Requires IANA timezone data (install tzdata if missing).

## Tests

Run from the repository root with Python 3.9+:

```sh
python -m unittest discover -s tests
```

Initial experimental version.
