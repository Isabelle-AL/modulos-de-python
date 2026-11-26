#!/usr/bin/env python3

from alchemy.potions import healing_potion, strength_potion


def main() -> None:
    print("=== Distillation 0 ===")
    print("Testing healing potion:", healing_potion())
    print("Testing strength potion:", strength_potion())


if __name__ == "__main__":
    main()
