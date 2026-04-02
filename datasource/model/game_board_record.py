from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class GameBoardRecord:
    cells: List[List[int]]
