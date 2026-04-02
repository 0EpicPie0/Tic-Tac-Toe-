from dataclasses import dataclass
from typing import Any

from web.model.game_board_payload import GameBoardPayload


@dataclass(frozen=True)
class CurrentGamePayload:
    game_id: str
    game_board: GameBoardPayload

    @staticmethod
    def from_dict(data: Any, path_game_id: str) -> "CurrentGamePayload":
        if not isinstance(data, dict):
            raise ValueError("Request body must be a JSON object.")

        body_game_id = data.get("game_id")
        if body_game_id is not None and body_game_id != path_game_id:
            raise ValueError("Path game_id does not match body game_id.")

        board_data = data.get("game_board")
        if board_data is None:
            raise ValueError("Request body must contain game_board.")

        return CurrentGamePayload(
            game_id=path_game_id,
            game_board=GameBoardPayload.from_dict(board_data),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "game_id": self.game_id,
            "game_board": self.game_board.to_dict(),
        }
