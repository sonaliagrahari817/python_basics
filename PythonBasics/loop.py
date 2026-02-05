# loop

# for loop
# a=range(1,21,1)
# for i in a:
#     print(i)
# or
# for i in range(1,21,1):
#     print(i)
# or
# for i in range(21): # by default 0 is strting point and 1 is default steps
#     print(i)

# for i in range(20,51):
#     print(i)
# for i in range(16,0,-1):
#     print(i)
# for i in range(-5,-16,-1):
#     print(i)

# lets print a table of 5
# for i in range(5,51,5):
#     print(i)
# by taking user input for multiplication
# n=int(input("which table u want to print:"))
# for i in range(n,(n*10)+1,n):
#     print(i)

# a="sonali"
# for i in range(6):
#     print(a[i])

# a="sonali is the best"
# for i in range(len(a)):
#     print(a[i])

# iterating directly over the strings
# a="sonali is cool"
# for i in a:
#     print(i)

# break
# for i in range(1,21):
#     if(i==15):
#         break
#      print(i)

# continue
# for i in range(1,21):
#     if(i==15):
#       continue
#     print(i)


# for i in range(1,21):
#     if(i==15):
#         print("break is executed")
#         break
#     print(i)
# else:
#     print("break is not executed")

# if break is executed the else ni chlega or agr break ni hua execute then else chlega
# for i in range(1,21):
#     if(i==56):
#         print("break is executed")
#         break
#     print(i)
# else:
#     print("break is not executed")

# n=int(input("enter a number"))
# for i in range(n):
#     print("hello world")

# n=int(input("enter a number"))
# for i in range(1,n+1):
#     print(i)

# n=int(input("enter a number"))
# for i in range(n,0,-1):
#     print(i)

# table print
# n=int(input("enter a number"))
# for i in range(1,11):
#     print(f"{n} * {i}={n*i}")

# n=int(input("enter a number"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(f"your sum is {sum}")


# n=int(input("enter a number"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(f"your fact is {fact}")

# n=int(input("enter a number"))
# even=0
# odd=0
# for i in range(1,n+1):
#     if(i%2==0):
#         even+=i
#     else:
#         odd+=i
# print(f"your even and odd sum are {even},{odd}")

# n=int(input("enter a number"))
# for i in range(1,n+1):
#     if(n%i==0):
#         print(i)

# n=int(input("enter a number"))
# sum=0
# for i in range(1,n):
#     if(n%i==0):
#         sum+=i
# if(sum==n):
#     print("your num is perfect")
# else:
#     print("not a perfect num")

# n=int(input("enter a number"))
# count=0
# for i in range(1,n+1):
#     if(n%i==0):
#         count+=1

# if(count==2):
#     print("your num is prime")
# else:
#     print("ur num is not prime")

# a="sonali"
# for i in range(len(a)-1,-1,-1):
#        print(a[i])

# a="sonali"
# b=""
# for i in range(len(a)-1,-1,-1):
#       b=b+a[i]

# if(b==a):
#       print("your string is palindrome")
# else:
#       print("its not a palindrome")


# a="basjgcb457#$#menfaei"
# char=0
# dig=0
# spchr=0
# for i in a:
#     if i.isdigit():
#         dig+=1
#     elif(i.isalpha()):
#         char+=1
#     else:
#         spchr+=1      

# print(f"your digits are {dig}\n your alphabets are {char} \n your special characters are {spchr}")


# while loop

# a=1
# while(a<=30):
#     print(a)
#     a+=1

# a=int(input("enter a num"))
# while(a>0):
#     print(a%10)
#     a=a//10

# a=int(input("enter a num"))
# rev=0
# while(a>0):
#     rev=rev*10 + a%10
#     a=a//10
# print(rev)

# a=int(input("enter a num"))
# copy=a
# rev=0
# while(a>0):
#     rev=rev*10 + a%10
#     a=a//10
# print(rev)
# if(copy==a):
#     print("palindrome")
# else:
#     print("not a palindrome")






