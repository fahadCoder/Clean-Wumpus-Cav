# X mean wall
# Empty space need to visit
# S is starting point
# face ^ up, >left,  v Down, < Right
# P means portals
# L rotate 90 degree to left
# R rotate 90 degree to Right
# M just move one square in face direction



with open('assignment\problems\problem_a_01.txt','r',encoding='utf-8') as f:
    lines=f.readlines()

# print(lines)
lines=[line.rstrip('\n') for line in lines]

# print("After",lines)

CleanMap=lines[1:]

# print("\n After removing 1st line\n",lines)

Plan=[CleanMap.pop(0)]

# Plan=[Plan]
print("plan is : \n",Plan)

print("map is :")
for item in CleanMap:
    print(item)

ActualTraverse=[]
StartingPossition=None
STartingDirection=None

for i, row in enumerate(CleanMap):
    for j, ch in enumerate(row):
        # print(f"CleanMap[{i}][{j}]='{ch}'")
        if(ch==" "):
            ActualTraverse.append((i,j))

        # elif ch in ('S','>','<','V','v','^'):
        #     StartingPossition=(i,j)

        elif ch in ('S'):
            StartingPossition=(i,j)

        elif ch in ('>'):
            StartingPossition=(i,j)
            STartingDirection='>'

        elif ch in ('^'):
            StartingPossition=(i,j)
            STartingDirection='^'

        elif ch in ('<'):
            StartingPossition=(i,j)
            STartingDirection='<'

        elif ch in ('v','V'):
            StartingPossition=(i,j)
            STartingDirection='v'
            


        
        
print("Starting possition : ",StartingPossition)
print("Starting Direction : ",STartingDirection)

print("\n Actual Traverse: ",ActualTraverse)

RIGHT_TURN = {'^': '>', '>': 'v', 'v': '<', '<': '^'}
LEFT_TURN  = {'^': '<', '<': 'v', 'v': '>', '>': '^'}

Mover={
    'v':(1,0),
    '^':(-1,0),
    '<':(0,-1),
    '>':(0,1),
}
row,col=StartingPossition
# NewDirection=None
print("\n plan is  ",Plan)
NewPossition=None
current_position=StartingPossition
map=Plan[0]
for i,ch in enumerate(map):
    print("\n Enter in loop and ",ch)
    print("\n Starting Direction is :",STartingDirection)
    if(ch=='L'):
        STartingDirection = LEFT_TURN[STartingDirection]
        R,C=Mover[STartingDirection]

        print("R and C is : ",R,C)
        print("Row and Column is : ",row,col)
        NewPossition=(row+R,col+C)
        print("Next Move is :",NewPossition)
        print("Actual Traverse is :",ActualTraverse)
        if( NewPossition in ActualTraverse):
            row,col=NewPossition
            # StartingPossition=(row+R,col+C)
            StartingPossition=NewPossition
            print("\n traverse is :",StartingPossition)
            ActualTraverse.remove(NewPossition)
        R=C=None

    elif(ch=='R'):
        STartingDirection = RIGHT_TURN[STartingDirection]
        R,C=Mover[STartingDirection]
        print("R and C is : ",R,C)
        print("Row and Column is : ",row,col)

        NewPossition=(row+R,col+C)
        print("Next Move is :",NewPossition)
        print("Actual Traverse is :",ActualTraverse)
        if( NewPossition in ActualTraverse):
            row,col=NewPossition
            # R,C=Mover[STartingDirection]
            # StartingPossition=(row+R,col+C)
            StartingPossition=NewPossition
            print("\n traverse is :",StartingPossition)
            ActualTraverse.remove(NewPossition)

        R=C=None
    elif(ch=='M'):
        R,C=Mover[STartingDirection]
        print("R and C is : ",R,C)
        print("Row and Column is : ",row,col)
        NewPossition=(row+R,col+C)
        print("Next Move is :",NewPossition)
        print("Actual Traverse is :",ActualTraverse)
        if( NewPossition in ActualTraverse):
            row,col=NewPossition
            # StartingPossition=(row+R,col+C)
            StartingPossition=NewPossition
            print("\n traverse is :",StartingPossition)
            ActualTraverse.remove(NewPossition)

        R=C=None

# print("\n Remaining map",ActualTraverse)
if not ActualTraverse:
    print("Good Plan")
else:
    print("Bad Plan")
    print(ActualTraverse)
# R,C=Mover[STartingDirection]
# StartingPossition=(row+R,col+C)


        

   

            


