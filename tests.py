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

#fibonacci series
a,b=0,1
n=int(input("enter the number of terms:"))
for i in range(n):
    print(a,end= " ")
    a,b=b,a+b

#polindrome
n=int(input("enter a number:"))


n=int(input("enter a number :"))
rev=0
temp=n
while n>0:
   digit=n%10
   rev=rev*10+digit
   n=n//10
if rev==temp:
     print("is a polindrome")
else:
    print("not a polindrome number")

#polindrome
text=input("enter a string: ")
if text==text[::-1]:
    print("is a polindrome")
else:
    print("not a polindrome string")
