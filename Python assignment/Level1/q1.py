#considering creatinng a table of these details
n=int(input("Enter the number of employees: "))
emp_records={}
for i in range(n):
    ename=input("Enter employee name: ")
    eage=int(input("Enter employee age: "))
    esalary=float(input("Enter employee salary: "))
    skills =[]
    nskills=int(input("Enter number of skills: "))
    for j in range(nskills):
        skill=input("Enter skill: ")
        skills.append(skill)    
    emp_records[i] = {"name": ename, "age": eage, "salary": esalary, "skills": skills}

#employee details are stored
for i in emp_records:
    print(f"Employee code {i}:")
    print(f"Name: {emp_records[i]['name']}")
    print(f"Age: {emp_records[i]['age']}")
    print(f"Salary: {round(emp_records[i]['salary']*1.10, 2):.2f}") #10% increment in salary
    print(f"Skills: {', '.join(emp_records[i]['skills'])}")
    print() 

print(f"name   : {type(emp_records[0]['name']).__name__}")
print(f"age    : {type(emp_records[0]['age']).__name__}")
print(f"salary : {type(emp_records[0]['salary']).__name__}")
print(f"skills : {type(emp_records[0]['skills']).__name__}")