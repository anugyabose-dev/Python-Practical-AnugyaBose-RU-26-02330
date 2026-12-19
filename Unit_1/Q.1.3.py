# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 1
# Question: 1.3

n = int(input("Enter number of students: "))

# nested tuple: (roll_no, name, (m1, m2, m3, m4))
students = ()
for i in range(n):
    roll = int(input("Enter roll no: "))
    name = input("Enter name: ")
    marks = ()
    for j in range(4):
        m = int(input("Enter marks of subject " + str(j + 1) + ": "))
        marks = marks + (m,)
    students = students + ((roll, name, marks),)

sub1 = 0
sub2 = 0
sub3 = 0
sub4 = 0
passed_all = 0
ranking = []

print("\nRoll\tName\tTotal\tPercentage\tGrade")
for roll, name, marks in students:
    m1, m2, m3, m4 = marks      # unpacking
    total = m1 + m2 + m3 + m4
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    print(roll, "\t", name, "\t", total, "\t", round(percentage, 2), "\t\t", grade)

    ranking.append((percentage, name))
    sub1 = sub1 + m1
    sub2 = sub2 + m2
    sub3 = sub3 + m3
    sub4 = sub4 + m4

    if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40:
        passed_all = passed_all + 1

ranking.sort(reverse=True)

print("\nClass topper:", ranking[0][1], "with", round(ranking[0][0], 2), "%")
print("Lowest scorer:", ranking[n - 1][1], "with", round(ranking[n - 1][0], 2), "%")

print("\nSubject-wise averages")
print("Subject 1:", sub1 / n)
print("Subject 2:", sub2 / n)
print("Subject 3:", sub3 / n)
print("Subject 4:", sub4 / n)

print("\nStudents passing all subjects:", passed_all)

names = []
for p, nm in ranking:
    names.append(nm)
print("Ranked names:", tuple(names))