# Snake Game

A single-player desktop Snake game built with Python and Pygame. Move the snake around an 800 × 600 window, collect food to grow, and avoid the walls and your own body. Each piece of food earns five points.

![Snake gameplay](docs/gameplay.gif)

## Run locally

Use Python 3 with Pygame and a graphical desktop.

```sh
git clone https://github.com/Akhilesh970/Snake-game.git
cd Snake-game
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run:

```sh
python -m pip install -r requirements.txt
python snake.py
```

## Controls

| Action | Control |
| --- | --- |
| Start | Click the game window or press Enter |
| Move | Arrow keys or W, A, S, D |
| Exit | Close the window or press Escape |

The game shows the final score before returning to the start screen. Scores belong to the current session.

## How it works

`snake.py` contains the menu, gameplay loop, and game-over screen. A single event loop handles all three screens. Movement uses 10-pixel grid cells, food spawns only on unoccupied cells, and collision rules run separately from rendering.
