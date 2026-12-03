from argparse import ArgumentParser
import csv
from pathlib import Path


def load(path, key, value_fields):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = ({key} | set(value_fields)) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name}: missing columns {', '.join(sorted(missing))}")
        for line, row in enumerate(reader, 2):
            url = (row[key] or "").strip()
            if not url or url in records:
                raise ValueError(f"{path.name}:{line}: blank or duplicate URL")
            values = tuple(int(row[field] or "") for field in value_fields)
            if min(values) < 0:
                raise ValueError(f"{path.name}:{line}: expected nonnegative counts")
            records[url] = values
    return records


def main():
    parser = ArgumentParser(description="Compare Ahrefs page estimates with separately reported Search Console clicks.")
    parser.add_argument("ahrefs", type=Path)
    parser.add_argument("gsc", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        estimates = load(args.ahrefs, "URL", ("Previous traffic", "Current traffic"))
        reported = load(args.gsc, "Page", ("Previous Clicks", "Current Clicks")) if args.gsc else {}
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")
    results = [
        (url, previous, current) for url, (previous, current) in estimates.items()
        if previous >= 100 and current * 100 <= previous * 70 and previous - current >= 100
    ]
    confirmed = 0
    for url, previous, current in sorted(results, key=lambda row: (row[2] - row[1], row[0])):
        clicks = reported.get(url)
        if clicks is None:
            detail = "GSC clicks unreported"
        else:
            before, after = clicks
            clear_drop = before > 0 and after * 100 <= before * 80
            confirmed += clear_drop
            detail = f"GSC clicks {before} -> {after} ({'confirmed' if clear_drop else 'not confirmed'})"
        print(f"{url} | Ahrefs estimate {previous} -> {current} | {detail}")
    print(f"Estimate candidates: {len(results)}. Confirmed by GSC: {confirmed}.")


if __name__ == "__main__":
    main()
