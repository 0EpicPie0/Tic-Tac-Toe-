from flask import Flask

from datasource.repository.in_memory_game_repository import InMemoryGameRepository
from datasource.service.minimax_game_service import MinimaxGameService
from datasource.storage.current_game_storage import CurrentGameStorage
from web.module.game_module import GameModule


class Container:
    def __init__(self) -> None:
        self._storage = CurrentGameStorage()
        self._repository = InMemoryGameRepository(self._storage)
        self._service = MinimaxGameService(self._repository)

    @property
    def storage(self) -> CurrentGameStorage:
        return self._storage

    @property
    def repository(self) -> InMemoryGameRepository:
        return self._repository

    @property
    def service(self) -> MinimaxGameService:
        return self._service

    def create_app(self) -> Flask:
        app = Flask(__name__)
        GameModule.register(app, self._service)
        return app
