from flask import Flask

from domain.service.game_service import GameService
from web.route.game_route import create_game_blueprint


class GameModule:
    @staticmethod
    def register(app: Flask, game_service: GameService) -> None:
        app.register_blueprint(create_game_blueprint(game_service))
