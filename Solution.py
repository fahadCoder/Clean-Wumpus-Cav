
from pathlib import Path
from typing import List, Tuple,Union,Optional, Any, Dict, Sequence, Set
from collections import deque


RIGHT_TURN = {'^': '>', '>': 'v', 'v': '<', '<': '^'}
LEFT_TURN  = {'^': '<', '<': 'v', 'v': '>', '>': '^'}

Mover={
        'v':(1,0),
        '^':(-1,0),
        '<':(0,-1),
        '>':(0,1),
    }

directions = ['<', '>', '^', 'v']


# ****************Functions Start****************************

def traverse_map(
    instructions: str,
    StartingPossition: Tuple[int, int],
    StartingDirection: Any,
    actual_traverse: Set[Tuple[int, int]],
    ports: Sequence[Tuple[int, int]],
    mover: Dict[Any, Tuple[int, int]],
    left_turn: Dict[Any, Any],
    right_turn: Dict[Any, Any],
) -> List[Tuple[int, int]]:
    
    row, col = StartingPossition
    direction = StartingDirection
    visited: List[Tuple[int, int]] = []
    visited.append(StartingPossition)

    for ch in instructions:
        if ch == 'L':
            direction = left_turn[direction]
        elif ch == 'R':
            direction = right_turn[direction]
        elif ch == 'M':
            dr, dc = mover[direction]
            new_pos = (row + dr, col + dc)

            if new_pos in actual_traverse:
                row, col = new_pos
                visited.append(new_pos)
            elif new_pos in ports:
                idx = ports.index(new_pos)
                row, col = ports[1 - idx]

        # print("visited return are :",visited)

    return visited

def write_plan_result(
    remaining_items: List[Tuple[int, int]],
    txt_file: Path,
    solution_dir: Path
) -> None:
    
    if not Remainig_Items:
            result = "GOOD PLAN\n"
    else:
            result = "BAD PLAN\n" + "\n".join(f"{j}, {i}" for i, j in remaining_items)

        
    parts = txt_file.stem.split('_')
    _, file_type, suffix = parts

    # now file_type is "a" or "b"
    solution_name = f"solution_{file_type}_{suffix}.txt"
    path = solution_dir / solution_name
    path.write_text(result, encoding='utf-8')
    


def write_solution(
    txt_file: Path,
    solution_dir: Path,
    hold_remaining: Optional[List[Tuple[Union[int,str],Union[int,str]]]] = None
) -> None:
   
    # decide header and body by whether hold_remaining has data
    if hold_remaining:
        header = "BAD PLAN\n"
        body = "\n".join(f"{j}, {i}" for i, j in hold_remaining)
    else:
        header = "GOOD PLAN\n"
        body = ""

    # extract file_type and suffix from stem
    parts = txt_file.stem.split('_')
    _, file_type, suffix = parts
    # build output path
    solution_name = f"solution_{file_type}_{suffix}.txt"
    dest = solution_dir / solution_name
    # write result
    dest.write_text(header + body, encoding='utf-8')
    print(f"Wrote {dest} ({'GOOD' if not hold_remaining else 'BAD'} PLAN)")

def Parse_map(
    clean_map: List[str]
) -> Tuple[
    List[Tuple[int,int]],  # actual_traverse
    Optional[Tuple[int,int]],  # starting_position
    Optional[str],  # starting_direction
    List[Tuple[int,int]]  # ports
]:
    # print("mpa from parse map :", clean_map)
    actual_traverse: List[Tuple[int,int]] = []
    ports:          List[Tuple[int,int]] = []
    starting_position: Optional[Tuple[int,int]] = None
    starting_direction: Optional[str] = None

    for i, row in enumerate(clean_map):
        for j, ch in enumerate(row):
            if(ch==" "):
                actual_traverse.append((i,j))
                # print("Empty Possition: ",i,j)

            elif ch in ('S','>','<','v','V','^'):
                actual_traverse.append((i,j))
                starting_position=(i,j)
                # print("starting Possition: ",i,j)

                if ch in ('>','<','v','V','^'):
                    starting_direction=ch



            elif(ch=="P"):
                ports.append((i,j))

    return actual_traverse, starting_position, starting_direction, ports

State = Tuple[int,int,str]  # (row, col, facing)


