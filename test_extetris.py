"""Executable regression tests and small API examples for extetris.py."""

import unittest

from extetris import (
    Board, Extetromino, FixedPieceSource, GameConfig, GameEngine, GameState,
    I, O, Shape, extetromino,
)


class ShapeTests(unittest.TestCase):
    def test_catalog_has_73_subclasses_and_preserves_dimensions(self):
        piece = extetromino(12)
        self.assertIsInstance(piece, Extetromino)
        self.assertEqual((piece.height, piece.width), (2, 4))
        self.assertEqual(len(piece.cells), 4)
        self.assertTrue(all(len(extetromino(index).cells) == 4 for index in range(1, 74)))

    def test_rotation_is_immutable(self):
        original = Shape.from_rows(("###", "#.."), "example")
        rotated = original.rotated_cw()
        self.assertEqual(str(original), "###\n#..")
        self.assertEqual(str(rotated), "##\n.#\n.#")


class BoardTests(unittest.TestCase):
    def test_out_of_bounds_including_negative_coordinates_collides(self):
        board = Board(4, 4)
        self.assertFalse(board.can_place(O(), (0, -1)))
        self.assertFalse(board.can_place(O(), (3, 0)))
        self.assertTrue(board.can_place(O(), (1, 1)))

    def test_clear_full_rows_preserves_falling_blocks(self):
        board = Board(4, 4)
        board.lock(I(), (3, 0))
        board.lock(Shape.from_rows(("#",), "marker"), (2, 0))
        self.assertEqual(board.clear_full_rows(), 1)
        self.assertTrue(board.occupied(3, 0))
        self.assertFalse(board.occupied(2, 0))


class EngineTests(unittest.TestCase):
    def test_lines_per_level_must_be_positive(self):
        with self.assertRaisesRegex(ValueError, "lines_per_level must be positive"):
            GameConfig(lines_per_level=0)
        with self.assertRaisesRegex(ValueError, "lines_per_level must be positive"):
            GameConfig(lines_per_level=-1)

    def test_hard_drop_locks_and_spawns_the_next_piece(self):
        engine = GameEngine(GameConfig(width=4, height=4), FixedPieceSource((O, I)))
        self.assertEqual(engine.active.name, "O")
        self.assertEqual(engine.hard_drop(), 2)
        self.assertEqual(engine.active.name, "I")
        self.assertTrue(engine.board.occupied(3, 1))

    def test_spawn_collision_ends_game(self):
        engine = GameEngine(GameConfig(width=4, height=4), FixedPieceSource((O, O)))
        engine.board.lock(O(), (0, 1))
        self.assertFalse(engine.spawn())
        self.assertEqual(engine.state, GameState.GAME_OVER)


if __name__ == "__main__":
    unittest.main(verbosity=2)
