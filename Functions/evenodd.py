def number(a):
    if a%2==0:
        return "Number is Even"
    else:
        return "Number is Odd"

a=int(input("Enter the number: "))
print (number(a))