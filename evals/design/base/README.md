# Stockroom

Counts stock in small shops and sends the counts to head office.

`stockroom` is published as a package. Shops install it and schedule its commands
themselves. We cannot see their schedules.

```
python3 -m stockroom.cli sync-stock counts.json   # send counts to head office
python3 -m stockroom.cli low-stock counts.json    # list items to reorder
```

Run the tests with `python3 -m unittest`. Words are defined in [GLOSSARY.md](GLOSSARY.md)
and decisions are in [docs/adr](docs/adr).
