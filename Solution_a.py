# X mean wall
# Empty space need to visit
# S is starting point
# face ^ up, >left,  v Down, < Right
# P means portals
# L rotate 90 degree to left
# R rotate 90 degree to Right
# M just move one square in face direction
from pathlib import Path
import copy

problem_dir=Path(r'assignment/problems')
solution_dir=Path(r'uw64eqyr-1/solutions')
solution_dir.mkdir(parents=True,exist_ok=True)

for txt_file in sorted(problem_dir.glob('problem_a_*.txt')):

    with txt_file.open('r',encoding='utf-8') as f:
        lines=f.readlines()

    lines=[line.rstrip('\n') for line in lines]

    CleanMap=lines[1:]
    Plan=[CleanMap.pop(0)]
    ActualTraverse=[]
    StartingPossition=None
    STartingDirection=None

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

    RIGHT_TURN = {'^': '>', '>': 'v', 'v': '<', '<': '^'}
    LEFT_TURN  = {'^': '<', '<': 'v', 'v': '>', '>': '^'}

    Mover={
        'v':(1,0),
        '^':(-1,0),
        '<':(0,-1),
        '>':(0,1),
    }
    MapCopy=copy.deepcopy(ActualTraverse)
    row,col=StartingPossition
    NewPossition=None
    current_position=StartingPossition
    map=Plan[0]
    Visited=[]
    Visited.append(current_position)
    # print("Map Plan is: ",map)
    # print("Initial Possition: ",StartingPossition)
    # print("\n ******* MAP starting******* \n")
    for i,ch in enumerate(map):
        if(ch=='L'):
            STartingDirection = LEFT_TURN[STartingDirection]
            R=C=None

        elif(ch=='R'):
            STartingDirection = RIGHT_TURN[STartingDirection]
            R=C=None
        elif(ch=='M'):
            R,C=Mover[STartingDirection]
            NewPossition=(row+R,col+C)
            if( NewPossition in ActualTraverse):
                row,col=NewPossition
                StartingPossition=NewPossition
                Visited.append(NewPossition)

            R=C=None


    Remainig_Items=list(set(ActualTraverse)^set(Visited))


    if not Remainig_Items:
        result="Good Plan\n"
    else:
        result="Bad Plan\n"+"\n".join(str(x) for x in Remainig_Items)

   
    # print("Actual Map: ",ActualTraverse)
    # print("visited : ",Visited)
    # print("Remaining Items : ",Remainig_Items)


    suffix=txt_file.stem.split('_')[-1]
    solution_name=f"solution_a_{suffix}.txt"
    path=solution_dir/solution_name
    path.write_text(result,encoding='utf-8')
    # break