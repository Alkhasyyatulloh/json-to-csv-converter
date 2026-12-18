import argparse, csv, io, json, sys
def records_to_csv(records):
    if isinstance(records, dict): records = [records]
    keys = []
    for r in records:
        for k in r:
            if k not in keys: keys.append(k)
    buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=keys); w.writeheader()
    for r in records:
        w.writerow({k: (json.dumps(r[k], ensure_ascii=False) if isinstance(r.get(k), (dict, list)) else r.get(k, "")) for k in keys})
    return buf.getvalue()
def main(argv=None):
    p = argparse.ArgumentParser(description="Convert JSON array of objects to CSV")
    p.add_argument("input"); p.add_argument("-o", "--output")
    a = p.parse_args(argv)
    result = records_to_csv(json.load(open(a.input, encoding="utf-8")))
    if a.output: open(a.output, "w", encoding="utf-8", newline="").write(result)
    else: sys.stdout.write(result)
    return 0
if __name__ == "__main__": raise SystemExit(main())
