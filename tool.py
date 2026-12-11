# Created and owned by Shoukhin.
"""Capacity-proportional allocation with exact integer arithmetic."""
import argparse
import json
import sys

def allocate(capacities, requested):
    if not isinstance(capacities, list) or not capacities:
        raise ValueError("capacities must be a nonempty list")
    if any(type(x) is not int or x < 0 for x in capacities):
        raise ValueError("capacities must be nonnegative integers")
    if type(requested) is not int or requested < 0:
        raise ValueError("requested must be a nonnegative integer")
    total = sum(capacities)
    target = min(total, requested)
    if total == 0:
        return {"allocation": [0] * len(capacities), "unallocated": requested}
    parts = [divmod(target * x, total) for x in capacities]
    result = [q for q, _ in parts]
    order = sorted(range(len(parts)), key=lambda i: (-parts[i][1], i))
    for i in order[:target - sum(result)]:
        result[i] += 1
    return {"allocation": result, "unallocated": requested - target}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("requested", type=int)
    p.add_argument("capacities", type=int, nargs="+")
    a = p.parse_args()
    try:
        print(json.dumps(allocate(a.capacities, a.requested)))
    except ValueError as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
