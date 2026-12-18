# json-to-csv-converter

Convert a JSON array of objects to CSV, union of keys, nested values as JSON.

## Features
- Union of keys across all records, first-seen order
- Nested objects/arrays serialized as compact JSON
- Handles a single object too
- No external dependencies

## Usage

```bash
python3 json_to_csv_converter.py data.json -o data.csv
python3 json_to_csv_converter.py --help
```

## Tests

```bash
python3 -m unittest test_json_to_csv_converter -v
```

## License

MIT
