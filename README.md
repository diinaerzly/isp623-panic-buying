# Agent-Based Simulation of Panic Buying Cascades and Purchase-Limit Governance in a Supermarket Using NetLogo

ISP623 Autonomous Agents - Group Project (KCDCS2596D)

## How to run

1. Install NetLogo 7.0.4 (https://ccl.northwestern.edu/netlogo/).
2. Keep all files in the same folder.
3. Open `panic_buying.nlogox`.
4. Click **setup**, then **go**.
5. Turn on `purchase-limit?` to test the policy.

## File ownership

| File | Owner | Contents |
|---|---|---|
| `panic_buying.nlogox` | Member 1 | Main file, globals, interface, setup/go |
| `shoppers.nls` | Member 1 | Store layout, shoppers, movement, buying, restocking |
| `gossip.nls` | Member 2 | Fear and gossip sensing loop |
| `metrics.nls` | Member 3 | Reporters, plots, BehaviorSpace outputs |
| `policy.nls` | Member 4 | Purchase limit and restock announcements |

## Team rules

- Edit **only your own file**. Ask Member 1 for new sliders, switches or globals.
- Always `git pull` before you start working.
- Commit small and often, with clear messages.
