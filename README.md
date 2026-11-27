# exTetris: extensible Tetris engine

This submission turns the supplied proof-of-concept into a reusable, tested Python game engine. It has no compulsory graphical toolkit: an application can use it in a terminal, a tkinter UI, a web UI, or automated tests. The original `shape.py`, `board.py`, and `engine.py` are retained as supplied raw materials; the new implementation is `extetris.py`.

## What was designed

```
Shape
├── TemplateShape
│   ├── Tetromino ── I, O, L, T, J, S, Z
│   └── Extetromino ── Extetromino1 ... Extetromino73
Board              PieceSource ── RandomPieceSource / FixedPieceSource
                                      │
ScorePolicy ────────────────────── GameEngine ── GameEvent listeners / renderer
```

`Shape` owns geometry and safe immutable rotation. `Board` owns occupied cells, bounds checks, locking, and row clearing. `PieceSource` owns piece selection and weighting. `ScorePolicy` is replaceable scoring behaviour. `GameEngine` coordinates these collaborators and presents the API; it does not know about tkinter or any particular display.

The 73 supplied pieces are condensed into one readable `#`/`.` catalog and exposed as actual `Extetromino1` through `Extetromino73` subclasses. For example, `extetromino(12)` creates the supplied 4-by-2 extended piece. The classic seven remain named `Tetromino` subclasses.

## Application programmer's manual

Python 3.10+ is sufficient; there are no third-party dependencies.

```python
from extetris import GameConfig, GameEngine, RandomPieceSource

# A repeated index makes that catalog piece twice as likely.
source = RandomPieceSource(distribution=(1, 2, 3, 4, 5, 6, 7, 12, 12), seed=7)
game = GameEngine(GameConfig(width=10, height=20), source)

game.add_listener(lambda event: print(event.kind, event.lines, event.score))
game.move_left()       # controller callback
game.rotate_cw()       # controller callback
game.tick()            # call once per gravity timer interval
game.hard_drop()       # space-bar callback
print(game.render_text())
```

The main public API is:

| Class / method | Role |
| --- | --- |
| `Shape(cells, name)` / `Shape.from_rows(rows, name)` | Define a new shape. `#` denotes a block. |
| `shape.rotated_cw()` / `rotated_ccw()` | Return a new shape; the original is unchanged. |
| `extetromino(index)` | Create a supplied catalog shape (1–73). |
| `Board.can_place(shape, position)` | Query a legal placement without changing state. |
| `RandomPieceSource(distribution, seed)` | Select catalog pieces; duplicate indices supply weights. |
| `FixedPieceSource(pieces)` | Cycle explicit shapes/factories—useful for a custom game or tests. |
| `GameEngine(config, source)` | Start a game and spawn its first piece. |
| `move_left`, `move_right`, `rotate_cw`, `rotate_ccw`, `tick`, `hard_drop` | Controller operations; return success/distance as appropriate. |
| `set_paused(bool)`, `reset()` | Game lifecycle operations. |
| `add_listener(callback)` | Receive `GameEvent` notifications after state changes. |
| `render_text()` | Simple renderer for a terminal or diagnostic view. |

### Extending the engine

An application can make a named subclass without changing the engine:

```python
from extetris import FixedPieceSource, GameEngine, TemplateShape

class Stair(TemplateShape):
    shape_name = "stair"
    layout = ("#..", "##.", ".##")

game = GameEngine(piece_source=FixedPieceSource((Stair,)))
```

To change scoring, subclass `ScorePolicy` and override `points_for(cleared_lines, level)`, then provide it in `GameConfig(score_policy=...)`. To attach a GUI, bind its timer to `tick`, input controls to the movement methods, and redraw from an event listener using `board`, `active`, `position`, or `render_text`. This separation makes the UI replaceable and makes game rules unit-testable without a display.

## Run and verify

```sh
python3 -m unittest -v test_extetris.py
```

See [AI_DEVELOPMENT_RECORD.md](AI_DEVELOPMENT_RECORD.md) for the required candid AI-use report.
