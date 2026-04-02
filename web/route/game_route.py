from flask import Blueprint, jsonify, request

from domain.service.errors import GameValidationError
from domain.service.game_service import GameService
from web.mapper.domain_to_web_mapper import DomainToWebMapper
from web.mapper.web_to_domain_mapper import WebToDomainMapper
from web.model.current_game_payload import CurrentGamePayload


def create_game_blueprint(game_service: GameService) -> Blueprint:
    game_blueprint = Blueprint("game", __name__)

    @game_blueprint.post("/game/<string:current_game_uuid>")
    def post_game(current_game_uuid: str):
        try:
            request_data = request.get_json(silent=True)
            payload = CurrentGamePayload.from_dict(request_data, current_game_uuid)
            current_game = WebToDomainMapper.map(payload)
            updated_game = game_service.get_next_move(current_game)
            response_payload = DomainToWebMapper.map(updated_game)
            return jsonify(response_payload.to_dict()), 200
        except (ValueError, GameValidationError) as exc:
            return jsonify({"error": str(exc)}), 400

    return game_blueprint
