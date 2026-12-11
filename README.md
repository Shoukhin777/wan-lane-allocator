# wan-lane-allocator

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Divide a bandwidth request proportionally across multiple WAN links while respecting each link's capacity.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Integer demand and lane capacities in a common unit |
| Output | Per-lane allocation and unallocated demand |
| Limits | A planning calculation, not bonding, routing or measured throughput. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py 300 100 200 300
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Bandwidth #LoadBalancing #Multiwan #Networking #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Allocate a requested integer bandwidth budget across measured WAN lane capacities without oversubscription.

## Usage (Python 3.10+)

```sh
python3 tool.py 300 100 200 300
python3 -m unittest -v
```

All values use the same caller-selected integer unit (for example Mbps). It computes a capacity-proportional allocation; it does not configure routes, open connections, or implement bonding. Rounding ties favor earlier lanes. Capacity estimates should be obtained independently.

## License
MIT. See LICENSE.
