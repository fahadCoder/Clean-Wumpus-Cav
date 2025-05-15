# Wumpus-Cave Path Evaluator
This small Python utility reads “problem” files that describe a grid map and a movement plan, checks whether the plan visits all empty spaces, and writes out a “Good Plan” or “Bad Plan” solution file for each input.



## 📋 Dependencies

- **Python**: 3.8 or higher  
- **Standard library only** (no external packages required)

If you don’t already have Python installed, download it from [python.org](https://www.python.org/downloads/) or use your platform’s package manager (e.g. `apt install python3`, `brew install python`).



## Repository Structure

-    .
- ├── assignment/
- │   └── problems/
- │       ├── problem_a_01.txt
- │       └── ...
- ├── uw64eqyr-1/
- │   └── solutions/
- │       └── solution_a_01.txt
- ├── Solution_a.py            ← main script
- └── README.md




## Map & Command Reference

- X — wall 
- (space) — empty cell (must be visited)
- ^, >, v, < start cell + facing direction
- Plan commands
- L — turn left 90°
- R — turn right 90°
- M — move one cell forward (if not a wall)

