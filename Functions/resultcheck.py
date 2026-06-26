def result(marks):
    if 90<= marks <= 100:
        return "Student has grade 'A'"
    elif 75<marks<=89:
        return "Student has grade 'B'"
    elif 50<marks<=74:
        return "Student has grade 'C'"
    elif 35<=marks<=49:
        return "Student has grade 'D'"
    else:
        return "Student is failed"

def validate(marks):
    while marks < 0 or marks >100:
        print("Invalid marks. Please enter marks between 0 and 100.")
        marks = int(input("Enter the marks: "))
    return marks

phy = int(input("Enter the marks of physics: "))
validate(phy)
chem = int(input("Enter the marks of chemistry: "))
validate(chem)
bio = int(input("Enter the marks of biology: "))
validate(bio)
maths= int(input("Enter the marks of mathematics: "))
validate(maths)
percentage = ((phy + chem + bio + maths) / 400) * 100
print("Percentage: " + str(percentage))
print("Overall grade: " + result(percentage))
print("Physics grade: " + result(phy))
print("Chemistry grade: " + result(chem))
print("Biology grade: " + result(bio))
print("Mathematics grade: " + result(maths))