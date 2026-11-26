#!/usr/bin/env python3

class Plant:
    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                growth_rate: float
    ) -> None:
        self.name = name
        self.height = height
        self.age_days = age
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.age_days += 1

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.age_days} days old"
            )


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30, 0.8)
    sunflower = Plant("Sunflower", 80.0, 45, 1.5)
    cactus = Plant("Cactus", 15.0, 120, 0.3)

    initial_rose_height = rose.height
    initial_sunflower_height = sunflower.height
    initial_cactus_height = cactus.height

    for day in range(7):
        print(f"\n=== Day {day + 1} ===")

        rose.show()
        rose.grow()
        rose.age()

        sunflower.show()
        sunflower.grow()
        sunflower.age()

        cactus.show()
        cactus.grow()
        cactus.age()

    print("\n=== Weekly Growth ===")

    total_rose_growth = round(rose.height - initial_rose_height, 1)
    rose.show()
    print(f"Growth this week: {total_rose_growth}cm")

    total_sunflower_growth = round(
        sunflower.height - initial_sunflower_height, 1
    )
    sunflower.show()
    print(f"Growth this week: {total_sunflower_growth}cm")

    total_cactus_growth = round(cactus.height - initial_cactus_height, 1)
    cactus.show()
    print(f"Growth this week: {total_cactus_growth}cm")


if __name__ == "__main__":
    main()
