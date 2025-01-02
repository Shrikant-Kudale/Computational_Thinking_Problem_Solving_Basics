# Day 02: Flowcharts and Pseudocode

## Concept
Plan before coding. **Pseudocode** is structured plain language; a **flowchart** shows the same logic as shapes.

| Shape | Meaning |
|---|---|
| Oval | Start / Stop |
| Parallelogram | Input / Output |
| Rectangle | Process |
| Diamond | Decision |

## Example: ATM Withdrawal
```mermaid
flowchart TD
    A([Start]) --> B[/Read amount/]
    B --> C{Multiple of 100?}
    C -- No --> R[/Reject/]
    C -- Yes --> D{amount <= balance?}
    D -- No --> R
    D -- Yes --> E[balance = balance - amount]
    E --> F[/Show balance/]
    R --> G([Stop])
    F --> G
```

## Pseudocode
```text
READ amount
IF amount <= 0 OR amount MOD 100 != 0 THEN PRINT "Invalid amount"
ELSE IF amount > balance THEN PRINT "Insufficient balance"
ELSE balance <- balance - amount; PRINT balance
```

## Code Snippet
```python
def can_withdraw(balance, amount):
    # two conditions, both must hold
    return 0 < amount <= balance and amount % 100 == 0
```

## Library Example
```python
import math
notes = math.ceil(1700 / 500)   # at least 4 slots if each holds up to 500
print(notes)                    # 4
```

## Practice
Draw a flowchart that finds the largest of three numbers.
