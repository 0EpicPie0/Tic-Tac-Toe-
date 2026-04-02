from abc import ABC, abstractmethod

from domain.model.current_game import CurrentGame


class GameService(ABC):
    @abstractmethod
    def get_next_move(self, current_game: CurrentGame) -> CurrentGame:
        raise NotImplementedError

    @abstractmethod
    def validate_current_game(self, current_game: CurrentGame) -> None:
        raise NotImplementedError

    @abstractmethod
    def is_game_ended(self, current_game: CurrentGame) -> bool:
        raise NotImplementedError
