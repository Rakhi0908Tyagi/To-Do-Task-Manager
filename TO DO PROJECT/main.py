#This list stores all tasks 
tasks=[]
#This loop keeps showing the menu until user exits
while True:
    #showing the menu options to the user 
    print("Menu\n")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Delete Task")
    print("6. Exit\n")
    # taking input from the user to select an option 
    choice = input("\nEnter your choice: ")

    # FOR ADDING A TASK.
    if choice == "1":
        # asking user to enter a new task and adding it to the list 
        task = input("\nEnter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    # FOR VIEWING ALL THE TASKS.      
    elif choice == "2":
        # if no tasks are present, inform the user 
        if len(tasks) == 0:
            print("\nNo tasks available.")
        else:
            #printing all the tasks with numbers 
            print("\nYour Tasks:")
            for index, task in enumerate(tasks,start=1):
                print(f"\n{index}.{task}")

    # FOR UPDATING A TASK.
    elif choice == "3":
        # when task list is empty, show message
        if len(tasks) == 0:
            print("\nNo tasks available.")
        else:
            #printing all the tasks with numbers
            print("\nYour Tasks:")
            for index, task in enumerate(tasks,start=1):
                print(f"\n{index}.{task}")

            #asking the user which task number to update 
            task_number = int(input("\nEnter task number to update: "))
            if 1 <= task_number <= len(tasks):

                #taking new task name from user 
                new_task = input("\nEnter the updated task: ")

                #replacing old task with new task
                tasks[task_number - 1] = new_task
                print("\nTask updated successfully!")

            else:
                # if user enters a number not their in task list, show message
                print("\nInvalid task number.")

    # FOR MARKING A TASK AS COMPLETED.
    elif choice == "4":
        # if list is empty then there is nothing to show 
        if len(tasks) == 0:
            print("\nNo tasks to mark as completed.")
        else:
            #showing tasks for user to select which task was completed 
            print("\nChoose the task number to mark completed: ")
            for index, task in enumerate(tasks,start=1):
                print(f"\n{index}.{task}")
            
            #asking which task was completed
            task_number = int(input("\nEnter task number: "))
            if 1<= task_number <= len(tasks):

                #updating the selected task by adding "completed"
                tasks[task_number - 1]=tasks[task_number - 1] + "(Completed)"
                print("\nTask marked as completed!")
            else:
                #if user input does not match with the list numbers 
                print("\nInvalid task number.")

    # FOR DELETING A TASK.
    elif choice == "5":
        # checking if user has added any task or not 
        if len(tasks) == 0:
            print("\nNo tasks to delete.")
        else:
            #Showing tasks so user can choose which one to delete 
            print("\nChoose the task number to delete:")
            for index, task in enumerate(tasks,start=1):
                print(f"\n{index}.{task}")

            #taking the task number to delete
            task_number = int(input("\nEnter task number: "))
            if 1 <= task_number <= len(tasks):

                #removing the selected task from list 
                deleted_task = tasks.pop(task_number - 1)
                print(f"\nTask '{deleted_task}'deleted successfully!")
            else:

                # show meassage, when task number not match with the task list 
                print("\nInvalid task number.")

    # EXITING THE PROGRAM
    elif choice == "6":
        print("\nExiting the program...")
        break
    else:
        #If user have choosen a number outside(1-6) for the menu list.
        print("\nInvalid choice. Please try again.")

    