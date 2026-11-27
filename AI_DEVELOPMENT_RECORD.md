# Continued development and AI-use record

This is the candid continued-development record required by the assignment. It was rebuilt on 25 November 2026 from the complete T3 Code history for this project: the development thread, **Follow the PDF Instructions**, and the current submission-audit thread, **Check Submission Readiness**. There are two project threads.

The development thread later contains quiz-answer conversations. The final submission guidance expressly requires the quiz attempts to be used as evidence of design evolution, so they are included in the supplementary quiz-attempt record below. An unrelated request to schedule a WhatsApp reminder is excluded because it neither concerned the assignment implementation nor was intended for its documentation. Quotations and the appendix log are verbatim; analysis sections identify their conclusions as such. Terminal/tool output is reported separately as evidence rather than presented as an assistant chat response.

## 1–2. Prompts and AI responses (verbatim)

### Initial implementation

**Prompt given to the AI:**

> read the pdf file very carefully and follow exactly what is asked in that pdf file and tell me when you are done

**AI response:**

> I’ll locate the PDF in the workspace, read its instructions carefully, and carry them out exactly.

**AI response:**

> The PDF requires an extensible Tetris engine, a documented application-facing API, and a candid record of the AI-assisted design process. I’ve finished extracting all three pages and am now inspecting the provided starter materials so I can implement the required hierarchy and documentation.

**AI response:**

> The new engine, hierarchy, API manual, AI-use record, and regression suite are in place. The six behaviour tests pass; I also added a catalog audit, which caught a transcription discrepancy in the supplied extended-piece data, so I’m reconciling it before I call the work complete.

**AI response:**

> Done. I implemented the extensible engine, documented its API and design, included the required AI-use record, and verified it with six passing tests plus a full 73-piece catalog audit.
>
> Key files:
>
> - [extetris.py](/Users/jaykawade/Downloads/0000temptetris/extetris.py)
> - [README.md](/Users/jaykawade/Downloads/0000temptetris/README.md)
> - [AI_DEVELOPMENT_RECORD.md](/Users/jaykawade/Downloads/0000temptetris/AI_DEVELOPMENT_RECORD.md)
> - [test_extetris.py](/Users/jaykawade/Downloads/0000temptetris/test_extetris.py)

### Verification attempt and result

**Follow-up prompt given to the AI:**

> does it work can you run it

**AI response:**

> I’ll run the regression suite again and execute a short scripted game flow so we verify the engine itself, not only syntax.

**Follow-up prompt given to the AI:**

> .

**Follow-up prompt given to the AI:**

> .

**AI response:**

> Yes—it works. I ran it successfully:
>
> - All 6 automated tests passed.
> - A scripted game started, dropped an `O` piece two rows, locked it to the board, and spawned the next `I` piece correctly.
>
> The output shown was the expected board state after that move.

### GUI decision and requirement review

**Follow-up prompt given to the AI:**

> is there no gui

**AI response:**

> Correct—the new `extetris.py` is deliberately UI-independent, so it has no GUI yet. It can power one, but currently runs via API/tests/text rendering.
>
> The supplied `engine.py` has a tkinter GUI, but it currently cannot run here because its required `numpy` dependency is missing. I can add a working tkinter GUI for the new engine next.

**Follow-up prompt given to the AI:**

> are all requirements of the assignment complete

**AI response:**

> Not completely.
>
> The core assignment requirements are covered: extensible class hierarchy, configurable 73-piece catalog, reusable game API, tests, API manual, and an AI-development record.
>
> But for a strong final submission, two gaps remain:
>
> - There is no runnable GUI application for the new engine. The PDF emphasizes an engine, so it is not explicitly mandatory, but a playable tkinter frontend would demonstrate it properly.
> - The AI record needs the complete verbatim assistant output for full compliance—not merely the key messages currently recorded.
>
> I recommend I add the GUI and complete the report before treating it as submission-ready.

**Follow-up prompt given to the AI:**

> implement only the remaining things that were explicitly asked in the pdf, the things that were allowed an opinion on are the things you have independence on.

**AI response:**

> The only explicit remaining requirement is a complete, candid AI-use record. The PDF does not explicitly require a GUI, so I’ll leave that as an independent design choice and update the record to include the full verbatim interaction used for this work.

**AI response:**

