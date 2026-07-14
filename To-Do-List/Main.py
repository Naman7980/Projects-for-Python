def task():
    tasks = []
    print("------Welcome To The To-Do-List App-----")
    total_task = int(input("how many task do you want to add: "))
    
    for i in range(1, total_task+1):
        task_number = input(f"enter task {i} in your list: ")
        tasks.append(task_number)
        
    print(f"Today's tasks are\n{tasks}")    
    
    while True:
        operation = int(input("enter:\n1. add\n2. Update\n3. delete\n4. view\n5. exit: "))
        if (operation == 1):
            add = input("enter task you want to add: ")
            tasks.append(add)
            print(f"your task {add} has been added")
            
        elif (operation == 2):
            update_task = input("enter task you want to update: ")
            if update_task in tasks:
                up = input("enter updated task: ")
                ind = tasks.index(update_task)
                tasks[ind] = up
                print(f"your task {up} has been updated successfully")
                
        elif (operation == 3):
            delete_task = input("enter task you want to delete: ")
            if delete_task in tasks:
                ind = tasks.index(delete_task)
                del tasks[ind]
                print(f"your task {update_task}has been successfully deleted")
        elif (operation == 4):
            print(f"Today's tasks are\n{tasks}") 
            
        elif (operation == 5):
            print("exiting program....")
            break                   

task()         
            
            
            