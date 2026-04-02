from math import inf
from typing import List, Optional, Tuple

from datasource.repository.game_repository import GameRepository
from domain.model.current_game import CurrentGame
from domain.model.game_board import GameBoard
from domain.service.errors import GameValidationError
from domain.service.game_service import GameService


class MinimaxGameService(GameService):
    BOARD_SIZE = 3
    EMPTY = 0
    USER = 1
    COMPUTER = -1

    def __init__(self, repository: GameRepository) -> None:
        self._repository = repository

    def get_next_move(self, current_game: CurrentGame) -> CurrentGame:
        self.validate_current_game(current_game)
        if self.is_game_ended(current_game):
            self._repository.save_current_game(current_game)
            return current_game

        board = [row[:] for row in current_game.game_board.cells]
        best_move = self._find_best_move(board)
        if best_move is None:
            self._repository.save_current_game(current_game)
            return current_game

        row, col = best_move
        board[row][col] = self.COMPUTER

        updated_game = CurrentGame(
            game_id=current_game.game_id,
            game_board=GameBoard(cells=board),
        )
        self._repository.save_current_game(updated_game)
        return updated_game

    def validate_current_game(self, current_game: CurrentGame) -> None:
        board = current_game.game_board.cells
        self._validate_board_shape_and_values(board)

        stored_game = self._repository.get_current_game(current_game.game_id)
        if stored_game is None:
            self._validate_first_move(board)
            return

        if self.is_game_ended(stored_game):
            raise GameValidationError("Game has already ended.")

        previous_board = stored_game.game_board.cells
        user_moves_added = 0

        for i in range(self.BOARD_SIZE):
            for j in range(self.BOARD_SIZE):
                old_value = previous_board[i][j]
                new_value = board[i][j]

                if old_value != self.EMPTY and old_value != new_value:
                    raise GameValidationError(
                        "Previous moves cannot be changed."
                    )

                if old_value == self.EMPTY and new_value != self.EMPTY:
                    if new_value != self.USER:
                        raise GameValidationError(
                            "Only user move can be added before computer turn."
                        )
                    user_moves_added += 1

        if user_moves_added != 1:
            raise GameValidationError(
                "Exactly one new user move is required per request."
            )

        previous_user, previous_computer = self._count_symbols(previous_board)
        current_user, current_computer = self._count_symbols(board)

        if current_computer != previous_computer:
            raise GameValidationError("Computer moves cannot be edited.")

        if current_user != previous_user + 1:
            raise GameValidationError(
                "User must add exactly one new move compared to stored game."
            )

        if current_user != current_computer + 1:
            raise GameValidationError(
                "Invalid turn order. User should move exactly once before computer."
            )

    def is_game_ended(self, current_game: CurrentGame) -> bool:
        board = current_game.game_board.cells
        return self._winner(board) is not None or self._is_full(board)

    def _validate_board_shape_and_values(self, board: List[List[int]]) -> None:
        if len(board) != self.BOARD_SIZE:
            raise GameValidationError("Board must be 3x3.")

        for row in board:
            if len(row) != self.BOARD_SIZE:
                raise GameValidationError("Board must be 3x3.")
            for value in row:
                if value not in (self.EMPTY, self.USER, self.COMPUTER):
                    raise GameValidationError(
                        "Board values must be one of: 0 (empty), 1 (user), -1 (computer)."
                    )

    def _validate_first_move(self, board: List[List[int]]) -> None:
        user_count, computer_count = self._count_symbols(board)
        if computer_count != 0:
            raise GameValidationError(
                "Computer marks are not allowed in a new game request."
            )
        if user_count != 1:
            raise GameValidationError(
                "New game request must contain exactly one user move."
            )

    def _count_symbols(self, board: List[List[int]]) -> Tuple[int, int]:
        user_count = sum(cell == self.USER for row in board for cell in row)
        computer_count = sum(cell == self.COMPUTER for row in board for cell in row)
        return user_count, computer_count

    def _winner(self, board: List[List[int]]) -> Optional[int]:
        lines = []
        lines.extend(board)
        lines.extend([[board[row][col] for row in range(self.BOARD_SIZE)] for col in range(self.BOARD_SIZE)])
        lines.append([board[i][i] for i in range(self.BOARD_SIZE)])
        lines.append([board[i][self.BOARD_SIZE - i - 1] for i in range(self.BOARD_SIZE)])

        for line in lines:
            line_sum = sum(line)
            if line_sum == self.BOARD_SIZE:
                return self.USER
            if line_sum == -self.BOARD_SIZE:
                return self.COMPUTER
        return None

    def _is_full(self, board: List[List[int]]) -> bool:
        return all(cell != self.EMPTY for row in board for cell in row)

    def _find_best_move(self, board: List[List[int]]) -> Optional[Tuple[int, int]]:
        best_score = -inf
        best_move: Optional[Tuple[int, int]] = None

        for row in range(self.BOARD_SIZE):
            for col in range(self.BOARD_SIZE):
                if board[row][col] != self.EMPTY:
                    continue
                board[row][col] = self.COMPUTER
                score = self._minimax(board, is_maximizing=False)
                board[row][col] = self.EMPTY

                if score > best_score:
                    best_score = score
                    best_move = (row, col)

        return best_move

    def _minimax(self, board: List[List[int]], is_maximizing: bool) -> int:
        winner = self._winner(board)
        if winner == self.COMPUTER:
            return 1
        if winner == self.USER:
            return -1
        if self._is_full(board):
            return 0

        if is_maximizing:
            best_score = -inf
            for row in range(self.BOARD_SIZE):
                for col in range(self.BOARD_SIZE):
                    if board[row][col] != self.EMPTY:
                        continue
                    board[row][col] = self.COMPUTER
                    score = self._minimax(board, is_maximizing=False)
                    board[row][col] = self.EMPTY
                    best_score = max(best_score, score)
            return int(best_score)

        best_score = inf
        for row in range(self.BOARD_SIZE):
            for col in range(self.BOARD_SIZE):
                if board[row][col] != self.EMPTY:
                    continue
                board[row][col] = self.USER
                score = self._minimax(board, is_maximizing=True)
                board[row][col] = self.EMPTY
                best_score = min(best_score, score)
        return int(best_score)
