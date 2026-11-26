#!/usr/bin/env python3

import random
from typing import Generator


def gen_event(
        players: list[str],
        actions: list[str]
) -> Generator[tuple[str, str], None, None]:
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(
        event_list: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while event_list:
        index = random.randrange(len(event_list))
        event = event_list.pop(index)
        yield event


def main() -> None:
    players: list[str] = ["alice", "bob", "charlie", "dylan"]
    actions: list[str] = [
        "move",
        "collect",
        "use",
        "drop",
        "run",
    ]

    print("=== Game Data Stream Processor ===")
    print("Players:", players)
    print("Actions:", actions)

    events = gen_event(players, actions)

    for i in range(1000):
        event = next(events)
        print(f"Event {i + 1}: {event}")

    event_list: list[tuple[str, str]] = []

    for i in range(10):
        event_list.append(next(events))

    print("\nInitial event list:", event_list)

    print("\nConsuming events:")

    for event in consume_event(event_list):
        print("Got event from list:", event)
        print("Remains in list:", event_list)


if __name__ == "__main__":
    main()