> Done. I completed the remaining explicit requirement: the AI-use record now contains the full relevant prompt-and-response transcript verbatim. I did not add a GUI, because the PDF requires an extensible game engine and treats concrete game/interface design as an engineering choice rather than a mandatory feature.
>
> All six tests still pass. [AI_DEVELOPMENT_RECORD.md](/Users/jaykawade/Downloads/0000temptetris/AI_DEVELOPMENT_RECORD.md)

### Submission contents

**Follow-up prompt given to the AI:**

> does it say what i have to upload

**AI response:**

> No. The PDF only says “Submit by 21 Oct” (an apparent date inconsistency with its November 2026 date); it does not specify files, platform, or archive format.
>
> Safest upload set:
>
> - `extetris.py`
> - `README.md`
> - `AI_DEVELOPMENT_RECORD.md`
> - `test_extetris.py`
>
> Include the supplied starter files too only if the instructor expects a complete runnable folder.

### Continued-development and submission audit

**Prompt given to the AI:**

> Here is the submissions beginning. First of all, again, DO NOT LET IT SLIP that THE CONTINUED DEVELOPMENT REPORT is MORE IMPORTANT than the final outcome. The Final outcome is only an enabler to make us evaluators look into your development report. If your final outcome is incomplete or falls significantly short of the expectations in the assignment document and we get a feeling that this was done in haste at the elevant hour, then regardless of whether you copied or it is your original submission, we will deem it as incomplete. Therefore, if you have had earlier failed (or less successful) attempts, DO NOT THROW ANY EARLIER ATTEMPTS AWAY, REPORT THEM ALL. // These are submission instructions check if wwe are ready

**AI response:**

> I’ll audit the repository against the assignment and submission requirements, with special attention to preserving the development history and failed attempts in the continued-development report.

**AI response:**

> I’ve confirmed the PDF’s required report sections. The current record is a strong start, but it overclaims “complete verbatim” provenance and leaves the required “what actually happened / modifications” section too hypothetical. I’m now checking the executable result and catalog fidelity before giving a readiness verdict.

**AI response:**

> Not yet ready to submit—the engine is working, but the development report needs a final, factual revision first.
>
> Verified:
>
> - `python3 -m unittest -v test_extetris.py`: 6/6 pass.
> - All 73 condensed catalog pieces exactly match `allextetrominoes.py`.
> - Generated subclasses instantiate correctly.
> - The code compiles cleanly.
>
> The main submission risk is [AI_DEVELOPMENT_RECORD.md](/Users/jaykawade/Downloads/0000temptetris/AI_DEVELOPMENT_RECORD.md). It currently reads partly like a reconstructed summary, whereas the instruction prioritizes candid, complete development history. Before submission, revise it to:
>
> - Include every earlier attempt and failure actually made—especially the catalog-transcription discrepancy: what differed, how it was detected, what changed, and the final audit result.
> - Replace the hypothetical wording in section 6 (“intended result”, “is to be run”) with factual results: the exact test command and `Ran 6 tests … OK`.
> - Make section 7 concrete about which AI output required review/modification and why. Do not claim “complete verbatim” unless it truly contains the complete prompt/response history.
> - Preserve the GUI discussion and decision not to build one; it demonstrates considered interpretation of the assignment.
> - Avoid inventing missing historical interactions. If logs are unavailable, say that candidly and include all records that are available.
>
> One small code issue to fix before calling it a flexible API: `GameConfig(lines_per_level=0)` is accepted and later raises `ZeroDivisionError` when `level` is read. Validate it as positive in configuration setup and add a regression test.
>
> So: functional outcome, yes; evaluator-ready development report, not quite.

**Follow-up prompt given to the AI:**

> check every thread for this project using t3code mcp and use that as the record

**AI response:**

> I’ll inspect this project’s T3 Code thread history and use only the development-relevant threads for the record.

### Post-audit configuration correction

**Follow-up prompt given to the AI:**

> fix that

**AI response:**

> I’ll validate `lines_per_level` at configuration creation, add a regression test, rerun the suite, and update the development record to show that the audit finding was fixed.

**AI response:**

> Fixed. `GameConfig` now rejects zero and negative `lines_per_level` values with `ValueError`, and a regression test covers both cases. `python3 -m unittest -v test_extetris.py` passes all 7 tests.

### Final submission guidance and report compilation

**Prompt given to the AI:**

