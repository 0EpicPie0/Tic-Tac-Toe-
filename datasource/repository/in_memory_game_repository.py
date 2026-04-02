from typing import Optional
from uuid import UUID

from datasource.mapper.datasource_to_domain_mapper import DatasourceToDomainMapper
from datasource.mapper.domain_to_datasource_mapper import DomainToDatasourceMapper
from datasource.repository.game_repository import GameRepository
from datasource.storage.current_game_storage import CurrentGameStorage
from domain.model.current_game import CurrentGame


class InMemoryGameRepository(GameRepository):
    def __init__(self, storage: CurrentGameStorage) -> None:
        self._storage = storage

    def save_current_game(self, current_game: CurrentGame) -> None:
        record = DomainToDatasourceMapper.map(current_game)
        self._storage.put(record)

    def get_current_game(self, game_id: UUID) -> Optional[CurrentGame]:
        record = self._storage.get(game_id)
        if record is None:
            return None
        return DatasourceToDomainMapper.map(record)
