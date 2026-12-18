n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("Factorial of", n, "is", fact)

a,b=0,1
n=int(input("enter the number of terms: "))
for i in range(n):
    print(a,end="")
    a,b=b,a+b
    