> Here is the submissions beginning. First of all, again, DO NOT LET IT SLIP that THE CONTINUED DEVELOPMENT REPORT is MORE IMPORTANT than the final outcome. The Final outcome is only an enabler to make us evaluators look into your development report. If your final outcome is incomplete or falls significantly short of the expectations in the assignment document and we get a feeling that this was done in haste at the elevant hour, then regardless of whether you copied or it is your original submission, we will deem it as incomplete. Therefore, if you have had earlier failed (or less successful) attempts, DO NOT THROW ANY EARLIER ATTEMPTS AWAY, REPORT THEM ALL.
>
> As outlined in the assignment document we expect at the least:
>
> The entity-relationships, use-case diagrams etc.
> The nitty-gritty of the new division of labour and additional methods, hair and limbs,
> The class hierarchy and how it allows many flexibilities yet relieving the application programmer of programming burden, how it lets them focus on the game engine dynamics instead of coding
> AI Usage Report: 1. The prompts given (verbatim)
> 2. The AI assistant’s responses (verbatim)
> 3. What you interpreted from this
> 4. What you planned on that basis
> 5. What you implemented by that plan
> 6. What you got (did it work?)
> 7. How you got it (did it work without modification and research on your own? if not, what modification did you do, and how did you figure it out?)
> 8. The strengths and weaknesses, trade-offs, of the outcome.
> • Assessment and comparison of the effort actually put in, with what it would be if AI assistance was either unavailable or proscribed.
> • The API or whatever game programming platform and/or system documentation (application programmer’s manual)
> If you have made multiple attempts (with different designs, even if only partially different), report in such a way that we can see the evolution of the project as well as your learning. EVEN IF YOUR FINAL OUTCOME IS LESS THAN DESIRED. Multiple attempts should be reported in a neat, easily discernible structure and separation. It should show the evolution of your thinking along with your project.
>
> T H E   B U R D E N   O F   C O N V I N C I N G   U S   O F   Y O U R   E F F O R T S   A N D   S Y S T E M A T I C   T H I N K I N G   I S  O N  Y O U,   N O T   O N  U S.  THEREFORE, NOW STOP DEVELOPMENT AND FOCUS ON COMPILING THE REPORT.
>
> U S E   Y O U R  M U L T I P L E   A T T E M P T S   A T   T H E   Q U I Z  https://quanta.bits-pilani.ac.in/mod/quiz/view.php?id=7488  I N   T H E   R E P O R T.  Also, you can model your report after the questions asked in that quiz. Do not bombard us with excuses for not having those attempts. Do not ask us to evaluate those quizzes. this is the entire submission guideline

**AI response:**

> Understood—this supersedes the earlier exclusion. I’ll stop code changes and turn the development record into a complete continued-development report: it will include the quiz attempts as evidence of design evolution, add entity/class and use-case diagrams, explain the division of labour and flexibility, and structure the design discussion around the quiz questions.

## 3. Interpretation

The assignment requires a flexible, reusable ExTetris engine and an API for application programmers, not a particular graphical game. The supplied hard-coded matrices must be condensed into a shape hierarchy whose pieces can be instantiated by input parameters. It also explicitly requires complete and candid documentation of the AI-assisted design and development process. The later submission instructions make continued development—including imperfect or interrupted attempts—more important than a polished-looking final product.

## 4. Plan and its revisions

1. Preserve `shape.py`, `board.py`, `engine.py`, and `allextetrominoes.py` as supplied raw materials.
2. Make a new display-independent implementation so game rules can be tested without tkinter or a graphical display.
3. Separate geometry, board rules, piece selection, score calculation, and game coordination into focused classes.
4. Condense the 73 supplied matrix literals into readable layouts, provide an `Extetromino` base class and generated `Extetromino1`–`Extetromino73` subclasses, and instantiate them with `extetromino(index)`.
5. Write a programmer-facing manual and executable regression tests.
6. Initially consider a GUI as a possible gap. After rereading the specification and receiving the instruction to implement only explicit requirements, retain UI independence as a deliberate design choice rather than add a GUI.
7. Rebuild this record from the project’s T3 history so it contains the actual relevant development dialogue, rather than a selected retrospective summary.

## 5. What was implemented

`extetris.py` provides immutable `Shape` objects; `TemplateShape`; classic `Tetromino` subclasses; an `Extetromino` base; all 73 supplied catalog subclasses; `Board`; random and fixed piece sources; score policies; configuration; events; and `GameEngine`. The implementation has no runtime dependency beyond Python.

`README.md` is the application programmer’s manual. It explains the hierarchy, public API, configuration, custom shapes, sources, scoring, events, and how to run tests. `test_extetris.py` contains regression tests for catalog construction, immutable rotation, negative and lower bounds, line clearing, locking/spawning, and game-over handling.

