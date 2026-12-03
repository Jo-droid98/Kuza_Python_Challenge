students = ["Alice", "Brian", "Chloe", "David", "Eve"]
scores = [72, 45, 88, 31, 95, 60, 40, 78, 55, 20, 66, 49]

# 1. Print first and last student
print("First:", students[0])
print("Last :", students[-1])

#add Fatima at the end
students.append("Fatima")
students.insert(2,"Omar")
print("Updated students:", students)

students.sort()
print("Sorted students:", students)

#list of those who have a 50 and above
passing= [s for s in scores if s >= 50]
print(" Passing scores:", passing)

average= sum(scores) /len(scores)
print("Average score:", average)

#grade list if its a pass or fail
grades= ["Pass" if s>= 50 else "Fail" for s in scores]
print("Grades:", grades)
