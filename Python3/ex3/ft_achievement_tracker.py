#!/usr/bin/env python3

import random


ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    number = random.randint(6, 10)
    achievements = random.sample(ACHIEVEMENTS, number)
    return set(achievements)


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()

    players: dict[str, set[str]] = {
            "Alice": gen_player_achievements(),
            "Bob": gen_player_achievements(),
            "Charlie": gen_player_achievements(),
            "Dylan": gen_player_achievements(),
        }

    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")
    print()

    all_achievements: set[str] = set()

    for achievements in players.values():
        all_achievements = all_achievements.union(achievements)

    print("All distinct achievements:", all_achievements)
    print()

    common: set[str] = set(ACHIEVEMENTS)

    for achievements in players.values():
        common = common.intersection(achievements)

    print("Common achievements:", common)
    print()

    for name, achievements in players.items():
        other_achievements: set[str] = set()

        for other_name, other_set in players.items():
            if other_name != name:
                other_achievements = other_achievements.union(other_set)

        unique = achievements.difference(other_achievements)
        print(f"Only {name} has: {unique}")
    print()

    for name, achievements in players.items():
        missing = set(ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")
    print()


if __name__ == "__main__":
    main()
