fc=int(input("Give a number who you want to factorial : "))
for i in range(1,fc+1):
    factorial = 1
for j in range(1,i+1):
   factorial=factorial*j
   print("factorial is ",factorial)
