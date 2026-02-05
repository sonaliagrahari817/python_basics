# a=int(input("tell ur num:"))
# try:
#     print(10/a)
# except ZeroDivisionError:
#     print("sorry u cannot divide by 0")
# print("ok i have done the division")

# or

# a=int(input("tell ur num:"))
# try:
#     print(10/a)
# except Exception as err:
#     print(f"sorry there is an err as {err}")
# print("ok i have done the division")

# a=int(input("tell ur num:"))
# try:
#     print(10/a)
# except  Exception as err:
#     print(f"sorry there is an err as {err}")
# else: #jb execpet ni hoga run tb hoga 
#     print("good there is no error")
# finally:
#     print("i will run no matter what")
# print("ok i have done the division")

age=int(input("enter age:"))
try:
    if age<10 or age>18:
      raise ValueError("ur age is must between 10 and 18")
    else:
      print("welcome to club")
except Exception as err:
   print(f"an error occured as {err}")

print("the club will start soon")