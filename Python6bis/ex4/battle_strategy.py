from abc import ABC, abstractmethod


class BattleStrategy(ABC):

    @abstractmethod
    def is_valid(self, creature) -> bool:
        pass
    
    @abstractmethod
    def act(self, creature) -> None:
        pass
    
