from threading import RLock
from typing import Dict, Optional
from uuid import UUID

from datasource.model.current_game_record import CurrentGameRecord


class CurrentGameStorage:
    def __init__(self) -> None:
        self._data: Dict[UUID, CurrentGameRecord] = {}
        self._lock = RLock()

    def put(self, game: CurrentGameRecord) -> None:
        with self._lock:
            self._data[game.game_id] = game

    def get(self, game_id: UUID) -> Optional[CurrentGameRecord]:
        with self._lock:
            return self._data.get(game_id)
