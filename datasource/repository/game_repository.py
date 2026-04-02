from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from domain.model.current_game import CurrentGame


class GameRepository(ABC):
    @abstractmethod
    def save_current_game(self, current_game: CurrentGame) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_current_game(self, game_id: UUID) -> Optional[CurrentGame]:
        raise NotImplementedError