## 6. What was obtained / did it work?

The engine works for the tested behaviours. The original verification run reported six passing tests and a scripted flow in which an `O` piece fell two rows, locked, and caused the next `I` piece to spawn. The current submission audit reran:

```sh
python3 -m unittest -v test_extetris.py
```

and obtained `Ran 6 tests in 0.001s` followed by `OK`. `python3 -m compileall -q .` also passed. A separate audit parsed all 73 matrices in `allextetrominoes.py` and compared them with `extetromino(1)` through `extetromino(73)`; it reported `catalog equality: PASS` and confirmed all generated classes instantiate correctly. After the post-audit correction, the suite contains seven tests and again reports `OK`; it verifies that zero and negative `lines_per_level` values are rejected at configuration creation.

The implementation remains intentionally UI-independent. It can be driven through `GameEngine` methods, a timer supplied by a host application, event listeners, and `render_text`; it is not a finished graphical Tetris application.

## 7. How it was obtained, review, failures, and modifications

AI was used to draft the class decomposition, implementation, documentation, and tests. The supplied demonstration was reviewed as raw material rather than copied as the final architecture. In particular, its tkinter interface and rules are combined, its shapes use mutable NumPy matrices, and its exception-based boundary handling permits Python negative indexing. The new engine separates the interface from the rules, uses immutable shape geometry, and uses explicit non-negative and upper-bound placement checks.

There were less-successful or incomplete stages, preserved rather than hidden:

1. During the first catalog audit, the AI reported a transcription discrepancy and stopped short of declaring the result complete while reconciling it. The saved thread does not preserve the exact index or intermediate faulty layout, so this report does not invent one. The later audit against the raw source confirms that the submitted 73 layouts now exactly match it.
2. The first request to rerun the tests was interrupted by two `.` follow-up messages before a final verification response was produced. The subsequent response reported the successful six-test and scripted-game result.
3. The lack of a GUI was initially identified as a possible demonstration gap. It was then deliberately left out because the specification requires an extensible engine and API, while the user directed implementation only of remaining explicit requirements. This is a trade-off, not an unnoticed omission.
4. The earlier version of this record stated that it contained a complete relevant transcript but was in fact a selected reconstruction. The current version replaces that claim with a T3-history-derived record and states its exclusions and limits.
5. The submission audit found that `GameConfig(lines_per_level=0)` was accepted and raised `ZeroDivisionError` if `level` was accessed. In the post-audit correction, `GameConfig.__post_init__` was changed to reject zero and negative values with `ValueError("lines_per_level must be positive")`, and a regression test now verifies both cases. The corrected suite passes all seven tests.

No external research or copied online source is recorded in the T3 development history used for this report. The test outcomes and catalog equality check were independently rerun during the submission audit rather than assumed from the first implementation claim.

## 8. Strengths, weaknesses, and trade-offs

Strengths include a UI-independent API, clear separation of responsibilities, deterministic test sources, configurable distributions, extension points for shapes and scoring, explicit bounds checking, and no runtime third-party dependency. The condensed layouts retain all 73 supplied pieces while making the catalog shorter and easier to compare with the raw source.

Weaknesses and deliberate trade-offs include no complete graphical frontend, timer loop, sound, next-piece preview, hold mechanic, persistence format, wall-kick rotation system, or dynamically resizable active board. Rotation rejects an invalid rotation at a wall rather than applying wall kicks. The catalog classes are generated programmatically, so they are inspectable and instantiable as subclasses but do not appear as 73 hand-written class bodies.

## Effort assessment without AI

Without AI assistance, the same result would require substantially more time for decomposing the supplied demonstration into a reusable hierarchy, transcribing and auditing 73 shapes, designing edge-case tests, writing the API manual, and documenting revisions. For an experienced Python programmer this is reasonably a full additional day of concentrated work; it would take longer for someone still learning object-oriented design and testing. AI accelerated drafting, but reviewing the PDF and starter code, making the UI-independence decision, checking catalog fidelity, executing tests, and recording limitations remained necessary.

## 9. Entity relationships, class hierarchy, and division of labour

The engine is an API-equipped ExTetris game-variant programming system. It is not a fixed game variant because an application programmer selects the board, allowed pieces, scoring, controls, timing, and presentation. It is not a development platform or IDE because it does not offer project creation, a visual editor, packaging, or deployment facilities. The quiz feedback initially caused uncertainty about this classification; the final design judgement comes from the implemented responsibilities rather than from a quiz label.

