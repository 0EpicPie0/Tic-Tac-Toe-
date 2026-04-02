from datasource.model.current_game_record import CurrentGameRecord
from domain.model.current_game import CurrentGame
from domain.model.game_board import GameBoard


class DatasourceToDomainMapper:
    @staticmethod
    def map(current_game_record: CurrentGameRecord) -> CurrentGame:
        cells = [row[:] for row in current_game_record.game_board.cells]
        return CurrentGame(
            game_id=current_game_record.game_id,
            game_board=GameBoard(cells=cells),
        )
