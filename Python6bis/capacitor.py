from ex3 import TransformCreatureFactory


def test_transform(creature) -> None:
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


if __name__ == "__main__":
    factory = TransformCreatureFactory()

    base = factory.create_base()
    evolved = factory.create_evolved()

    print("Testing Creature with transform capability")

    print("\nbase:")
    test_transform(base)

    print("\nevolved:")
    test_transform(evolved)
