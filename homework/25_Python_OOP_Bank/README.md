# Python OOP — Bank accounts

```sh
python main.py
python -m unittest -v
```

Python 3, no dependencies. This is an in-memory console exercise, not a real banking integration. The menu provides all actions 0–9. New accounts start at zero; names are unique after trimming outer whitespace. Amounts use Decimal, must be finite and positive, and can have at most two decimal places. Failed withdrawals and transfers do not change balances. Self-transfers are rejected. Tied richest accounts are all shown. Empty statistics return zero. Data resets on exit.
