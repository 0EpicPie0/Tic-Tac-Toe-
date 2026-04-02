from copy import deepcopy
import unittest

from di.container import Container


class GameApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = Container().create_app()
        self.client = self.app.test_client()

    def test_first_move_returns_computer_reply(self) -> None:
        game_id = "00000000-0000-0000-0000-000000000111"
        payload = {
            "game_board": {
                "cells": [
                    [1, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ]
            }
        }

        response = self.client.post(f"/game/{game_id}", json=payload)

        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["game_id"], game_id)
        cells = body["game_board"]["cells"]
        self.assertEqual(sum(cell == 1 for row in cells for cell in row), 1)
        self.assertEqual(sum(cell == -1 for row in cells for cell in row), 1)
        self.assertEqual(cells[0][0], 1)

    def test_second_turn_with_one_new_user_move_is_valid(self) -> None:
        game_id = "00000000-0000-0000-0000-000000000222"
        first_payload = {
            "game_board": {
                "cells": [
                    [1, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ]
            }
        }

        first_response = self.client.post(f"/game/{game_id}", json=first_payload)
        self.assertEqual(first_response.status_code, 200)
        first_board = first_response.get_json()["game_board"]["cells"]

        second_board = deepcopy(first_board)
        for row in range(3):
            for col in range(3):
                if second_board[row][col] == 0:
                    second_board[row][col] = 1
                    break
            else:
                continue
            break

        second_payload = {"game_board": {"cells": second_board}}
        second_response = self.client.post(f"/game/{game_id}", json=second_payload)

        self.assertEqual(second_response.status_code, 200)
        second_cells = second_response.get_json()["game_board"]["cells"]
        self.assertEqual(sum(cell == 1 for row in second_cells for cell in row), 2)
        self.assertEqual(sum(cell == -1 for row in second_cells for cell in row), 2)

    def test_rejects_invalid_uuid(self) -> None:
        payload = {
            "game_board": {
                "cells": [
                    [1, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ]
            }
        }
        response = self.client.post("/game/not-a-uuid", json=payload)
        self.assertEqual(response.status_code, 400)

    def test_rejects_new_game_without_exactly_one_user_move(self) -> None:
        game_id = "00000000-0000-0000-0000-000000000333"
        payload = {
            "game_board": {
                "cells": [
                    [0, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ]
            }
        }

        response = self.client.post(f"/game/{game_id}", json=payload)
        self.assertEqual(response.status_code, 400)

    def test_rejects_tampering_with_previous_moves(self) -> None:
        game_id = "00000000-0000-0000-0000-000000000444"
        first_payload = {
            "game_board": {
                "cells": [
                    [1, 0, 0],
                    [0, 0, 0],
                    [0, 0, 0],
                ]
            }
        }
        first_response = self.client.post(f"/game/{game_id}", json=first_payload)
        self.assertEqual(first_response.status_code, 200)
        first_board = first_response.get_json()["game_board"]["cells"]

        tampered_board = deepcopy(first_board)
        tampered_board[0][0] = 0
        for row in range(3):
            for col in range(3):
                if tampered_board[row][col] == 0:
                    tampered_board[row][col] = 1
                    break
            else:
                continue
            break

        response = self.client.post(
            f"/game/{game_id}",
            json={"game_board": {"cells": tampered_board}},
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()

