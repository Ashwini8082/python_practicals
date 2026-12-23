#prime number

n=int(input("enter a number:"))
if n<2:
    print("not a prime number")
else:
    for i in range(2,n):
        if n%2==0:
            print("not prime number")
        else:
            print("prime number")

            break
