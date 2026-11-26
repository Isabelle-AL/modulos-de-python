from abc import ABC, abstractmethod
from .transform_capability import TransformCapability

class Creature(ABC):

    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type
    
    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self.name} is a {self.creature_type} type Creature"


class Flameling(Creature):

    def attack(self) -> str:
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):

    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


class Shiftling(Creature, TransformCapability):

    def __init__(self, name: str, creature_type: str) -> None:
        Creature.__init__(self, name, creature_type)
        TransformCapability.__init__(self)
    
    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."
    
    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} shifts into a sharper form!"
    
    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self, name: str, creature_type: str) -> None:
        Creature.__init__(self, name, creature_type)
        TransformCapability.__init__(self)
    
    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."
    
    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} morphs into a dragonic battle form!"
    
    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} stabilizes its form."
