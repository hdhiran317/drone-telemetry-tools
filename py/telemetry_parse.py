"""Summarise a CSV telemetry log into one row per flight.

The log format is assumed to be:

    t,lat,lon,alt,roll,pitch,yaw

where ``t`` is seconds since boot. A new flight starts whenever there is a gap
larger than ``--gap`` seconds between samples. Gaps are reported, not filled.
"""

import argparse
import csv
import sys


def read_rows(path):
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            yield {
                "t": float(row["t"]),
                "lat": float(row["lat"]),
                "lon": float(row["lon"]),
                "alt": float(row["alt"]),
            }


def split_flights(rows, gap):
    flight = []
    previous = None
    for row in rows:
        if previous is not None and row["t"] - previous > gap:
            if flight:
                yield flight
            flight = []
        flight.append(row)
        previous = row["t"]
    if flight:
        yield flight


def summarise(flight):
    alts = [r["alt"] for r in flight]
    duration = flight[-1]["t"] - flight[0]["t"]
    return {
        "samples": len(flight),
        "duration_s": round(duration, 1),
        "alt_min": round(min(alts), 1),
        "alt_max": round(max(alts), 1),
        "lat_first": flight[0]["lat"],
        "lon_first": flight[0]["lon"],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path")
    ap.add_argument("--gap", type=float, default=30.0,
                    help="seconds of silence that starts a new flight")
    args = ap.parse_args(argv)

    try:
        rows = list(read_rows(args.path))
    except (OSError, KeyError, ValueError) as exc:
        print("could not read log: %s" % exc, file=sys.stderr)
        return 1

    if not rows:
        print("log contained no samples", file=sys.stderr)
        return 1

    for index, flight in enumerate(split_flights(rows, args.gap), start=1):
        s = summarise(flight)
        print(
            "flight {0}: {samples} samples, {duration_s}s, alt {alt_min}-{alt_max} m,"
            " started at {lat_first}, {lon_first}".format(index, **s)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
