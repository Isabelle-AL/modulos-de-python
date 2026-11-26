#!/usr/bin/env python3

import random


def main() -> None:
    print("=== Game Data Alchemist ===")

    players: list[str] = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]

    print("Initial list of players:", players)

    capitalized_players: list[str] = [
        name.capitalize() for name in players
    ]

    print("New list with all names capitalized:", capitalized_players)

    original_capitalized: list[str] = [
        name for name in players if name[0].isupper()
    ]

    print(
        "New list of capitalized names only:",
        original_capitalized
    )

    scores: dict[str, int] = {
        name: random.randint(0, 1000)
        for name in capitalized_players
    }

    print("Score dict:", scores)

    average = round(sum(scores.values()) / len(scores), 2)

    print("Score average is", average)

    high_scores: dict[str, int] = {
        name: score
        for name, score in scores.items()
        if score > average
    }

    print("High scores:", high_scores)


if __name__ == "__main__":
    main()
