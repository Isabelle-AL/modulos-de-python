#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}

    for arg in sys.argv[1:]:
        parts = arg.split(":")

        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue

        item = parts[0]

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            quantity = int(parts[1])
        except ValueError:
            print(
                f"Quantity error for '{item}': "
                f"invalid literal for int() with base 10: "
                f"'{parts[1]}'"
            )
            continue

        inventory[item] = quantity

    print("Got inventory:", inventory)

    items = list(inventory.keys())
    print("Item list:", items)

    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")

    if total > 0:
        for item, quantity in inventory.items():
            percentage = round(quantity / total * 100, 1)
            print(f"Item {item} represents {percentage}%")

    if inventory:
        most_item = list(inventory.keys())[0]
        least_item = list(inventory.keys())[0]

        for item, quantity in inventory.items():
            if quantity > inventory[most_item]:
                most_item = item

            if quantity < inventory[least_item]:
                least_item = item

        print(
            f"Item most abundant: {most_item} "
            f"with quantity {inventory[most_item]}"
        )
        print(
            f"Item least abundant: {least_item} "
            f"with quantity {inventory[least_item]}"
        )

    inventory.update({"magic_item": 1})
    print("Updated inventory:", inventory)


if __name__ == "__main__":
    main()
