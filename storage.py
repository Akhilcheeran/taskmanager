import json
from pathlib import Path 

file_path = Path('tasks.json')

def load_tasks():
    if not file_path.exists():
        return{}
    with file_path.open('r',encoding ='utf-8') as f :
     return json.load(f)
    
def save_tasks(tasks):
    with file_path.open('w',encoding = 'utf-8') as f :
        json.dump(tasks,f , indent= 2)


