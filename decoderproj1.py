     
tasks = []
while True:
    print("1. Add a tasks")
    print("2. view the tasks")
    print("3. Exit ")
    choice = input("enter the choice")
    if choice == "1" :
        a = input("enter the tasks ")
        tasks.append(a)
        print("succesfully added ...")
    elif choice ==  "2" :
        
        if len(a) == 0:
            print("no tasks is avaliable")
        else:
            print("Your Tasks")
            for i,  a in enumerate(tasks,start =1):
                print ( f" {i}.{a}")
                    
    elif choice == "3":
        print("EXit point Thank you ")
        
    else :
        print("invalid input ENter valid numner(1-3) ")     
            