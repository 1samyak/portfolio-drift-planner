"""Diagnose value and weight differences against externally supplied target allocations."""
import argparse
import json
import math
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

def num(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("expected a finite number")
    try:
        d = Decimal(str(x))
    except (InvalidOperation, ValueError):
        raise ValueError(f"invalid number: {x!r}") from None
    if not d.is_finite():
        raise ValueError("expected a finite number")
    return d

def iso(s):
    if not isinstance(s, str):
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    return d

def unique_keys(mapping):
    out = {}
    for k, v in mapping:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out

def analyze(data):
    current={k:num(v) for k,v in data["current_values"].items()}
    target={k:num(v) for k,v in data["target_weights"].items()}
    if not current or not target or not all(current) or not all(target):raise ValueError("nonempty asset identifiers required")
    if any(v<0 for v in current.values()) or any(v<0 or v>1 for v in target.values()):
        raise ValueError("long-only values/weights required")
    if sum(target.values())!=1:raise ValueError("target weights must sum exactly to 1")
    total=sum(current.values())
    if total<=0:raise ValueError("positive portfolio value required")
    threshold=num(data.get("drift_threshold","0.01"))
    if not 0<=threshold<=1:raise ValueError("drift threshold must be in [0,1]")
    rows=[]
    for k in sorted(current.keys()|target.keys()):
        value=current.get(k,Decimal(0)); tw=target.get(k,Decimal(0)); cw=value/total
        delta=tw*total-value
        rows.append({"asset":k,"current_value":value,"current_weight":cw,"target_weight":tw,
                     "weight_drift":cw-tw,"notional_gap_to_target":delta,
                     "outside_threshold":abs(cw-tw)>threshold})
    return {"total":total,"rows":rows,"gross_notional_gap":sum(abs(r["notional_gap_to_target"]) for r in rows),
            "net_notional_gap":sum(r["notional_gap_to_target"] for r in rows),"threshold":threshold}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.strip())
    p.add_argument("input", help="JSON path, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = json.load(sys.stdin, object_pairs_hook=unique_keys)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=unique_keys)
        result = analyze(data)
        print(json.dumps(result, indent=2, sort_keys=True, default=str, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, ArithmeticError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
