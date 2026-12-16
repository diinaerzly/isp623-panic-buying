# Agent-Based Simulation of Panic Buying Cascades and Purchase-Limit Governance in a Supermarket Using NetLogo

**ISP623 Autonomous Agents**  
**Group KCDCS2596D**

This NetLogo model simulates how shortage rumours, nearby shoppers’ fear, and empty shelves can influence shopping behaviour. It compares three interventions: purchase limits, restock announcements, and staff reassurance.

## Run the simulation

1. Install [NetLogo 7.0.4](https://www.netlogo.org/downloads/windows/).
2. Extract the project ZIP. Keep `panic_buying.nlogox` and all four `.nls` files in the same folder.
3. Open `panic_buying.nlogox` in NetLogo and select the **Interface** tab.
4. Choose your settings, then click **Setup → Go**.
5. Observe the **Mean Fear**, **% Empty Shelves**, and **Total Stock on Shelves** plots.

## Test the interventions

| Intervention | How to test it |
|---|---|
| Purchase limit | Set `limit-per-customer` to `2` and switch on `purchase-limit?`. You can turn the switch on during a run. The limit applies to subsequent purchases. |
| Restock announcements | Switch on `announce?`. An announcement affects shopper fear when the next scheduled restock occurs. |
| Staff reassurance | Set `num-staff` before clicking **Setup**. Staff patrol the store and reassure nearby shoppers. Use `0` for a run without staff. |

## Reproduce the BehaviorSpace experiments

The `Results/` folder contains the saved experiment outputs, final charts, and the BehaviorSpace configuration. The formal study consists of **51 conditions with 50 repetitions each**, for **2,550 runs of 300 ticks**.

1. Open the model and select **Tools → BehaviorSpace**.
2. If Experiments A–D are missing from the list, click **Import** and select `Results/behaviorspace_experiments.xml`.
3. Select an experiment, click **Run**, and choose **Table output**.
4. Save the new output under a different CSV filename to preserve the submitted results.

| Experiment | Comparison |
|---|---|
| A | Contagion rates with and without a two-item purchase limit |
| B | Purchase-limit sizes at three contagion rates |
| C | Combinations of purchase limits and restock announcements |
| D | Staffing levels at two contagion rates |

## Project files and contributions

| File or folder | Lead | Purpose |
|---|---|---|
| `panic_buying.nlogox` | Wardina Hanani | Main model, interface, agent declarations, and simulation loop |
| `shoppers.nls` | Wardina Hanani | Store layout, shopper movement, purchasing, and shelf replenishment |
| `gossip.nls` | Alia Afifah | Shortage rumour, local sensing, and fear updates |
| `metrics.nls` | Nurfatin Sofea | Metrics for monitors, plots, and BehaviorSpace results |
| `policy.nls` | Noor Farisya Azlin | Purchase limits, restock announcements, and staff reassurance |
| `Results/` | Nurfatin Sofea | BehaviorSpace configuration, CSV outputs, and final charts |
