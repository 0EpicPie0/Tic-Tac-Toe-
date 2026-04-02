from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class GameBoard:
    cells: List[List[int]]