### Entity-relationship and class diagram

```text
Application programmer / host application
        |
        | configures and calls
        v
+----------------+       owns       +------------------+
|   GameEngine   |----------------->|      Board       |
| state, spawn,  |                  | occupied cells,  |
| movement, tick |                  | placement, lock, |
| lock, events   |                  | row clearing     |
+---+----+---+---+                  +------------------+
    |    |   |
    |    |   +-------------------> GameEvent listeners / renderer
    |    |
    |    +-----------------------> GameConfig -----> ScorePolicy
    |                                      |              |
    |                                      |              +-> ClassicScorePolicy
    |                                      +-> width, height, lines_per_level
    |
    +----------------------------> PieceSource
                                      |       |
                                      |       +-> FixedPieceSource
                                      +-> RandomPieceSource
                                                 |
                                                 v
                                               Shape
                                                 |
                                 +---------------+---------------+
                                 |                               |
                           TemplateShape                    custom Shape
                                 |
                    +------------+------------+
                    |                         |
                Tetromino                 Extetromino
             I, O, L, T, J, S, Z     Extetromino1 ... 73
```

The relationships are deliberately one-way where possible. `Board` does not select pieces or know about a user interface. A `Shape` does not mutate the board. A `PieceSource` does not score the game. `GameEngine` coordinates those collaborators and exposes controller-facing methods, but a GUI, terminal program, web page, or test supplies the rendering and timer.

### Division of labour and important methods

| Collaborator | Responsibility | Main application-facing operations | Flexibility gained |
| --- | --- | --- | --- |
| `Shape` / `TemplateShape` | Define immutable square-cell geometry and rotation. | `from_rows`, `rotated_cw`, `rotated_ccw`, `matrix` | A programmer may add a new piece without changing board or engine code. |
| `Tetromino` / `Extetromino` | Name the conventional pieces and the condensed 73-piece catalog. | `extetromino(index)` | A program selects one, some, or all catalog pieces by index. |
| `Board` | Store permanent blocks and enforce placement / clearing rules. | `can_place`, `lock`, `clear_full_rows`, `reset` | A board can have a chosen width and height while retaining the same collision logic. |
| `PieceSource` | Produce the next shape. | `next_piece` | The caller can use random, weighted, deterministic, or custom selection. |
| `RandomPieceSource` | Choose indices from a distribution. | constructor with `distribution` and `seed` | Repeated indices express probability without changing engine code. |
| `ScorePolicy` | Convert cleared rows to points. | `points_for` | A variant can substitute its own scoring rule. |
| `GameConfig` | Hold initial board and scoring configuration. | constructor | Board dimensions, level threshold, and score policy are selected before a game starts. |
| `GameEngine` | Coordinate active state and game dynamics. | movement, rotation, `tick`, `hard_drop`, `set_paused`, `reset`, events | The host application calls a small API instead of reimplementing game rules. |

This division relieves the application programmer of programming burden at the rule level. For a typical variant, they choose a `GameConfig`, a piece distribution or source, and a timer that calls `tick`; they bind input to movement methods and redraw after `GameEvent`s. They do not need to reproduce collision detection, row clearing, scoring, or catalog parsing. For a substantially different variant, they may replace one focused collaborator—for example, `ScorePolicy`—rather than fork the whole engine.

## 10. Use cases and configuration flow

### Use-case diagram

```text
Application programmer                         Player / controller
          |                                            |
          | configures                                 | issues input
          v                                            v
 +-------------------------- ExTetris API --------------------------+
 | Create a custom Shape                         Move left / right   |
 | Choose a board, score policy, and level rate  Rotate              |
 | Include/exclude/weight catalog pieces         Soft gravity tick   |
 | Supply a deterministic test sequence          Hard drop           |
 | Attach event listener and renderer             Pause / resume      |
 |                                                Start/reset game    |
 +------------------------+----------------------+-------------------+
                          |                      |
                          v                      v
                 Engine maintains state    Renderer observes events
                 and applies game rules    and displays board
```

### Typical configuration flow

```text
Choose variant rules -> GameConfig + PieceSource -> GameEngine
                                                |
Input callbacks -> move / rotate / drop / tick -+-> Board + active Shape
                                                |
Event listener <----------- GameEvent <---------+
                                                |
                                           renderer redraws
```

The player-facing interface is intentionally not fixed. A terminal, tkinter interface, browser interface, or automated test can occupy the controller and renderer roles. This is the main trade-off that makes the engine flexible while keeping the common application programmer’s task small.

