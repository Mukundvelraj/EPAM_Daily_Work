CREATE TABLE Employee ( 
    Name VARCHAR(100), 
    Salary INT, 
    Location VARCHAR(100) 
); 
 
INSERT INTO Employee (Name, Salary, Location) 
VALUES  ('Mukund', 25000, 'CBE'), 
('Rajesh', 30000, 'Chennai'), 
('Ram', 45000, 'Kerala'); 

"""Write a query to display all columns from the table employees""" 
Select * from Employee 
 
"""Write a query to fetch employee_name and salary from the employees table."""

Select Name,Salary from Employee 

"""#Retrieve all employees who work in the IT department. 
#Adding the Column Department""" 
 
Alter table Employee add  
Department varchar(100) 

"""#Assigining the department to each person in the table """ 
Update Employee  
Set Department = 'IT' where Name in ('Mukund','Ram') 
Update Employee  
Set Department = 'CSE' where Name = 'Rajesh' 
 
"""# Retrieve all employees who work in the IT department """
Select Name, Department from Employee 
Where Department = 'IT' 
 
"""Write a query to find the total number of employees in the company. """
Select Count(Name) as Employee_Count from Employee 

"""Write a query to sort all employees in ascending order of their salary """
 
Select Name,Salary from Employee 
order by Salary asc 
 
"""Find all employees whose salary is greater than 25,000. """
 
Select Name,Salary from Employee 
Where Salary > 25000 
Order by Salary desc 
 
"""Fetch all employees whose name starts with the letter 'A'. """

Select Name from Employee 
WHERE Name LIKE 'R%'; 