def bfs_to_nearest(
    free_cells: Set[Tuple[int,int]],
    start: State,
    targets: Set[Tuple[int,int]]
) -> Tuple[str, State]:
    """
    BFS in (r,c,dir) space until we hit any (r,c) in targets.
    Returns (instr_seq, final_state).
    """
    R = C = None  # grid bounds aren't needed if we check free_cells membership
    seen = {start}
    q = deque([(start, "")])

    while q:
        (r, c, face), path = q.popleft()
        if (r, c) in targets:
            return path, (r, c, face)

        # move forward if that cell is free
        dr, dc = Mover[face]
        nxt = (r+dr, c+dc, face)
        if (nxt[0], nxt[1]) in free_cells and nxt not in seen:
            seen.add(nxt)
            q.append((nxt, path + "M"))

        # turn left
        lf = (r, c, LEFT_TURN[face])
        if lf not in seen:
            seen.add(lf)
            q.append((lf, path + "L"))

        # turn right
        rf = (r, c, RIGHT_TURN[face])
        if rf not in seen:
            seen.add(rf)
            q.append((rf, path + "R"))

    raise RuntimeError("Some targets are unreachable")

def compute_traversal_plan(
    actual_traverse: List[Tuple[int,int]],
    StartingPossition: Tuple[int,int],
    StartingDirection: str
) -> str:
    """
    Returns a sequence of L/R/M that visits every
    coord in actual_traverse starting from (StartingPossition, StartingDirection).
    """
    free: Set[Tuple[int,int]] = set(actual_traverse)
    cur_state: State = (StartingPossition[0], StartingPossition[1], StartingDirection)
    visited: Set[Tuple[int,int]] = { (StartingPossition[0], StartingPossition[1]) }
    plan_parts: List[str] = []

    # keep going until we've covered all free cells
    while visited != free:
        # find unvisited cells
        targets = free - visited
        seq, new_state = bfs_to_nearest(free, cur_state, targets)
        plan_parts.append(seq)

        # simulate that seq to mark all stepped‐on cells
        r, c, face = cur_state
        for cmd in seq:
            if cmd == "M":
                dr, dc = Mover[face]
                r, c = r+dr, c+dc
                visited.add((r, c))
            elif cmd == "L":
                face = LEFT_TURN[face]
            else:  # "R"
                face = RIGHT_TURN[face]

        cur_state = (r, c, face)

    return "".join(plan_parts)

# ****************Functions End****************************

problem_dir=Path(r'problems')
solution_dir=Path(r'Mysolutions')
solution_dir.mkdir(parents=True,exist_ok=True)

for txt_file in sorted(problem_dir.glob('problem_[abcd]_*.txt')):

    with txt_file.open('r',encoding='utf-8') as f:
        lines=f.readlines()

    print(txt_file.name)
    lines=[line.rstrip('\n') for line in lines]
    # print("lines ",lines)

    CleanMap=lines[1:]
    # print("clean map ",CleanMap)
    # Plan=[CleanMap.pop(0)]
    # print("clean map after pop ",CleanMap)
    ActualTraverse=[]
    StartingPossition=None
    STartingDirection=None
    Ports=[]
    NewPossition=None
    current_position=StartingPossition
    # map=Plan[0]
    Visited=[]
    if lines[0] =='CHECK PLAN':

        Plan=[CleanMap.pop(0)]
        map=Plan[0]
        ActualTraverse,StartingPossition,STartingDirection,Ports=Parse_map(CleanMap)

        if not STartingDirection:
            counter=0
            hold_Remaining_all=[]
            for i in range(len(directions)):
                
                dir=directions[i]
                # print("dir is ",dir)
                Visited=traverse_map(
                map,
                StartingPossition,
                dir,
                ActualTraverse,
                Ports,
                Mover,
                LEFT_TURN,
                RIGHT_TURN
            )
                Remainig_Items=list(set(ActualTraverse)^set(Visited))
                if not Remainig_Items:
                    counter+=1
                    
                else:
                    hold_Remaining_all = list(dict.fromkeys(hold_Remaining_all + Remainig_Items))

            
            write_solution
            if counter==4:
                write_solution(txt_file,solution_dir)

            else:
                write_solution(txt_file,solution_dir,hold_Remaining_all)

        else:
            Visited=traverse_map(
                map,
                StartingPossition,
                STartingDirection,
                ActualTraverse,
                Ports,
                Mover,
                LEFT_TURN,
                RIGHT_TURN
            )

            Remainig_Items=list(set(ActualTraverse)^set(Visited))
            # write_plan_result(Remainig_Items, txt_file, solution_dir)
            
            if Remainig_Items:
                write_solution(txt_file,solution_dir,Remainig_Items)

            else:
                write_solution(txt_file,solution_dir)


        
    else:
        # print("find plan",CleanMap)
        ActualTraverse,StartingPossition,STartingDirection,Ports=Parse_map(CleanMap)

        plan = compute_traversal_plan(ActualTraverse, StartingPossition, STartingDirection)
        # print("Plan ",plan)
        parts = txt_file.stem.split('_')
        _, file_type, suffix = parts

        # now file_type is "a" or "b"
        solution_name = f"solution_{file_type}_{suffix}.txt"
        path = solution_dir / solution_name
        path.write_text(plan, encoding='utf-8')

        

    
    
    