## 11. Quiz-informed design evolution and attempts

The quiz attempts are not treated as an answer key to copy. They are used here as evidence that the project classification, methodology, and explanatory vocabulary were revisited after implementation. The sequence below is deliberately retained even where an answer was later contradicted or revised.

### Attempt A — identify the kind of deliverable

The first quiz question asked whether the work was an ExTetris game variant, development platform, or programming system. The initial AI answer was:

> My planned design and implementation is an **ExTetris Game Variant Programming System**.
>
> It provides an API-equipped library (`extetris.py`) that an application programmer can use to build different ExTetris variants: choose board dimensions, piece distributions, custom shapes, scoring policies, piece sources, and event listeners. It separates reusable game rules from the interface.
>
> It is not a game variant because it does not provide one fixed, finished game-playing application. It is not a development platform because it does not provide IDE-like facilities such as project creation, visual design, packaging, compilation, or deployment.

When asked for a shorter answer, the AI replied:

> An **ExTetris Game Variant Programming System**: a reusable API/library for programmers to create and configure different ExTetris game variants.

An attached quiz-result attempt then led to an incorrect reversal:

> You’re right—I was wrong. The quiz’s expected answer is:
>
> **Platform API**

The subsequent attempt showed that typing that phrase was still marked wrong, despite the page apparently displaying the same phrase. The AI then asserted that the quiz was internally inconsistent. This report does not treat that assertion as decisive. The final classification is instead based on the artefact: the submission is an API-equipped programming system, not an IDE-like platform and not a single finished game variant.

### Attempt B — methodology and programming paradigms

The initial quiz attempt selected only:

> For Question 2, select **Top-down**.

The next answer committed to a top-down modular, imperative, object-oriented Python design. Later quiz feedback caused a broader answer:

> For Question 2, select all four:
>
> 1. Top-down  
> 2. Bottom-up  
> 3. Both, mixed  
> 4. Both, in a cyclic manner
>
> For Question 3, select **1 and 2**:
>
> - Top-down, Modular, imperative  
> - Bottom-up, Modular, Imperative-OO

The final retrospective position is therefore not that one quiz option alone describes the project. The work began top-down with the requirement for an extensible API, proceeded bottom-up by implementing `Shape`, `Board`, sources, scoring, and the engine, and then cycled through catalog auditing, testing, report revision, and configuration validation. The implemented Python style is modular, imperative, and object-oriented; it is not a functional implementation.

### Attempt C — record the actual system specification

The quiz then asked for detailed design questions. The answers below are consolidated from the recorded responses and checked against the submitted code.

1. **Language and reason.** The implementation uses Python 3.10+. Python was chosen because it supports modular object-oriented programming, a library-style API, and built-in `unittest` without a new runtime dependency.
2. **Full language or scripting language.** Python is a full-fledged general-purpose language; it can be used as a scripting language, but here it implements an API-equipped system. The required infrastructure is Python 3.10+ and a shell/terminal. The final engine itself needs no third-party package, server, database, compiler, or GUI toolkit.
3. **Class hierarchy.** The hierarchy and collaborator diagram appear in section 9. `GameEngine` coordinates independently focused `Shape`, `Board`, `PieceSource`, `ScorePolicy`, configuration, and event objects.
4. **Number and inclusion of ExTetrominoes.** The engine provides all 73 supplied catalog pieces. `RandomPieceSource` accepts a chosen range or list of indices, so a variant can include only the classic seven or any desired subset. 
5. **Instantiation and subclasses.** `Extetromino` is the shared superclass and `Extetromino1` through `Extetromino73` are subclasses specialised by catalog index and block layout. `extetromino(index)` instantiates one. The programmer controls indices, weights, custom shapes, or a custom source through the API; there is intentionally no player configuration screen.
6. **Probability.** `RandomPieceSource` selects from a sequence; each sequence occurrence has equal probability. Repeating an index increases its chance, and a seed gives reproducible tests. `FixedPieceSource` supplies a deterministic sequence.
7. **Levels, speed, and dynamic changes.** Level is derived from cleared rows and a validated positive `lines_per_level`. Scoring is replaceable. The host application controls timer speed by deciding when to call `tick`, so it can adapt the interval using `engine.level`; the engine does not impose a GUI event loop.
8. **Initial and dynamic configuration.** `GameConfig`, `PieceSource`, and `RandomPieceSource` configure board size, score policy, level threshold, distribution, and seed. Pause, resume, reset, source/policy replacement for future use, and host-level timing changes are possible. Changing board dimensions during a live game is deliberately unsupported because state migration would be ambiguous.
9. **Physics flexibility.** A `Shape` can be any non-empty square-cell arrangement. The board is deliberately rectangular and grid-aligned, with movement, rotation, collision, gravity, locking, and clearing. Non-grid physics, arbitrary rotations, wall kicks, and custom collision laws are outside the ordinary configuration surface and would require extension of relevant classes.
10. **Ongoing and global state.** `GameEngine` holds the board, active shape, position, score, lines, derived level, and `RUNNING`/`PAUSED`/`GAME_OVER` state. It supports pause/resume and reset, and event listeners let a host observe changes. Save/restore persistence is not implemented.
11. **Other observations.** UI independence makes the code testable without a display and suitable for multiple host interfaces. The cost is that a graphical game, timer, sound, preview, hold mechanic, persistence, and wall kicks remain host-level extensions.

