def mum(num1,num2,op):
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        return num1 / num2
    else:
        return "invalide"
a = int(input("enter a number:"))
b = int(input("enter another number:"))
c = input("enter a operator:")
result = mum(a,b,c)
print("your answer is " + str(result))

