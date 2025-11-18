"""Design three classes — Person, Employee, and Manager. Person stores personal 
details. Employee adds job-related details. Manager extends Employee by adding team 
and project info.  Implement methods to display hierarchy and role-specific 
responsibilities. """

#Multilevel - Inheritance 

class Person: 
    def __init__(self,name,ph_num,dept): 
        self.name = name 
        self.num = ph_num 
        self.dept = dept 
        print(" ") 
        print(f"Applicant name = {self.name},phone numnber = {self.num}, Department = {self.dept}") 
 
class Employee(Person): 
    def __init__(self,name,ph_num,dept,Role,Job_desc): 
        self.role = Role 
        self.JD = Job_desc 
        super().__init__(name,ph_num,dept) 
        print(" ") 
        print(f"Required Position {self.role} & About role {self.JD}") 
 
class Manager(Employee): 
    def __init__(self,name,ph_num,dept,Role,Job_desc,new_team,project): 
        self.new_team = new_team 
        self.project = project 
        super().__init__(name,ph_num,dept,Role,Job_desc) 
        print(" ") 
        print(f"Manager adds the new new_team {self.new_team} and the project Details {self.project}") 
         
M = Manager("Mukund",5625262,"Software Tester","Software Engineer","2 years of experince for the role","Alpha Team","Databricks & SODA Tools used for the project") 