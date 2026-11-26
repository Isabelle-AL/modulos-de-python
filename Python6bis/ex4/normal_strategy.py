from .battle_strategy import BattleStrategy


class NormalStrategy(BattleStrategy):

    def is_valid(self, creature) -> bool:
        return True
    
    def act(self, creature) -> None:
        if not self.is_valid(creature):
            raise ValueError("Invalid creature for this strategy")

        print(creature.attack())