def grades(marks):
    grades=[]
    for i in marks:
        try:
            if i>89:
                grade='A'
            elif i>74 and i<90:
                grade='B'
            elif i>49 and i<75:
                grade='C'
            elif i>-1 and i<50:
                grade='F'
            else:
                raise ValueError("Invalid marks")
            grades.append(grade)
        except ValueError as e:
            print(f"Error: {e} for marks {i}")
            break
    return grades

marks=[50,75,90,45,100,-5]
print(grades(marks))