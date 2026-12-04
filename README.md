# Weighted Expense Splitter

Split a shared expense in INR across people with different contribution
weights. The CLI uses integer paise and the largest-remainder method to
ensure the displayed shares add up to the original expense exactly. Input
order breaks ties for leftover paise.

## Run

Use Python 3.9+ with no third-party dependencies. The following inputs are
synthetic.

```sh
python3 split.py 100.01 2 1 1
python3 -m unittest -v
```

```text
Person 1: INR 50.01
Person 2: INR 25.00
Person 3: INR 25.00
```

Pass each participant's positive integer weight in order. Equal weights
produce an even split to the nearest possible paise. The CLI handles one
INR expense per invocation and does not record or transfer money.

## Resume bullet

Built a Python CLI that uses integer arithmetic to allocate shared INR
expenses exactly, with deterministic rounding and tests for invalid input.
