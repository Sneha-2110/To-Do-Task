todo_list = []
Status = ""
def add_task():
    task = input("enter the task: ")
    todo_list.append({"Task": task, "Status": "pending"})
    print("New Task Added Successfully")

def view_task():
    print("Your to do list ")
    if len(todo_list) == 0:
        print("No pending task")
    else:
        for index , task in enumerate(todo_list, start = 1):
            print(f"index: {index} {task}")

def remove_task():
    if len(todo_list) == 0:
        print("No Tasks is added")
    else:
        try:
            search = int(input("Enter the Task Nmber That You Want to Remove: "))-1
            if 0<= search <len(todo_list):
                remove_task = todo_list.pop(search)
                print(f"Remove task : {remove_task}")
              
            else:  
                print("invalid task number")
        except ValueError:
            print("Please Enter a Valid Task Number")


def  mark_done():
        if len(todo_list) == 0:
                print("List is Empty")
        else:
                try:
                    search = int(input("Enter the Task Number That You Want to Mark As Done: "))-1
                    if 0 <= search <len(todo_list):
                        todo_list[search]['Status'] ="Done"
                        print(f"Task todo list has been marked as done")
                    
                    else:
                        print("invalid task number")
                except ValueError:
                    print("Please Enter a Valid Task Number")

def menu():
    while True:
        print("*****Main Menu*****")
        print("1. Add a New Task")
        print("2. Veiw All Task")
        print("3. Remove The Task")
        print("4. Mark a Task as Compeleted")
        print("5.Exist")

        choice = input("Enter Your Choice = ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Exiting the application")
        else:
            print("invalid type")

menu() 
