print('welcome to tasks manager')
tasks= {}
def addnewtask(task):
    tasks[task]='nc'

def display_tasks():
    print(tasks)

def mark_task(task):
    tasks[task]='c'

def delete_tasks(task):
    del tasks[task]

while True:
    com = input("""
    What do you want to do today?

    1) Add new task
    2) Display tasks
    3) Mark task as completed
    4) Delete a task
    5) Exit

    Choose an option: 
    """)

    if com == '1' :
        newt =input('what do u want to add as new tasks')
        addnewtask(newt)
    elif com ==  '2':
        display_tasks()
    elif com == '3':
        ctask = input('whats your completed task')
        mark_task(ctask)
    elif com == '4':
        dtask = input('what the task u want to delete ? ')
        delete_tasks(dtask)
    elif com == '5' :
        break
    else :
        print( 'please select a valid option as number between 1 and 5 ')





