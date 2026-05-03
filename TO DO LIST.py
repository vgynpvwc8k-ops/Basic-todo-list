
import json

from datetime import datetime

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            tasks=json.load(file)
            return tasks
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

tasks= load_tasks()

def getIntInput(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None

def findTaskByID(tasks, taskID):
    for task in tasks:
        if task["id"] == taskID:
            return task
    return None
        
def getOptionalInput(prompt):
    value = input(prompt).strip()
    return value if value else None

def ValiDate(date_str):
    try:
        datetime.strptime(date_str, "%m/%d/%y")
        return True
    except ValueError:
        return False

def parseDate(date_str):
    try:
        return datetime.strptime(date_str, "%m/%d/%y")
    except ValueError:
        return datetime.max


def editTask(tasks):
   
    listTasks(tasks)
    
    editID = getIntInput("Which ID to edit? ")
    if editID is None:
        print("id not found")
        return
   
    task = findTaskByID(tasks, editID)
    
    if not task:
        print("Task not found")
        return
    while True:
        print(" Which field to edit? ")
        print("\n 1: Subject")
        print(" 2: Description")
        print(" 3: Due Date ")
        print("4: Exit edit mode ")
                
        editType=getIntInput("\n Single number input  ")
                
        if editType is None:
            print("invalid input")
            continue
                
        if editType == 1:
            print("Current subject", task["subject"])
            editSubject =getOptionalInput("Enter new subject (enter to keep) ")
            if editSubject:
                task["subject"]= editSubject
            
        elif editType == 2:
            print("Current description", task["description"])
            editDescription =getOptionalInput("Enter new Description (enter to keep)")
            if editDescription:
                task["description"]= editDescription
            
        elif editType == 3:
            print("Current date", task["date"])
            editDate=getOptionalInput("Enter new Due Date (enter to keep) ")
            
            if editDate:
                if ValiDate(editDate):
                    task["date"] = editDate
                else:
                    print("incorrect date format")
                    
        elif editType ==4:
            print("exiting edit")
            return
            
        else:
            print("invalid option")     
                    
    
def saveTasks(tasks):
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks,file,indent=4)
    except PermissionError:
        print("permission error")    
        return
            
def getTaskID(tasks):
    if not tasks:
        return 1
    maxID = 0
    for task in tasks:
        if task["id"]>maxID:
            maxID = task["id"]
    return maxID + 1

def deleteTask(tasks):
    listTasks(tasks)
    deleteID = getIntInput(" ID of task to be deleted ")
    if deleteID is None:
        print("id not found")
        return
    deleteconfirm = input(" confirm y/n ").strip()
    if deleteconfirm == "y":
        new_tasks = []
        deletefound = False
        for task in tasks:
            if task["id"] != deleteID:
                new_tasks.append(task)
            else:
                deletefound = True
        if deletefound: 
            print(" task deleted successfully ")
            return new_tasks
        else:
            print(" task not found ")
            return tasks
    else: 
        print("ok")
        return tasks

def addTask(tasks):
    print(" ")
    subject=input(" Enter Subject ").strip()
    description=input(" What is the task? ").strip()
    due_date=input(" Enter Due Date (MM/DD/YY) ").strip()
   
    if not ValiDate(due_date):
        print("MM/DD/YY only")
        return
    if subject=="":
        print(" Subject cannot be empty")
        return
    if description=="":
        print(" Description cannot be empty")
        return
    task={
        "id": getTaskID(tasks),
        "subject":subject,
        "description":description,
        "date": due_date,
        "completed": False
    }
    tasks.append(task)
    print(" ")
    print("   Task added to list")
    print(" ")
    
def listTasks(tasks):
    
    if not tasks:
        print("all done twin")
        return
    
    tasks.sort(key=lambda t: (
        t["completed"],
        parseDate(t.get("date","")
    )))
    print("\n ======== ALL TASKS ========")
    
    for (task) in (tasks):
        status = "✅" if task["completed"] else "❌"
        print(" ")
        print("-----------------------------")
        print("ID: ", task["id"])
        print("Subject: ", task["subject"])
        print("Description: ", task["description"])
        print("Due Date: ", task["date"])
        print("Completed: ", status)
        print("-----------------------------")
        print(" ")
        
def completeTask(tasks):
        listTasks(tasks)
        
        completeID = getIntInput(" which ID to complete? ")
        if completeID is None:
            print("id not found")
            return
            
        editFound = False
            
        for task in tasks:
            if task["id"] == completeID:
                task["completed"] = not task["completed"]
                print(" task completed ")
                editFound = True
        if not editFound:
            print("task not found")
        
    

while True:
    print ("choose your option")
    print(" ")
    print ("   option 1, add task")
    print(" ")
    print ("   option 2, delete task")
    print(" ")
    print ("   option 3, list tasks")
    print(" ")
    print ("   option 4, complete tasks")
    print(" ")
    print ("   option 5, edit tasks")
    print(" ")
    print ("   option 6, close program")
    print(" ")
    
    
    choice= (input("enter your input, single number ")).strip()
    if(choice=="1"):
        addTask(tasks)
        saveTasks(tasks)
        
    elif(choice=="2"):
        tasks = deleteTask(tasks)
        saveTasks(tasks)
        
    elif(choice=="3"):
        listTasks(tasks)
        
    elif(choice=="4"):
        completeTask(tasks)
        saveTasks(tasks)
        
    elif(choice=="5"):
        editTask(tasks)
        saveTasks(tasks)
        
    elif(choice=="6"):
        print("bye twin")
        saveTasks(tasks)
        break
     

