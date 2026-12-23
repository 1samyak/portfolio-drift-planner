# Portfolio Drift Planner

Compare observed allocation with a target supplied by the caller. The report is useful for checking a portfolio dashboard or a rebalance calculator before adding rounding, execution and other constraints.

Run the included example:

```sh
python drift_planner.py example.json
```

The [fixture](example.json) marks A, B and cash at 60, 30 and 10 units against targets of 50%, 40% and 10%.

| Asset | Weight drift | Notional gap |
|---|---:|---:|
| A | +10 percentage points | -10 |
| B | -10 percentage points | +10 |
| Cash | 0 | 0 |

At a 5-point threshold, A and B are flagged; the gross notional gap is 20. See the complete [JSON output](example-output.json).

## What the values mean

Provide current_values (nonnegative market values) and target_weights (fractions totaling exactly 1). Include cash explicitly; all values must be taken at the same time and expressed in one currency. Assets present on only one side are included with zero on the other side.

Weight drift = current weight - target weight. Notional gap = target weight × portfolio value - current value. outside_threshold is a strict greater-than comparison on absolute drift. The default threshold is 0.01.

There is no market forecast, recommended allocation, share sizing, live order, cash inflow, tax, fee, leverage or trading-lot adjustment. These are arithmetic differences, not proposed trades.

## Local use

Requires Python 3.10+ only. Read from a JSON file or pipe JSON through stdin using -. Decimal values are emitted as strings; inspect the result even when exit status is 0. Exit 2 means invalid input.

```sh
python -m unittest -v
```

Fixtures are synthetic. No network calls or order placement; not investment, legal or tax advice.

[MIT License](LICENSE).
