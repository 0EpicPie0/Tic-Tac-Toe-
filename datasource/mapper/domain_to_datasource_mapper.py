from datasource.model.current_game_record import CurrentGameRecord
from datasource.model.game_board_record import GameBoardRecord
from domain.model.current_game import CurrentGame


class DomainToDatasourceMapper:
    @staticmethod
    def map(current_game: CurrentGame) -> CurrentGameRecord:
        cells = [row[:] for row in current_game.game_board.cells]
        return CurrentGameRecord(
            game_id=current_game.game_id,
            game_board=GameBoardRecord(cells=cells),
        )
