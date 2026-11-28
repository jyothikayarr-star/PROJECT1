# Case Study 1 – Progressive Electricity Billing

## Project Description
This project is a Python-based electricity billing system that calculates the electricity bill based on the number of units consumed. It uses progressive billing slabs, where different rates are applied to different ranges of electricity consumption. A fixed charge is also added to the final bill.

## Objectives
- Calculate electricity charges based on units consumed.
- Apply different rates for different billing slabs.
- Add a fixed charge to the bill.
- Display the final electricity bill.

## Billing Rules
- First 100 units: ₹2 per unit
- Next 100 units: ₹3 per unit
- Next 100 units: ₹5 per unit
- Above 300 units: ₹7 per unit
- Fixed charge: ₹50

## Concepts Used
- Variables
- User input (`input()`)
- Type conversion (`int()`)
- Conditional statements (`if`, `elif`, `else`)
- Arithmetic operators

## Algorithm
1. Read the electricity units consumed.
2. Check the units using conditional statements.
3. Calculate the bill according to the applicable slab.
4. Add the fixed charge of ₹50.
5. Display the final bill.

## Sample Test Cases

| Units Consumed | Total Bill |
|---|---:|
| 80 | ₹210 |
| 250 | ₹800 |
| 350 | ₹1350 |

## Sample Output
```text
Enter electricity units consumed: 80
Electricity Bill = 210
