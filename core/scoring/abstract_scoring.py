from abc import ABC, abstractmethod


class AbstractScoring(ABC):

    @abstractmethod
    def score(self, **kwargs) -> float:
        raise NotImplementedError