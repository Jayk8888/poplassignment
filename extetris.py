"""A reusable, UI-independent engine for extended Tetris variants.

The public classes in this module deliberately contain no tkinter code.  An
application supplies pieces, listens for :class:`GameEvent` objects, and is
free to draw the returned board in a terminal, GUI, browser, or test suite.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from random import Random
from typing import Callable, Iterable, Iterator, Sequence


Cell = tuple[int, int]  # (row, column), relative to the shape's top left
Position = tuple[int, int]


class Shape:
    """An immutable block shape.

    Subclasses normally pass a compact sequence of ``#``/``.`` rows to
    :meth:`from_rows`; application authors can also create a ``Shape`` from
    any iterable of relative ``(row, column)`` cells.
    """

    def __init__(self, cells: Iterable[Cell], name: str = "custom") -> None:
        normalised = self._normalise(cells)
        if not normalised:
            raise ValueError("a shape must contain at least one occupied cell")
        self._cells = frozenset(normalised)
        self.name = name

    @staticmethod
    def _normalise(cells: Iterable[Cell]) -> set[Cell]:
        raw = {(int(row), int(column)) for row, column in cells}
        if not raw:
            return set()
        min_row = min(row for row, _ in raw)
        min_column = min(column for _, column in raw)
        return {(row - min_row, column - min_column) for row, column in raw}

    @classmethod
    def from_rows(cls, rows: Sequence[str], name: str = "custom") -> "Shape":
        """Create a shape from rows containing ``#`` (filled) and ``.`` (empty)."""
        if not rows or not all(rows):
            raise ValueError("rows must be a non-empty sequence of non-empty strings")
        width = len(rows[0])
        if any(len(row) != width for row in rows):
            raise ValueError("all shape rows must have the same width")
        cells = [(r, c) for r, row in enumerate(rows) for c, char in enumerate(row)
                 if char == "#"]
        if any(char not in ".#" for row in rows for char in row):
            raise ValueError("shape rows may contain only '.' and '#'")
        return cls(cells, name)

    @property
    def cells(self) -> tuple[Cell, ...]:
        return tuple(sorted(self._cells))

    @property
    def height(self) -> int:
        return max(row for row, _ in self._cells) + 1

    @property
    def width(self) -> int:
        return max(column for _, column in self._cells) + 1

    def matrix(self) -> tuple[tuple[bool, ...], ...]:
        """Return a rectangular Boolean representation for renderers."""
        return tuple(
            tuple((row, column) in self._cells for column in range(self.width))
            for row in range(self.height)
        )

    def rotated_cw(self) -> "Shape":
        """Return a clockwise-rotated, normalised copy of this shape."""
        return Shape(((column, self.height - 1 - row) for row, column in self._cells), self.name)

    def rotated_ccw(self) -> "Shape":
        """Return a counter-clockwise-rotated, normalised copy of this shape."""
        return Shape(((self.width - 1 - column, row) for row, column in self._cells), self.name)

    def __str__(self) -> str:
        return "\n".join("".join("#" if cell else "." for cell in row) for row in self.matrix())

    def __repr__(self) -> str:
        return f"Shape(name={self.name!r}, cells={self.cells!r})"


class TemplateShape(Shape):
    """Base class for named shape subclasses declared with a ``layout``."""

    layout: tuple[str, ...] = ()
    shape_name: str = "template"

    def __init__(self) -> None:
        template = Shape.from_rows(self.layout, self.shape_name)
        super().__init__(template.cells, self.shape_name)


class Tetromino(TemplateShape):
    """Base class for conventional four-block, edge-connected pieces."""


class I(Tetromino):
    layout, shape_name = ("####",), "I"


class O(Tetromino):
    layout, shape_name = ("##", "##"), "O"


class L(Tetromino):
    layout, shape_name = ("###", "#.."), "L"


class T(Tetromino):
    layout, shape_name = ("###", ".#."), "T"


class J(Tetromino):
    layout, shape_name = ("###", "..#"), "J"


class S(Tetromino):
    layout, shape_name = (".##", "##."), "S"


class Z(Tetromino):
    layout, shape_name = ("##.", ".##"), "Z"


