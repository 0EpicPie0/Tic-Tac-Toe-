from domain.model.current_game import CurrentGame
from web.model.current_game_payload import CurrentGamePayload
from web.model.game_board_payload import GameBoardPayload


class DomainToWebMapper:
    @staticmethod
    def map(current_game: CurrentGame) -> CurrentGamePayload:
        return CurrentGamePayload(
            game_id=str(current_game.game_id),
            game_board=GameBoardPayload(cells=[row[:] for row in current_game.game_board.cells]),
        )
