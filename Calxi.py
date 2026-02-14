#CAlculator Program

en1 = int(input("Enter the first number : "))
en2 = int(input("Enter the second number : "))
op = input("Enter the operator: ")

if op == '+':
  print(f"{en1} + {en2} = {en1 + en2}")
elif op == '-':
  print(f"{en1} - {en2} = {en1 - en2}")
elif op == '*':
  print(f"{en1} X {en2} = {en1 * en2}")
elif op == '/':
  print(f"{en1} / {en2} = {en1 / en2}")
elif op == '%':
  print(f"{en1} % {en2} = {en1 % en2}")
else:
  print("Invalid Operator")