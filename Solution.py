
from pathlib import Path
from typing import List, Tuple, Any, Dict, Sequence, Set


def traverse_map(
    instructions: str,
    start_pos: Tuple[int, int],
    start_dir: Any,
    actual_traverse: Set[Tuple[int, int]],
    ports: Sequence[Tuple[int, int]],
    mover: Dict[Any, Tuple[int, int]],
    left_turn: Dict[Any, Any],
    right_turn: Dict[Any, Any],
) -> List[Tuple[int, int]]:
    
    row, col = start_pos
    direction = start_dir
    visited: List[Tuple[int, int]] = []
    visited.append(start_pos)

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
    



problem_dir=Path(r'problems')
solution_dir=Path(r'Mysolutions')
solution_dir.mkdir(parents=True,exist_ok=True)

for txt_file in sorted(problem_dir.glob('problem_[abc]_*.txt')):

    with txt_file.open('r',encoding='utf-8') as f:
        lines=f.readlines()

    print(txt_file.name)
    lines=[line.rstrip('\n') for line in lines]

    CleanMap=lines[1:]
    Plan=[CleanMap.pop(0)]
    ActualTraverse=[]
    StartingPossition=None
    STartingDirection=None
    Ports=[]

    for i, row in enumerate(CleanMap):
        for j, ch in enumerate(row):
            if(ch==" "):
                ActualTraverse.append((i,j))
                # print("Empty Possition: ",i,j)

            elif ch in ('S','>','<','v','V','^'):
                ActualTraverse.append((i,j))
                StartingPossition=(i,j)
                # print("starting Possition: ",i,j)

                if ch in ('>','<','v','V','^'):
                    STartingDirection=ch
                    # print("starting direction: ",STartingDirection)
                # elif(ch=="S"):
                #     # write later


            elif(ch=="P"):
                Ports.append((i,j))

        
        # print("Ports is :",Ports)

    RIGHT_TURN = {'^': '>', '>': 'v', 'v': '<', '<': '^'}
    LEFT_TURN  = {'^': '<', '<': 'v', 'v': '>', '>': '^'}

    Mover={
        'v':(1,0),
        '^':(-1,0),
        '<':(0,-1),
        '>':(0,1),
    }
    directions = ['<', '>', '^', 'v']
    # MapCopy=copy.deepcopy(ActualTraverse)
    # row,col=StartingPossition
    NewPossition=None
    current_position=StartingPossition
    map=Plan[0]
    Visited=[]
    # Visited.append(current_position)
    # print("Map Plan is: ",map)
    # print("Initial Possition: ",StartingPossition)
    # print("\n ******* MAP starting******* \n")

    # if STartingDirection is empty
    all_cases=[]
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
            # print("COunter : ",counter)
            # print("REmaining items ",Remainig_Items)
            if not Remainig_Items:
                counter+=1
                
            else:
                hold_Remaining_all = list(dict.fromkeys(hold_Remaining_all + Remainig_Items))

                
                
        if counter==4:
            print("COunter : ",counter)
            result = "GOOD PLAN\n"
            parts = txt_file.stem.split('_')
            _, file_type, suffix = parts

            # now file_type is "a" or "b"
            solution_name = f"solution_{file_type}_{suffix}.txt"
            path = solution_dir / solution_name
            path.write_text(result, encoding='utf-8')

        else:

            result = "BAD PLAN\n" + "\n".join(f"{j}, {i}" for i, j in hold_Remaining_all)
            parts = txt_file.stem.split('_')
            _, file_type, suffix = parts

            # now file_type is "a" or "b"
            solution_name = f"solution_{file_type}_{suffix}.txt"
            path = solution_dir / solution_name
            path.write_text(result, encoding='utf-8')




            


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


        write_plan_result(Remainig_Items, txt_file, solution_dir)


        # if not Remainig_Items:
        #     result = "GOOD PLAN\n"
        # else:
        #     result = "BAD PLAN\n" + "\n".join(f"{j}, {i}" for i, j in Remainig_Items)

        
        # parts = txt_file.stem.split('_')
        # _, file_type, suffix = parts

        # # now file_type is "a" or "b"
        # solution_name = f"solution_{file_type}_{suffix}.txt"
        # path = solution_dir / solution_name
        # path.write_text(result, encoding='utf-8')