# The supplied raw-material file used 73 Boolean arrays.  This catalog keeps
# exactly the same shapes in a concise, inspectable representation.  The
# classes are generated below so every catalog entry is an Extetromino subclass.
EXTETROMINO_LAYOUTS: tuple[tuple[str, ...], ...] = (
    ("####",), ("##", "##"), ("###", "#.."), ("###", ".#."), ("###", "..#"), (".##", "##."), ("##.", ".##"),
    ("#.#", ".##"), ("##.", "#.#"), ("####",), ("####",), ("###.", "...#"), ("##.#", "..#."), ("##..", "..##"),
    ("#.##", ".#.."), ("#.#.", ".#.#"), ("#..#", ".##."), ("#...", ".###"), (".##.", "#..#"), (".#..", "#.##"),
    ("..#.", "##.#"), ("##", "#.", ".#"), ("#.", "##", ".#"), ("#.", ".#", "##"), ("##.", ".#.", "..#"),
    ("##.", "..#", ".#."), ("##.", "..#", "..#"), ("#.#", ".#.", "#.."), ("#.#", ".#.", ".#."), ("#.#", ".#.", "..#"),
    ("#..", "##.", "..#"), ("#..", "#.#", ".#."), ("#..", "#..", ".##"), ("#..", ".##", "#.."), ("#..", ".##", ".#."),
    ("#..", ".##", "..#"), ("#..", ".#.", "#.#"), ("#..", ".#.", ".##"), (".##", "#..", "#.."), (".##", "#..", ".#."),
    (".##", ".#.", "#.."), (".#.", "##.", "..#"), (".#.", "#.#", "#.."), (".#.", "#.#", ".#."), (".#.", "#.#", "..#"),
    (".#.", "#..", ".##"), (".#.", ".##", "#.."), (".#.", ".#.", "#.#"), (".#.", "..#", "##."), ("..#", "##.", "#.."),
    ("..#", "##.", ".#."), ("..#", "##.", "..#"), ("..#", "#.#", ".#."), ("..#", ".##", "#.."), ("..#", ".#.", "##."),
    ("..#", ".#.", "#.#"), ("..#", "..#", "##."), ("##..", "..#.", "...#"), ("#...", ".##.", "...#"), ("#...", ".#.#", "..#."),
    ("#...", ".#..", "..##"), (".#..", "#.#.", "...#"), ("#.", "#.", "#.", ".#"), ("#.", "#.", ".#", ".#"),
    ("#.", ".#", "#.", ".#"), ("#.", ".#", ".#", ".#"), ("#..", "#..", ".#.", "..#"), ("#..", ".#.", ".#.", "..#"),
    ("#..", ".#.", "..#", ".#."), ("#..", ".#.", "..#", "..#"), (".#.", "#..", ".#.", "..#"), ("#...", ".#..", "..#.", "...#"),
    ("...#", "..#.", ".#..", "#..."),
)


class Extetromino(TemplateShape):
    """Base for corner-connected catalog pieces; subclasses have an ``index``."""

    index: int = 0

    def __init__(self) -> None:
        if not 1 <= self.index <= len(EXTETROMINO_LAYOUTS):
            raise ValueError("Extetromino subclasses must define a catalog index")
        self.layout = EXTETROMINO_LAYOUTS[self.index - 1]
        self.shape_name = f"Extetromino{self.index}"
        super().__init__()


EXTETROMINO_TYPES: dict[int, type[Extetromino]] = {}
for _index in range(1, len(EXTETROMINO_LAYOUTS) + 1):
    _piece_type = type(f"Extetromino{_index}", (Extetromino,), {"index": _index})
    globals()[_piece_type.__name__] = _piece_type
    EXTETROMINO_TYPES[_index] = _piece_type


def extetromino(index: int) -> Extetromino:
    """Instantiate catalog piece ``index`` (1 through 73)."""
    try:
        return EXTETROMINO_TYPES[index]()
    except KeyError as error:
        raise ValueError(f"unknown extetromino index: {index}") from error


PieceFactory = Callable[[], Shape]


class PieceSource:
    """Pluggable source of fresh pieces used by :class:`GameEngine`."""

    def next_piece(self) -> Shape:
        raise NotImplementedError


