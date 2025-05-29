# Wumpus-Cave Path Evaluator
This small Python utility reads “problem” files that describe a grid map and a movement plan, checks whether the plan visits all empty spaces, and writes out a “Good Plan” or “Bad Plan” solution file for each input.



## 📋 Dependencies

- **Python**: 3.8 or higher  
- **Standard library only** (no external packages required)

If you don’t already have Python installed, download it from [python.org](https://www.python.org/downloads/) or use your platform’s package manager (e.g. `apt install python3`, `brew install python`).



## Repository Structure

-    .
- ├── uw64eqyr-1/
- │   └── solutions/
- │       └── solution_a_01.txt
- │   └── problems/
- │       └── problem_a_01.txt
- │   └── example-problems/
- │       └── problem_a_01.txt
- ├── Solution_a.py            ← main script
- ├── verify.py
- └── README.md

## Problem File Format (`problem_[abcdef]_*.txt`)
 Each problem file must have:
 1. **First line**: a sequence of instructions, each of:
   - `L` (turn left 90°)  
   - `R` (turn right 90°)  
   - `M` (move forward one cell)  

 2. **Remaining lines**: the map grid. 



 ## How It Works
1. Read all `problem_a_*.txt` files from `problems/`, in sorted order.  
2. **Parse** each file:
   - Drop first line.
   - Strip newlines.
   - Split off the first line as the **plan** (list of `L`, `R`, `M`).
   - Read the rest as the **grid**.
3. **Scan** the grid to collect:
   - `ActualTraverse`: all coordinates of empty cells (spaces) and the start cell.
   - `StartingPosition` and `StartingDirection` (from `S` or a directional symbol).
   - `Ports`: all index with `P` will be save in it
4. **Simulate** the plan:
   - Maintain a current direction (`^`, `>`, `v`, `<`).
   - On `L` or `R`, rotate using lookup tables.
   - On `M`, compute the next cell and, if it’s in `ActualTraverse`, move there and record it in `Visited`.
 5. **Compare** `Visited` vs. `ActualTraverse`:
   - If they match exactly, the plan is **GOOD**.
   - Otherwise, it’s **BAD** and the script lists each missed coordinate as `column, row`.
 6. **Write** the result to `solutions_a/solution_a_<n>.txt`



## Map & Command Reference

- X — wall 
- (space) — empty cell (must be visited)
- ^, >, v, < start cell + facing direction
- Plan commands
- L — turn left 90°
- R — turn right 90°
- M — move one cell forward (if not a wall)

## Running the Code
 To execute the script, open a terminal in the project root directory and run:
 ```bash
 python Solution.py
 ```
 This will process all `problem_[ab]_*.txt` files in the `problems/` folder and output solution in `Mysolutions/`.--

 ## Verify the Code on example problems
 To verify the script, open a terminal in the project root directory and run:
 ```bash
 python verify.py Mysolutions
 ```
 This will check all `example solution` files in the `Mysolutions/` folder and print the points.
