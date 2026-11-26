
from ex3 import FlameFactory, TransformCreatureFactory
from ex3.creature_factory import CreatureFactory

from ex4.normal_strategy import NormalStrategy
from ex4.aggressive_strategy import AggressiveStrategy
from ex4.exceptions import InvalidCreatureError
from ex4.battle_strategy import BattleStrategy


def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    creatures = []

    for factory, strategy in opponents:
        creature = factory.create_base()
        creatures.append((creature, strategy))

    for i in range(len(creatures)):
        for j in range(i + 1, len(creatures)):
            creature1, strategy1 = creatures[i]
            creature2, strategy2 = creatures[j]

            print("\n* Battle *")
            print(creature1.describe())
            print("vs.")
            print(creature2.describe())
            print("now fight!")

            try:
                strategy1.act(creature1)
                strategy2.act(creature2)
            except InvalidCreatureError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


if __name__ == "__main__":

    print("\nTournament 0 (basic)")
    opponents = [
        (FlameFactory(), NormalStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ]
    battle(opponents)

    print("\nTournament 1 (error)")
    opponents = [
        (TransformCreatureFactory(), AggressiveStrategy()),
        (FlameFactory(), AggressiveStrategy())
    ]
    battle(opponents)

