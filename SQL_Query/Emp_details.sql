CREATE TABLE Employee ( 
    Name VARCHAR(100), 
    Salary INT, 
    Location VARCHAR(100) 
); 
 
INSERT INTO Employee (Name, Salary, Location) 
VALUES  ('Mukund', 25000, 'CBE'), 
('Rajesh', 30000, 'Chennai'), 
('Ram', 45000, 'Kerala'); 

"""Selecting the Max salary, Setting the condition as Salary less than Max(salary)  
So it show the 2nd highest salary"""

Select Max(Salary), Name,Department 
from Employee 
where Salary < (Select Max(Salary) from Employee)

"""Find the average salary of employees in each department. """
 
Select  Name,Department,Avg(Salary) as EMP_AVG_SAL 
from Employee 
Group by Departmen

"""Retrieve employees whose salary is greater than the average salary of their department."""
 
Select e.Name,e.Salary,e.Department 
from Employee e 
Where Salary > (Select Avg(Salary)  
				from Employee 
				where Department = e.Department); 



