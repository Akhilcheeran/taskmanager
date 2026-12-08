from storage import load_tasks, save_tasks 

from task_manager import (
    add_tasks,
    display_tasks,
    mark_task,
    del_task,
    task_stastics 
)

tasks =load_tasks()
print('welcome to task manager ')

while True:

    com = input("""
    What do you want to do today?

    1) Add new task
    2) Display tasks
    3) Mark task as completed
    4) Delete a task
    5) Exit
    6) Task statistics

    Choose an option: 
    """)

    if com =='1' :
        new_task = input('whats your new task').strip()
        add_tasks(tasks,new_task)
        save_tasks(tasks)
    elif com == '2' :
        display_tasks(tasks)
    elif com == '3':
        mtask = input ('what task do u want to complete ').strip()
        mark_task(tasks,mtask)
        save_tasks(tasks)
    elif com == '4':
        dtask =input('what task do u want to delete ').strip()
        del_task(tasks,dtask)
    elif com == '5':
        break 
    elif com =='6':
        task_stastics(tasks)
    else :
        print('please enter a valid option')

