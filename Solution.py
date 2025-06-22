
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
                # actual_traverse.append((i,j))

    return actual_traverse, starting_position, starting_direction, ports

State = Tuple[int,int,str]  # (row, col, facing)

def bfs_to_nearest(
    free_cells: Set[Tuple[int,int]],
    portal_map: Dict[Tuple[int,int],Tuple[int,int]],
    start: State,
    targets: Set[Tuple[int,int]]
) -> Tuple[str, State]:
    """
    BFS in (row, col, facing) space to the nearest target cell.
    Moves: 'M' = step forward, 'L' = turn left, 'R' = turn right.
    If stepping onto a portal cell, you immediately teleport via portal_map.
    """
    seen = {start}
    q = deque([(start, "")])

    while q:
        (r, c, face), path = q.popleft()
        if (r, c) in targets:
            return path, (r, c, face)

        # Move forward
        dr, dc = Mover[face]
        nr, nc = r + dr, c + dc
        if (nr, nc) in free_cells:
            # optional teleport
            nr, nc = portal_map.get((nr, nc), (nr, nc))
            nxt = (nr, nc, face)
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, path + "M"))

        # Turn left
        lf = (r, c, LEFT_TURN[face])
        if lf not in seen:
            seen.add(lf)
            q.append((lf, path + "L"))

        # Turn right
        rf = (r, c, RIGHT_TURN[face])
        if rf not in seen:
            seen.add(rf)
            q.append((rf, path + "R"))

    raise RuntimeError("No reachable target found")
# ************************************************************************************
# def plan_from(startingpossition: Tuple[int, int], direction: str, targets: Set[Tuple[int, int]], portals: Optional[List[Tuple[int, int]]], portal_map: Dict[Tuple[int, int], Tuple[int, int]]) -> Tuple[str, Set[Tuple[int, int]]]:
#     # Prepare free cells: targets + portals
#     free = set(targets)
#     if portals:
#         free |= set(portals)

#     cur_state = (startingpossition[0], startingpossition[1], direction)
#     visited = {startingpossition}
#     plan_parts = []

#     # Continue until all targets are visited
#     while visited & targets != targets:
#         targets_left = targets - visited
#         seq, _ = bfs_to_nearest(free, portal_map, cur_state, targets_left)
#         plan_parts.append(seq)

#         # Replay the sequence
#         r, c, face = cur_state
#         for cmd in seq:
#             if cmd == 'M':
#                 dr, dc = Mover[face]
#                 r, c = r + dr, c + dc
#                 # Check if the new position is in actual_traverse (valid move)
#                 if (r, c) in targets:
#                     print("targets")
#                     r, c = portal_map.get((r, c), (r, c))  # Handle portal teleportation
#                     visited.add((r, c))  # Add the new position to visited
#                 if (r, c) in portal_map:
#                      print("Enter in portals")
#                      print("before ",((r,c)))
#                      r, c = portal_map[(r, c)]  # Teleport to the portal destination
#                      print("aftre ",((r,c)))

#             elif cmd == 'L':
#                 face = LEFT_TURN[face]
#             elif cmd == 'R':
#                 face = RIGHT_TURN[face]
#         cur_state = (r, c, face)

#     return "".join(plan_parts), visited

