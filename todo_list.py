import json
class Task:
    @staticmethod
    def task_list():
        tasks=[]
        while True:
            task=input("enter the task(q to quit): ")
            if task.lower()=="q":
                break
            tasks.append(task)
        return tasks

task_data=Task.task_list()
with open("task_file.json","w") as file:
    json.dump(task_data,file,indent=4)
print("file saved successfully")
    
