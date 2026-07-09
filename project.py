 # Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
import re
from datetime import datetime

################## User class ##############
class User:
    def __init__(self, fname, lname, email, password, confirm_password, mobile_phone):
        self.fname = fname
        self.lname = lname
        self.email = email
        self.password = password
        self.confirm_password = confirm_password
        self.mobile_phone = mobile_phone
        
    def validateEmail(self):
        while not re.match(r"[^@]+@[^@]+\\.[^@]+", self.email):
            self.email = input("email is not valid please enter your email: ")
            
    def validatePassword(self):
        while (self.password != self.confirm_password):
            self.confirm_password = input("password is not valid enter the confirmed password again: ")
            
    def validatePhone(self):
        while not re.match(r"^01[0125][0-9]\{8\}$", self.mobile_phone):
            self.mobile_phone = input("phone is not valid please enter a valid phone number: ")
            
    def login(self):
        email = input("enter your email: ")
        password = input("enter your password: ")
        
        if email != self.email and password != self.password:
            print("email or password not correct")
        
        else:
            print(f"welcome \{self.fname\} \{self.lname\}")
        

####################### Project class ######################
class Project:
    def __init__(self, title, details, total_target, start_time, end_time):
        self.title = title
        self.details = details
        self.total_target = total_target
        self.start_time = start_time
        self.end_time = end_time
    
    def __str__(self):
        return f"\{self.title\} - Details:\{self.details\} - Total target: \{self.total_target\} - start time: \{self.start_time\} - end time: \{self.end_time\}"
        
    def validateDate(self):
        valid = False
            
        while not valid:
            try:
                valid = bool(datetime.strptime(self.start_time, "%d-%m-%Y"))
            except ValueError:
                valid = False
            if not valid:
                self.start_time = input("start time is not valid please enter another one: ")
            
        valid2 = False
            
        while not valid2:
            try:
                valid2 = bool(datetime.strptime(self.end_time, "%d-%m-%Y"))
            except ValueError:
                valid2 = False
            if not valid2:
                self.start_time = input("start time is not valid please enter another one: ")
            
######################### register function #################

def register():
    fname = input("enter your first name: ")
    lname = input("enter your last name: ")
    email = input("enter your email: ")
    password = input("enter a password: ")
    confirm_password = input("confirm the password: ")
    phone = input("enter your mobile phone: ")

    global user1
    user1 = User(fname, lname, email, password, confirm_password, phone)
    user1.validateEmail()
    user1.validatePassword()
    user1.validatePhone()
    
######################### enter new product function #################

def createProject(projectList):
    title = input("enter product title: ")
    details = input("enter product details: ")
    total_target = input("enter product total target: ")
    start_time = input("enter start time with format (01-02-2024): ")
    end_time = input("enter the end time with format (01-02-2024): ")

    proj = Project(title, details, total_target, start_time, end_time)
    proj.validateDate()
    
    projectList.append(proj)
    
    print("project added successfully")
    
def viewAllProjects(projectList):
    for pro in projectList:
        print(pro)
    
    

######################### start program ######################

print("Welcome to Crowd-Funding console app")
print("------Registration--------")
register()
print("------Registration finished successfully--------")

print("-------Login----------")
user1.login()

choise = 1000
projectList = []
while choise != "0":
    print("to Add Project chose 1")
    print("to view all Projects chose 2")
    print("to edit Project chose 3")
    print("to remove Project chose 4")
    print("to search Project chose 5")
    print("to exist chose 0")
    
    choise = input("your choise is: ")
    
    match choise:
        case "1":
            createProject(projectList)
        case "2":
            viewAllProjects(projectList)
        case "3":
            editProject()
        case "4":
            project_title = input("the project title you want to delete: ")
            index = next((i for i, item in enumerate(projectList) if item.title == project_title), -1)
            del projectList[index]
            print("the project deleted successfully")
        case "5":
            project_title = input("the project title you want to search with: ")
            index = next((i for i, item in enumerate(projectList) if item.title == project_title), -1)
            print(projectList[index])
        }
