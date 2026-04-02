from dataclasses import dataclass
from uuid import UUID

from domain.model.game_board import GameBoard


@dataclass(frozen=True)
class CurrentGame:
    game_id: UUID
    game_board: GameBoard
