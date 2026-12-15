"""Compare two ordered series of matching vertical landmarks in points."""
import argparse
import math


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("--before", "--after"):
        parser.add_argument(option, required=True, nargs="+", type=float, metavar="Y")
    parser.add_argument("--labels", nargs="+", help="one name per span between landmarks")
    args = parser.parse_args()
    count = len(args.before) - 1
    if count < 1 or len(args.after) != count + 1:
        parser.error("provide at least two matching landmarks in each series")
    if args.labels and len(args.labels) != count:
        parser.error("provide exactly one label per span")

    def spans(ys):
        if not all(math.isfinite(y) for y in ys) or ys != sorted(ys):
            parser.error("landmarks must be finite and ordered from top to bottom")
        return [b - a for a, b in zip(ys, ys[1:])]

    before, after = spans(args.before), spans(args.after)
    labels = args.labels or [str(i + 1) for i in range(count)]
    print("span\tbefore_pt\tafter_pt\tdelta_pt")
    for label, old, new in zip(labels, before, after):
        print(f"{label}\t{old:g}\t{new:g}\t{new - old:+g}")
    released = sum(max(0, a - b) for a, b in zip(before, after))
    gained = sum(max(0, b - a) for a, b in zip(before, after))
    print(f"released_pt={released:g} gained_pt={gained:g} net_saved_pt={released - gained:g}")


if __name__ == "__main__":
    main()
