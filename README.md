# Minesweeper AI Agent

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![CS50 AI](https://img.shields.io/badge/CS50AI-Project%201b-A51C30)
![Tests](https://img.shields.io/badge/Tests-unittest-blue)

A knowledge-based AI agent that plays **Minesweeper** using propositional logic, constraint propagation, and subset inference. Built for **CS50's Introduction to Artificial Intelligence with Python**.

## Overview

The agent maintains a knowledge base of logical sentences. Each sentence states that exactly `count` mines exist among a particular set of cells:

```text
{(0, 1), (1, 0), (1, 1)} = 1
```

The AI uses revealed cell numbers to identify guaranteed-safe cells and known mines. When no safe move can be proven, it selects a random move among cells that have not been visited and are not known mines.

The AI does not win every game: some Minesweeper boards require guessing when the available information is insufficient.

## Inference Rules

The implementation applies three forms of logical inference:

1. **Safe-cell inference**  
   If a sentence has `count == 0`, every cell in that sentence is safe.

2. **Mine inference**  
   If the number of cells equals `count`, every cell in that sentence is a mine.

3. **Subset inference**  
   If `set1` is a subset of `set2`, then:

   ```text
   set1 = count1
   set2 = count2
   ------------------------
   set2 - set1 = count2 - count1
   ```

Inference is repeated until no new knowledge can be derived. Whenever a cell is marked safe or as a mine, all existing sentences are updated accordingly.

## Project Structure

```text
minesweeper/
├── minesweeper.py       # Game model, Sentence class, and AI agent
├── runner.py            # Graphical game runner supplied by CS50
├── requirements.txt     # Pygame dependency for the graphical runner
├── test_minesweeper.py  # Unit tests for logic and AI behavior
├── .gitignore
└── README.md
```

## Requirements

- Python 3.12
- Pygame, installed through `requirements.txt`
- The AI implementation itself uses only Python's standard library

## Installation

From the project directory on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the Game

```powershell
python runner.py
```

Use the graphical interface to play manually or allow the AI to make moves.

## Run Tests

```powershell
python -m unittest -v
```

The tests cover:

- Known-safe and known-mine detection
- Sentence updates after marking cells
- Adding revealed-cell knowledge
- Direct mine inference
- Subset inference
- Safe and random move selection

## Implementation Notes

- Cells are represented as `(row, column)` tuples.
- Known mines and safe cells are tracked separately.
- Existing sentences are updated whenever new cell information is discovered.
- Newly inferred sentences are deduplicated before being added.
- `make_safe_move` never modifies the agent's knowledge.
- `make_random_move` excludes previously selected cells and known mines.

## References

- [CS50 AI — Minesweeper Project](https://cs50.harvard.edu/ai/projects/1/minesweeper/)
- Game and starter files supplied by CS50.

## Author

**Nabeel Mirza**  
GitHub: [@nabeelmirza1105-a11y](https://github.com/nabeelmirza1105-a11y)