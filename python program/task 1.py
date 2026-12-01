def student_marks():

    math = int(input("enter math marks:"))
    english = int(input("enter english marks:"))
    science = int(input("enter science marks"))

    total = math + english + science

    percentage = (total/300)*100

    print("Total marks:", total)
    print("Percentage:", percentage)

student_marks()
