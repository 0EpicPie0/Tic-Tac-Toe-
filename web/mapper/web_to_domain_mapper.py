from uuid import UUID

from domain.model.current_game import CurrentGame
from domain.model.game_board import GameBoard
from web.model.current_game_payload import CurrentGamePayload


class WebToDomainMapper:
    @staticmethod
    def map(payload: CurrentGamePayload) -> CurrentGame:
        return CurrentGame(
            game_id=UUID(payload.game_id),
            game_board=GameBoard(cells=[row[:] for row in payload.game_board.cells]),
        )
