# Pygame 2D Puzzle Game

A modular, lightweight 2D grid-based Sokoban puzzle game built from scratch with Python and Pygame. Designed with clean separation of concerns across game logic, level management, rendering, audio, and configuration.

---

## 🎮 Game Concept & Features

- **Core Mechanic:** Classic grid-based Sokoban puzzle system with non-mutating movement validation (`moved`, `pushed`, `blocked`).
- **10 Progressive Levels:** 10 handcrafted, solvable ASCII grid levels scaling from introductory single-box puzzles to multi-box challenges.
- **Game States & Menus:**
  - **Main Menu:** `Start`, `Exit`
  - **Pause Menu:** `Resume`, `Restart`, `Main Menu`, `Exit`
  - **Victory Screen:** Displays total moves across all levels with `Play Again`, `Main Menu`, and `Exit` options
- **Live HUD & Move Tracking:** Tracks per-level move counts in the top-right HUD and accumulates total moves across a full run.
- **Sound Effects (SFX):** Integrated CC0 WAV audio feedback (Kenney Interface Sounds) for walking, pushing crates, blocked collisions, menu navigation, level completion, and game victory.
- **Controls:**
  - `W / A / S / D` or `Arrow Keys`: Move player / Navigate menus
  - `Enter` or `Space`: Confirm menu selection / Advance to next level after completion
  - `R`: Restart current level
  - `Esc`: Pause or resume gameplay (exits from Main Menu)

---

## 🏗 Architecture & Code Structure

The project follows a decoupled 5-module architecture with bundled audio assets and automated release workflows:

```text
PuzzleGame/
├── main.py                        # Entry point, game state loop, event handling, and audio triggers
├── constants.py                   # Screen dimensions (16:9), target FPS, tile sizes, offsets, and color palette
├── level.py                       # 10 ASCII level maps and coordinate matrix parser
├── gameLogic.py                   # Non-mutating movement verification, box-pushing physics, and win condition
├── renderer.py                    # Grid entities, HUD overlay, win banner, and menu rendering
├── sounds/                        # CC0 WAV sound effects (move, push, blocked, level_win, victory, menu)
└── .github/workflows/release.yml  # Cross-platform PyInstaller build & GitHub Release pipeline
```

---

## 📦 Download Prebuilt Binaries

Standalone executables for **Linux**, **Windows (`.exe`)**, and **macOS (`.zip`)** are built automatically via GitHub Actions and published on the **[Releases](https://github.com/YagYz/PuzzleGame/releases)** page. No Python installation is required to play the release builds.

---

## ⚙️ Running from Source

### Prerequisites
- Python 3.10 or higher
- `pip` package manager

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YagYz/PuzzleGame.git
   cd PuzzleGame
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install pygame
   ```

4. **Run the game:**
   ```bash
   python main.py
   ```

---

## 📐 Screen & Resolution

- **Base Resolution:** 1280x720 (16:9 Aspect Ratio)
- **Tile Size:** 64x64 px
- **Target Frame Rate:** Stable 60 FPS capped via `pygame.time.Clock()`

---

## 📝 Note on AI Assistance

> All Python source code, game logic, rendering, and architecture implementations in this repository were hand-written by the developer. This `README.md` documentation file (and the ASCII level layouts in `level.py`) was created with the assistance of **Gemini 4 Neon**.
