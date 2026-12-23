# portfolio-drift-planner

Diagnose value and weight differences against externally supplied target allocations.

This zero-dependency Python tool is designed for analysts, data engineers, and developers working with explicit, local finance data. It makes no network calls, does not place orders, and is not investment, legal or tax advice.

## Quick start

Python 3.10+; no package installation required.

```sh
git clone https://github.com/1samyak/portfolio-drift-planner.git
cd portfolio-drift-planner
python drift_planner.py example.json
python -m unittest -v
```

Use `-` to read JSON from stdin. Successful output is JSON; malformed or unsupported input returns exit status 2 and a diagnostic to stderr. Decimal results are represented as strings to avoid float rounding.

## Input and output

```json
{
  "current_values": {
    "A": "60",
    "B": "30",
    "Cash": "10"
  },
  "target_weights": {
    "A": "0.50",
    "B": "0.40",
    "Cash": "0.10"
  },
  "drift_threshold": "0.05"
}
```

The included [example output](example-output.json) is generated from this synthetic fixture.

Provide a marked-to-market value for every holding (include cash as a separate item) and independently specified fractional targets summing to exactly one. Each asset gets current weight, signed drift (current minus target), signed arithmetic difference to target allocation and strict threshold flag. The diagnostic is not an order list or a recommendation. It excludes tax, transaction costs, minimum lot sizes, market movement, leverage and short positions. All values must have the same currency and valuation timestamp; no external cash flows are modeled.

## License

MIT. See [LICENSE](LICENSE).