def simulate_plan(ActualTraverse,plan, start_pos, start_dir, portal_map):
    # print("ActualTraverse,plan, start_pos, start_dir, portal_map",ActualTraverse,plan, start_pos, start_dir, portal_map)
    # print("actual traverse in simulate plan ",ActualTraverse)
    # print("\n***** Simulate plan function Started\n")
    visited = {start_pos}
    r, c = start_pos
    face = start_dir
    for cmd in plan:
        if cmd == 'M':
            # only for temporary check
            tr,tc=Mover[face]
            ttr,ttc=r + tr, c + tc
            
            # r, c = portal_map.get((r, c), (r, c))
            # visited.add((r, c))
            # print("enter in M")


            if (ttr,ttc) in ActualTraverse:
                    dr, dc = Mover[face]
                    r, c = r + dr, c + dc
                    # print("targets")
                    # print("Enter in Actual traverse")
                    r, c = portal_map.get((r, c), (r, c))  # Handle portal teleportation
                    visited.add((r, c))  # Add the new position to visited
                    # print("new possition and direction",r,c,face)
            if (ttr,ttc) in portal_map:
                     dr, dc = Mover[face]
                     r, c = r + dr, c + dc
                    #  print("Enter in portals")
                    #  print("before ",((r,c)))
                    #  print("Enter in portals")
                     r, c = portal_map[(r, c)]  # Teleport to the portal destination
                    #  print("new possition and direction",r,c,face)
                    #  print("aftre ",((r,c)))
        elif cmd == 'L':
            face = LEFT_TURN[face]
            # print("enter in L new possition and direction ",r,c,face)
        elif cmd == 'R':
            face = RIGHT_TURN[face]
            # print("enter in R new possition and direction ",r,c,face)

    # print("\n***** Simulate plan function ended\n")
    return visited, (r, c, face)

def visit_remaining_cells(ActualTraverse, simulated_visited, end_state, portal_map, portals):
    # Find remaining cells to visit (unvisited)
    # print("ActualTraverse, simulated_visited, end_state, portal_map, portals",ActualTraverse, simulated_visited, end_state, portal_map, portals)
    # print("start from ",end_state)
    remaining = set(ActualTraverse) - simulated_visited
    # print("remaining cells are ",remaining)

    if not remaining:
        # print("All cells have already been visited.")
        return "", simulated_visited  # No additional movement needed

    # print(f"Remaining cells to visit: {remaining}")
    
    # Start the new movement plan from the end state (final position and direction)
    r, c, face = end_state
    new_plan_parts = []

    # Convert ActualTraverse to set for fast lookup
    free = set(ActualTraverse)
    if portals:
        free |= set(portals)  # Add portals to the free set for BFS traversal

    # Iterate over remaining cells and generate the plan
    while remaining:
        # Target the next unvisited cell
        target = remaining.pop()

        # Find a path to the target (BFS or other approach)
        # print(f"Finding path to target: {target}")
        seq, _ = bfs_to_nearest(free, portal_map, (r, c, face), {target})  # Use BFS to find path to target
        new_plan_parts.append(seq)  # Add the sequence of movements to the new plan

        # Replay the movements to update visited positions
        for cmd in seq:
            if cmd == 'M':
                # print("Enter M ")
                # print("face ",face)
                dr, dc = Mover[face]
                r, c = r + dr, c + dc
                r, c = portal_map.get((r, c), (r, c))  # Teleport if portal
                simulated_visited.add((r, c))  # Mark as visited
                # print("visited : ",r,c)

         

            elif cmd == 'L':
                face = LEFT_TURN[face]
                # print("new face after L ",face)
            elif cmd == 'R':
                face = RIGHT_TURN[face]
                # print("new face after R ",face)


    # Return the updated plan and the new set of visited positions
    return "".join(new_plan_parts), simulated_visited

