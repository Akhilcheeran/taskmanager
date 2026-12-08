def add_tasks(tasks,task):
    if task in tasks:
        print('task already exisit')
    else :
        tasks[task]='nc'
        print('task added successfully')

def display_tasks(tasks):
    if not tasks:
        print("No tasks available")
        return

    for i, (task, status) in enumerate(tasks.items(), start=1):
        print(f"{i}. {task} - {status}")

def mark_task(tasks,task):
    if task in tasks :
        tasks[task] ='c'
        print('task completed')
    else :
        print ('task not found')

def del_task(tasks,task):
    if task in tasks :
        del tasks[task]
        print('task deleted ')
    else :
        print ('task not found')

def task_stastics(tasks):
    total = len(tasks)
    completed = sum(1 for status in tasks.values()if status =='c')
    pending = total - completed 

    print(f'total tasks {total}')
    print(f'compaleted tasks {completed}')
    print(f'pending tasks {pending}')
