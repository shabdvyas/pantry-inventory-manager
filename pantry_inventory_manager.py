#!/usr/bin/env python3
"""Pantry Inventory Manager - track pantry stock, quantities and expiry dates."""
import argparse
from datetime import date, timedelta

SAMPLE = [
    {"name": "Basmati Rice", "qty": 5.0, "unit": "kg", "expiry": date.today() + timedelta(days=180)},
    {"name": "Toor Dal", "qty": 1.0, "unit": "kg", "expiry": date.today() + timedelta(days=90)},
    {"name": "Olive Oil", "qty": 0.5, "unit": "L", "expiry": date.today() + timedelta(days=20)},
    {"name": "Whole Milk", "qty": 1.0, "unit": "L", "expiry": date.today() + timedelta(days=3)},
]


class Pantry:
    def __init__(self):
        self.items = []

    def add(self, name, qty, unit, expiry):
        self.items.append({"name": name, "qty": qty, "unit": unit, "expiry": expiry})

    def use(self, name, qty):
        for item in self.items:
            if item["name"].lower() == name.lower():
                if qty > item["qty"]:
                    return f"Not enough {name}: only {item['qty']} {item['unit']} left."
                item["qty"] -= qty
                return f"Used {qty} {item['unit']} of {name}. Remaining: {item['qty']} {item['unit']}."
        return f"{name} not found in pantry."

    def low_stock(self, threshold=1.0):
        return [i for i in self.items if i["qty"] <= threshold]

    def expiring_soon(self, days=7):
        soon = date.today() + timedelta(days=days)
        return sorted([i for i in self.items if i["expiry"] <= soon], key=lambda x: x["expiry"])

    def show(self):
        print("\n--- Pantry Inventory ---")
        for i in self.items:
            days = (i["expiry"] - date.today()).days
            print(f"{i['name']:<15} {i['qty']:>5} {i['unit']:<3} expires in {days} days ({i['expiry']})")


def demo():
    p = Pantry()
    for item in SAMPLE:
        p.add(**item)
    p.show()
    print("\nLow stock (<= 1 unit):")
    for i in p.low_stock():
        print(f"  - {i['name']}: {i['qty']} {i['unit']}")
    print("\nExpiring within 7 days:")
    for i in p.expiring_soon():
        print(f"  - {i['name']}: expires {i['expiry']}")
    print("\n" + p.use("Toor Dal", 0.25))
    print(p.use("Basmati Rice", 99))


def main():
    ap = argparse.ArgumentParser(description="Manage your pantry stock and expiry dates.")
    ap.add_argument("--demo", action="store_true", help="Run a demo with sample items")
    args = ap.parse_args()
    if args.demo:
        demo()
        return
    p = Pantry()
    for item in SAMPLE:
        p.add(**item)
    while True:
        print("\n1. Show pantry  2. Low stock  3. Expiring soon  4. Use item  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            p.show()
        elif choice == "2":
            for i in p.low_stock():
                print(f"  - {i['name']}: {i['qty']} {i['unit']}")
        elif choice == "3":
            for i in p.expiring_soon():
                print(f"  - {i['name']}: expires {i['expiry']}")
        elif choice == "4":
            name = input("Item name: ").strip()
            qty = float(input("Quantity to use: "))
            print(p.use(name, qty))
        elif choice == "5":
            print("Happy cooking!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