def compute_traversal_plan(
    actual_traverse: List[Tuple[int, int]],
    start_pos: Tuple[int, int],
    start_dir: Optional[str] = None,
    portals: Optional[List[Tuple[int, int]]] = None
) -> str:
  
    portal_map: Dict[Tuple[int, int], Tuple[int, int]] = {}
    if len(portals) == 2:
        a, b = portals
        portal_map[a] = b
        portal_map[b] = a
    # Helper to compute for a single starting direction
    def _plan_for_dir(direction: str) -> str:
        # print("\n***** Base plan function started\n")
        free: Set[Tuple[int, int]] = set(actual_traverse)
        local_portals = portals or []
        if local_portals:
            free |= set(local_portals)

        # portal_map: Dict[Tuple[int, int], Tuple[int, int]] = {}
        # if len(local_portals) == 2:
        #     a, b = local_portals
        #     portal_map[a] = b
        #     portal_map[b] = a

        # initial state
        r0, c0 = start_pos
        cur_state: State = (r0, c0, direction)
        visited: Set[Tuple[int, int]] = {(r0, c0)}
        plan_parts: List[str] = []
        # count=0
        while visited != free:
            targets = free - visited
            # print("free ",free)
            # print("visited ",visited)
            # print("target ",targets)
            seq, new_state = bfs_to_nearest(free, portal_map, cur_state, targets)
            # count+=1
            # print("count is  ",count)
            plan_parts.append(seq)
            # print("Seq is ",seq)
            # print("plan parts is : ",plan_parts)

            # replay the sequence to mark visited
            r, c, face = cur_state
            # print("starting point",cur_state)
            for cmd in seq:
                if cmd == "M":
                    # print("ENter M ")
                    dr, dc = Mover[face]
                    r, c = r + dr, c + dc
                    r, c = portal_map.get((r, c), (r, c))
                    visited.add((r, c))
                    # print("new possition and direction ",r,c,face)
                elif cmd == "L":
                    face = LEFT_TURN[face]
                    # print("Enter in L new direction ",face)
                else:  # cmd == "R"
                    face = RIGHT_TURN[face]
                    # print("Enter in R new direction ",face)

            cur_state = (r, c, face)

        r=list(set(ActualTraverse)^set(visited))
        # print("Actual ",ActualTraverse)
        # print("visited ",visited)
        # print("remaining is ",r)

        # print("\n***** Base plan function ended\n")
        return "".join(plan_parts)

    # If a starting direction is specified, just run for that
    if start_dir is not None:
        return _plan_for_dir(start_dir)
    
    

    # Otherwise, try each facing in order and concatenate
    # plan, visited = plan_from(start_pos, start_dir, actual_traverse, portals, portal_map)
    base_plan=_plan_for_dir('^')
    # print("base_plan",base_plan)
    final_plan=base_plan
    for d in ['>', 'v', '<']:
        # Calling the functions
        # print("for starting direction ",d)
        simulated_visited, end_state = simulate_plan(ActualTraverse, final_plan, start_pos, d, portal_map)

        # Now pass this data to visit remaining cells
        patch_plan, updated_visited = visit_remaining_cells(ActualTraverse, simulated_visited, end_state, portal_map, portals)
        # print("direction ",d)
        # print("plan ",patch_plan)
        # The final full plan is the original base plan + the patch plan
        final_plan = final_plan + patch_plan



        # print("Final cleaning plan:", final_plan)
        # print("***************")
        # print("ActualTraverse",ActualTraverse)
        # print("simulated_visited",simulated_visited)
        # print("start_pos",start_pos)
        # print("direction",d)
        # print("end_state",end_state)
        # print("portal_map",portal_map)
        # print("patch_plan ",patch_plan)
        # print("updated_visited",updated_visited)
    # print("final plan",final_plan)
    return final_plan

    


   


# ****************Functions End****************************

problem_dir=Path(r'problems')
solution_dir=Path(r'Mysolutions')
solution_dir.mkdir(parents=True,exist_ok=True)

for txt_file in sorted(problem_dir.glob('problem_[abcdef]_*.txt')):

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
            
            if Remainig_Items:
                write_solution(txt_file,solution_dir,Remainig_Items)

            else:
                write_solution(txt_file,solution_dir)
# **********************DEF Solution****************************************

    #    check plan  solution
    else:

        
        ActualTraverse,StartingPossition,STartingDirection,Ports=Parse_map(CleanMap)
        plan=""
        if STartingDirection is not None:
            plan = compute_traversal_plan(ActualTraverse, StartingPossition, STartingDirection,Ports)
            # print("wait")
        else:
        #   print("else plan")
        #   plan = compute_traversal_plan(ActualTraverse, StartingPossition, None,Ports)
          plan = compute_traversal_plan(ActualTraverse, StartingPossition, None,Ports)
        #   print(plan)
        #   print(plan)


        




        # print("Plan ",plan)
        parts = txt_file.stem.split('_')
        _, file_type, suffix = parts

        # now file_type is "a" or "b"
        solution_name = f"solution_{file_type}_{suffix}.txt"
        path = solution_dir / solution_name
        path.write_text(plan, encoding='utf-8')