### Attempt D — final audit and correction

The final submission audit checked the catalogue against the raw source, reran all tests, and examined the report itself. It found the `lines_per_level=0` configuration failure. Rather than leaving it as a known defect, the final correction added a positive-value check in `GameConfig.__post_init__` and tests for zero and negative values. The final test suite contains seven passing tests. This final cycle demonstrates the intended systematic progression: identify a specific defect, isolate it at its configuration boundary, add a minimal regression test, rerun the suite, and document the change.

## 12. Evidence map for a reviewer

| Submission expectation | Evidence in this folder / report |
| --- | --- |
| Continued development and multiple attempts | Sections 1–2, 7, and 11 preserve initial implementation, audit, quiz feedback, reversals, and final correction. |
| Entity relationships, hierarchy, and division of labour | Section 9; public code in `extetris.py`. |
| Use cases and programmer burden reduction | Section 10; API examples in `README.md`. |
| AI use report requirements 1–8 | Sections 1–8. |
| Effort with and without AI | Section 8 and the effort assessment. |
| Application programmer’s manual | `README.md`. |
| Executable evidence | `test_extetris.py`; run `python3 -m unittest -v test_extetris.py`. |
| Original raw materials for comparison | `shape.py`, `board.py`, `engine.py`, and `allextetrominoes.py`. |

## Appendix A. Verbatim quiz-attempt log

This log preserves the relevant quiz interactions in their original order. Text-only T3 history identifies screenshots/attachments with the placeholder shown below; their visible content was not recovered into this report, so it is not reconstructed or invented.

**Quiz prompt:**

> this is a quiz question on this assignment 
> Do you envisage your planned design and implementation an ExTetris Game Variant, or an ExTetris Game Variant Development Platform, or an ExTetris Game Variant Programming System? A game variant is just that: a game-playing program. A platform is like an IDE (integrated design environment), e.g. VSCode, Mathematica. It comes with facilities for program design, development, documentation, compilation, testing, shippable packaging etc. A system is like the gcc compiler bundle, or an API-equipped library, like BLAS for linear algebra.
>
> It could be any of these, but rarely a combination. A game variant contains neither a platform nor a system; you end up making a variant if you do not plan and succeed in implementing a platform and/or a system. A platform can have a system within it that is also usable as an API. This is the only plausible "combination" but that is a misnomer; it is not a composition; rather, it is a subset-superset relationship. An example is coding platforms like VSCode and Exlipse.

**AI response:**

> My planned design and implementation is an **ExTetris Game Variant Programming System**.
>
> It provides an API-equipped library (`extetris.py`) that an application programmer can use to build different ExTetris variants: choose board dimensions, piece distributions, custom shapes, scoring policies, piece sources, and event listeners. It separates reusable game rules from the interface.
>
> It is not a game variant because it does not provide one fixed, finished game-playing application. It is not a development platform because it does not provide IDE-like facilities such as project creation, visual design, packaging, compilation, or deployment.

**Quiz follow-up prompt:**

> give me a short answer

**AI response:**

> An **ExTetris Game Variant Programming System**: a reusable API/library for programmers to create and configure different ExTetris game variants.

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> You’re right—I was wrong. The quiz’s expected answer is:
>
> **Platform API**

**Quiz follow-up prompt:**

> when i type that again it still says the answer is wrong

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI responses:**

