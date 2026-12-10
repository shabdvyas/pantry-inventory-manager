# Pantry Inventory Manager

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Track pantry stock, quantities and expiry dates from the terminal.

## Features

- Add and track pantry items with quantity, unit and expiry date
- See everything in stock at a glance
- Low-stock alerts so you never run out mid-recipe
- Expiring-soon list sorted by date so nothing goes to waste
- Use items and update quantities as you cook

## How to Run

```bash
python3 pantry_inventory_manager.py --demo
```

No extra packages needed — Python standard library only. Run `python3 pantry_inventory_manager.py --help` to see all options.

## Example Output

```
$ python3 pantry_inventory_manager.py --demo

--- Pantry Inventory ---
Basmati Rice        5.0 kg  expires in 180 days (2027-06-05)
Toor Dal            1.0 kg  expires in 90 days (2027-03-07)
Olive Oil           0.5 L   expires in 20 days (2026-12-27)
Whole Milk          1.0 L   expires in 3 days (2026-12-10)

Low stock (<= 1 unit):
  - Toor Dal: 1.0 kg
  - Olive Oil: 0.5 L
  - Whole Milk: 1.0 L

Expiring within 7 days:
  - Whole Milk: expires 2026-12-10

Used 0.25 kg of Toor Dal. Remaining: 0.75 kg.
Not enough Basmati Rice: only 5.0 kg left.
```

## Author

**Shabd Vyas** — Junior AI Engineer
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