class RandomPieceSource(PieceSource):
    """Choose catalog pieces with replacement; repeated values act as weights."""

    def __init__(self, distribution: Sequence[int] = tuple(range(1, 8)), seed: int | None = None) -> None:
        if not distribution:
            raise ValueError("piece distribution must not be empty")
        for index in distribution:
            if index not in EXTETROMINO_TYPES:
                raise ValueError(f"unknown extetromino index: {index}")
        self.distribution = tuple(distribution)
        self._random = Random(seed)

    def next_piece(self) -> Shape:
        return extetromino(self._random.choice(self.distribution))


class FixedPieceSource(PieceSource):
    """Cycle through supplied factories or shapes; useful for variants and tests."""

    def __init__(self, pieces: Sequence[Shape | PieceFactory], repeat: bool = True) -> None:
        if not pieces:
            raise ValueError("at least one piece is required")
        self._pieces = tuple(pieces)
        self._repeat = repeat
        self._position = 0

    def next_piece(self) -> Shape:
        if not self._repeat and self._position >= len(self._pieces):
            raise StopIteration("the fixed piece source is exhausted")
        item = self._pieces[self._position % len(self._pieces)]
        self._position += 1
        return item() if callable(item) else Shape(item.cells, item.name)


class Board:
    """Mutable board state, with placement and row-clearing rules isolated from UI."""

    def __init__(self, width: int = 10, height: int = 20) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("board width and height must be positive")
        self.width, self.height = width, height
        self._rows: list[list[bool]] = [[False] * width for _ in range(height)]

    def occupied(self, row: int, column: int) -> bool:
        return self._rows[row][column]

    def can_place(self, shape: Shape, position: Position) -> bool:
        top, left = position
        return all(
            0 <= top + row < self.height and 0 <= left + column < self.width
            and not self._rows[top + row][left + column]
            for row, column in shape.cells
        )

    def lock(self, shape: Shape, position: Position) -> None:
        if not self.can_place(shape, position):
            raise ValueError("cannot lock a shape outside or overlapping the board")
        top, left = position
        for row, column in shape.cells:
            self._rows[top + row][left + column] = True

    def clear_full_rows(self) -> int:
        survivors = [row for row in self._rows if not all(row)]
        cleared = self.height - len(survivors)
        self._rows = [[False] * self.width for _ in range(cleared)] + survivors
        return cleared

    def reset(self) -> None:
        self._rows = [[False] * self.width for _ in range(self.height)]

    def matrix(self) -> tuple[tuple[bool, ...], ...]:
        return tuple(tuple(row) for row in self._rows)


class GameState(str, Enum):
    RUNNING = "running"
    PAUSED = "paused"
    GAME_OVER = "game_over"


@dataclass(frozen=True)
class GameEvent:
    """A small UI-neutral notification emitted after a meaningful game change."""

    kind: str
    lines: int = 0
    score: int = 0


class ScorePolicy:
    """Extension point converting a row-clear count into score points."""

    def points_for(self, cleared_lines: int, level: int) -> int:
        return cleared_lines * 100 * level


class ClassicScorePolicy(ScorePolicy):
    """A conventional Tetris table, scaled by one-based level."""

    _POINTS = (0, 100, 300, 500, 800)

    def points_for(self, cleared_lines: int, level: int) -> int:
        base = self._POINTS[cleared_lines] if cleared_lines < len(self._POINTS) else cleared_lines * 300
        return base * level


@dataclass
class GameConfig:
    width: int = 10
    height: int = 20
    lines_per_level: int = 10
    score_policy: ScorePolicy = field(default_factory=ClassicScorePolicy)

    def __post_init__(self) -> None:
        if self.lines_per_level <= 0:
            raise ValueError("lines_per_level must be positive")


