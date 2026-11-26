#!/usr/bin/env python3

class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
    ) -> None:
        self._name = name
        self._height = height
        self._age_days = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
        else:
            self._age_days = age

    def show(self) -> None:
        print(
            f"{self._name}: {self._height}cm, "
            f"{self._age_days} days old"
        )


def main() -> None:
    rose = Plant("Rose", 15.0, 10)

    print("=== Garden Security System ===")

    print()
    print("Plant created:", end=" ")
    rose.show()

    print()
    rose.set_height(25)
    print(f"Height updated: {rose.get_height():g}cm")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")

    rose.show()

    print()
    rose.set_height(-10)
    print("Height update rejected")

    print()
    rose.set_age(-5)
    print("Age update rejected")

    print()
    print("Current state:", end=" ")
    rose.show()


if __name__ == "__main__":
    main()
