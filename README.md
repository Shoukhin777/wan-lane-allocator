# wan-lane-allocator

Created and owned by Shoukhin.

Allocate a requested integer bandwidth budget across measured WAN lane capacities without oversubscription.

## Usage (Python 3.10+)

```sh
python3 tool.py 300 100 200 300
python3 -m unittest -v
```

All values use the same caller-selected integer unit (for example Mbps). It computes a capacity-proportional allocation; it does not configure routes, open connections, or implement bonding. Rounding ties favor earlier lanes. Capacity estimates should be obtained independently.

## License
MIT. See LICENSE.
