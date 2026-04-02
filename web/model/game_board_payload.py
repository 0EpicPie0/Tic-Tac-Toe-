from dataclasses import dataclass
from typing import Any, List


@dataclass(frozen=True)
class GameBoardPayload:
    cells: List[List[int]]

    @staticmethod
    def from_dict(data: Any) -> "GameBoardPayload":
        if not isinstance(data, dict):
            raise ValueError("game_board must be an object.")

        cells = data.get("cells")
        if not isinstance(cells, list):
            raise ValueError("game_board.cells must be a list.")

        matrix: List[List[int]] = []
        for row in cells:
            if not isinstance(row, list):
                raise ValueError("Each board row must be a list.")
            parsed_row: List[int] = []
            for value in row:
                if not isinstance(value, int):
                    raise ValueError("Board values must be integers.")
                parsed_row.append(value)
            matrix.append(parsed_row)

        return GameBoardPayload(cells=matrix)

    def to_dict(self) -> dict[str, Any]:
        return {"cells": [row[:] for row in self.cells]}
