from abc import ABC, abstractmethod
from .creature import Flameling, Pyrodon, Shiftling, Morphagon


class CreatureFactory(ABC):

    @abstractmethod
    def create_base(self):
        pass
    
    @abstractmethod
    def create_evolved(self):
        pass


class FlameFactory(CreatureFactory):

    def create_base(self):
        return Flameling("Flameling", "Fire")
    
    def create_evolved(self):
        return Pyrodon("Pyrodon", "Fire/Flying")


class TransformCreatureFactory(CreatureFactory):

    def create_base(self):
        return Shiftling("Shiftling", "Normal")
    
    def create_evolved(self):
        return Morphagon("Morphagon", "Normal/Dragon")