class GameEngine:
    """The game coordinator. Call ``tick`` from any timer or event loop.

    ``move``, ``rotate_cw``, ``rotate_ccw``, ``hard_drop``, and ``tick`` are
    deliberately simple controller-facing API methods.  Register a listener
    to redraw after events, or inspect :meth:`render_text` / :attr:`board`.
    """

    def __init__(self, config: GameConfig | None = None, piece_source: PieceSource | None = None) -> None:
        self.config = config or GameConfig()
        self.board = Board(self.config.width, self.config.height)
        self.piece_source = piece_source or RandomPieceSource()
        self.listeners: list[Callable[[GameEvent], None]] = []
        self.state = GameState.RUNNING
        self.score = 0
        self.lines = 0
        self.active: Shape | None = None
        self.position: Position = (0, 0)
        self.spawn()

    @property
    def level(self) -> int:
        return self.lines // self.config.lines_per_level + 1

    def add_listener(self, listener: Callable[[GameEvent], None]) -> None:
        self.listeners.append(listener)

    def _emit(self, kind: str, lines: int = 0) -> None:
        event = GameEvent(kind, lines, self.score)
        for listener in tuple(self.listeners):
            listener(event)

    def spawn(self) -> bool:
        if self.state == GameState.GAME_OVER:
            return False
        try:
            piece = self.piece_source.next_piece()
        except StopIteration:
            self.state = GameState.GAME_OVER
            self._emit("source_exhausted")
            return False
        if piece.width > self.board.width:
            raise ValueError(f"piece {piece.name!r} is wider than this board")
        position = (0, (self.board.width - piece.width) // 2)
        self.active, self.position = piece, position
        if not self.board.can_place(piece, position):
            self.state = GameState.GAME_OVER
            self._emit("game_over")
            return False
        self._emit("spawned")
        return True

    def set_paused(self, paused: bool) -> None:
        if self.state != GameState.GAME_OVER:
            self.state = GameState.PAUSED if paused else GameState.RUNNING
            self._emit("paused" if paused else "resumed")

    def move(self, row_delta: int, column_delta: int) -> bool:
        if self.state != GameState.RUNNING or self.active is None:
            return False
        row, column = self.position
        candidate = (row + row_delta, column + column_delta)
        if not self.board.can_place(self.active, candidate):
            return False
        self.position = candidate
        self._emit("moved")
        return True

    def move_left(self) -> bool:
        return self.move(0, -1)

    def move_right(self) -> bool:
        return self.move(0, 1)

    def rotate_cw(self) -> bool:
        return self._rotate(lambda shape: shape.rotated_cw())

    def rotate_ccw(self) -> bool:
        return self._rotate(lambda shape: shape.rotated_ccw())

    def _rotate(self, transform: Callable[[Shape], Shape]) -> bool:
        if self.state != GameState.RUNNING or self.active is None:
            return False
        rotated = transform(self.active)
        if not self.board.can_place(rotated, self.position):
            return False
        self.active = rotated
        self._emit("rotated")
        return True

    def tick(self) -> bool:
        """Advance gravity once; return whether the active piece moved down."""
        if self.state != GameState.RUNNING:
            return False
        if self.move(1, 0):
            return True
        self._lock_active()
        return False

    def hard_drop(self) -> int:
        """Drop to the floor, lock, spawn another piece, and return distance moved."""
        if self.state != GameState.RUNNING:
            return 0
        distance = 0
        while self.move(1, 0):
            distance += 1
        self._lock_active()
        return distance

    def _lock_active(self) -> None:
        if self.active is None:
            return
        self.board.lock(self.active, self.position)
        cleared = self.board.clear_full_rows()
        self.lines += cleared
        self.score += self.config.score_policy.points_for(cleared, self.level)
        self._emit("locked", cleared)
        self.spawn()

    def reset(self) -> None:
        self.board.reset()
        self.state, self.score, self.lines = GameState.RUNNING, 0, 0
        self.active = None
        self.spawn()
        self._emit("reset")

    def render_text(self, filled: str = "[]", empty: str = "  ") -> str:
        """Return the current board with the active shape overlaid, without mutating it."""
        rows = [list(row) for row in self.board.matrix()]
        if self.active is not None:
            top, left = self.position
            for row, column in self.active.cells:
                if 0 <= top + row < self.board.height and 0 <= left + column < self.board.width:
                    rows[top + row][left + column] = True
        return "\n".join("".join(filled if cell else empty for cell in row) for row in rows)