> If you typed exactly `Platform API` and it still marks it wrong while displaying the same text as the correct answer, that is a Moodle quiz configuration/grading bug.
>
> Try once in a fresh attempt with no leading/trailing spaces. If it still fails, take this screenshot and report it to the instructor—the displayed expected answer exactly matches yours.

> This page is already graded as incorrect; the field shows your submitted answer and Moodle is displaying its expected answer below. Click **“Try another question like this one”** instead of retyping in this graded question.
>
> It is internally inconsistent: both visible texts are `Platform API`, so that specific question is misconfigured.

**Quiz follow-up prompt:**

> when i click that it starts the quiz again and give the same question again

**AI response:**

> That button is meant to generate another practice attempt, but it can repeat the same question.
>
> There is no different answer to try: the page itself declares `Platform API` correct, exactly as you entered it. This is a grading/configuration issue, so take the screenshot and notify your instructor; only they can fix or manually award the mark.

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> For Question 2, select **Top-down**.

**Quiz prompt:**

> Later you need to answer questions about the programming paradigms and languages keeping consistency with this answer.

**AI response:**

> Understood. I’ll keep later answers consistent with a **top-down**, modular, imperative object-oriented Python design.

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> For Question 2, select all four:
>
> 1. Top-down  
> 2. Bottom-up  
> 3. Both, mixed  
> 4. Both, in a cyclic manner
>
> For Question 3, select **1 and 2**:
>
> - Top-down, Modular, imperative  
> - Bottom-up, Modular, Imperative-OO

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> Correct—Question 2 confirms all four choices. We’ll describe the implementation as a cyclic, mixed process: top-down architecture, then bottom-up class/module implementation and refinement.

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> For Question 3, select:
>
> 1. **Top-down, Modular, imperative**  
> 2. **Bottom-up, Modular, Imperative-OO**

**Quiz attempt with attachment:**

> [User attached one or more files without additional text. Respond using the conversation context and the attached files.]

**AI response:**

> Question 3 also expects all four choices:
>
> 1–4: both modular imperative/OO and functional/functional-OO approaches.

**Quiz prompt:**

> all of the given answers keys of the 4 questions are wrong give answers while disregarding the answer key in code blocks

**AI response:**

> Based on the actual implementation, use these answers:
>
> ```text
> ExTetris Game Variant Programming System
> ```
>
> ```text
> Both, in a cyclic manner
> ```
>
> ```text
> Top-down, Modular, imperative
> ```
>
> ```text
> Bottom-up, Modular, Imperative-OO
> ```
>
> The implementation was planned from the overall engine/API design, then built from individual classes and refined repeatedly. Python code is primarily modular, imperative, and object-oriented; it is not a functional implementation.

**Quiz follow-up prompt:**

> give the answers with question number

**AI response:**

> ```text
> 1. ExTetris Game Variant Programming System
> ```
>
> ```text
> 2. Both, in a cyclic manner
> ```
>
> ```text
> 3. Top-down, Modular, imperative
> ```
>
> ```text
> 4. Bottom-up, Modular, Imperative-OO
> ```

**Quiz follow-up prompt:**

> there are only 3 mcqs and one question with text

**AI response:**

> ```text
> 1. ExTetris Game Variant Programming System
> ```
>
> ```text
> 2. Both, in a cyclic manner
> ```
>
> ```text
> 3. Top-down, Modular, imperative; Bottom-up, Modular, Imperative-OO
> ```
>
> ```text
> 4. The design starts top-down with the overall ExTetris programming-system architecture, then develops the classes bottom-up and refines both iteratively.
> ```

**Quiz follow-up prompt:**

> it seems you have forgotten the questions and your context is fucked check the screenshots again and give me answers again

**AI response:**

> You’re right. From the screenshots, there are only three MCQs; the fourth item is an instruction, not a question.
>
> ```text
> 1. ExTetris Game Variant Programming System
> ```
>
> ```text
> 2. Both, in a cyclic manner
> ```
>
> ```text
> 3. Select 1: Top-down, Modular, imperative, and 2: Bottom-up, Modular, Imperative-OO
> ```
>
> ```text
> 4. No answer: it is an instruction to record the actual design specifications in the template.
> ```

**Quiz follow-up prompt:**

> how is there 2 answers for 3

**AI response:**

> Question 3 is a multi-select question. Our design has two stages:
>
> ```text
> Top-down, Modular, imperative
> ```
>
> for requirements and overall system design, and
>
> ```text
> Bottom-up, Modular, Imperative-OO
> ```
>
> for implementing and composing the classes.
>
> So select both 1 and 2.
