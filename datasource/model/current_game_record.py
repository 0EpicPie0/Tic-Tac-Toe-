from dataclasses import dataclass
from uuid import UUID

from datasource.model.game_board_record import GameBoardRecord


@dataclass(frozen=True)
class CurrentGameRecord:
    game_id: UUID
    game_board: GameBoardRecord
