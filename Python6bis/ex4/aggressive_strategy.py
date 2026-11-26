from .battle_strategy import BattleStrategy
from ex3.transform_capability import TransformCapability
from .exceptions import InvalidCreatureError


class AggressiveStrategy(BattleStrategy):

    def is_valid(self, creature) -> bool:
        return isinstance(creature, TransformCapability)
    
    def act(self, creature) -> None:
        if not self.is_valid(creature):
            raise InvalidCreatureError(
                f"Invalid Creature '{creature.name}' "
                "for this aggressive strategy"
            )
        
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
