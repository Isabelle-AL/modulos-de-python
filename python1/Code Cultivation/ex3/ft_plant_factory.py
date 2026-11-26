#!/usr/bin/env python3


class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float,
    ) -> None:
        self.name = name
        self.height = height
        self.age_days = age
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(
            f"{self.name}: {self.height}cm, "
            f"{self.age_days} days old"
        )


def main() -> None:
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30, 0.8)
    sunflower = Plant("Sunflower", 80.0, 45, 1.5)
    cactus = Plant("Cactus", 15.0, 120, 0.3)
    oak = Plant("Oak", 100.0, 60, 0.5)
    tomato = Plant("Tomato", 40.0, 20, 1.0)

    print("Created:", end=" ")
    rose.show()
    print("Created:", end=" ")
    sunflower.show()
    print("Created:", end=" ")
    cactus.show()
    print("Created:", end=" ")
    oak.show()
    print("Created:", end=" ")
    tomato.show()


if __name__ == "__main__":
    main()
