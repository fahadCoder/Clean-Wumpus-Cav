
from pathlib import Path
import copy

problem_dir=Path(r'problems')
solution_dir=Path(r'Mysolutions')
solution_dir.mkdir(parents=True,exist_ok=True)

for txt_file in sorted(problem_dir.glob('problem_[ab]_*.txt')):

    with txt_file.open('r',encoding='utf-8') as f:
        lines=f.readlines()

    # print(txt_file.name)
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
            # print("\nENter in L :")
            # print("Direction Before Chnage ",STartingDirection)
            STartingDirection = LEFT_TURN[STartingDirection]
            # print("Direction After Chnage ",STartingDirection)
            # print("possition : ",NewPossition)
            R=C=None

        elif(ch=='R'):
            # print("\nEnter in R")
            # print("Direction Before Chnage ",STartingDirection)
            STartingDirection = RIGHT_TURN[STartingDirection]
            # print("Direction After Chnage ",STartingDirection)
            # print("possition : ",NewPossition)
            R=C=None
        elif(ch=='M'):
            # print("\nEnter in M")
            # print("Direction ",STartingDirection)
            R,C=Mover[STartingDirection]
            # print("R",R)
            # print("C",C)
            # print("Before Update ",NewPossition)
            NewPossition=(row+R,col+C)
            if( NewPossition in ActualTraverse):
                row,col=NewPossition
                # print("row col ",row,col)
                StartingPossition=NewPossition
                Visited.append(NewPossition)
                # print("Possition ",NewPossition)

            elif(NewPossition in Ports):
                
                i=Ports.index(NewPossition)
                # print("Enter in ports")
                # print("port index : ",i)
                # print("port is on :",NewPossition)
                NewPossition=Ports[1-i]
                row,col=NewPossition
                # print("check port value : ",Ports[1-i])
                # print("New posssiton using ports : ",NewPossition)
                # print("\ntotal Ports : ",Ports)
                # print("Actual Traverse :",ActualTraverse)
                # print("visited",Visited)
                # print("remaining visit",list(set(ActualTraverse)^set(Visited)))


            R=C=None


    Remainig_Items=list(set(ActualTraverse)^set(Visited))


   

    if not Remainig_Items:
        result = "GOOD PLAN\n"
    else:
        result = "BAD PLAN\n" + "\n".join(f"{j}, {i}" for i, j in Remainig_Items)

    # suffix = txt_file.stem.split('_')[-1]
    # solution_name = f"solution_b_{suffix}.txt"
    # path = solution_dir / solution_name
    # path.write_text(result, encoding='utf-8')
      # split the stem into ["problem", "a", "01"]
    parts = txt_file.stem.split('_')
    _, file_type, suffix = parts

    # now file_type is "a" or "b"
    solution_name = f"solution_{file_type}_{suffix}.txt"
    path = solution_dir / solution_name
    path.write_text(result, encoding='utf-8')
