# number guessing game
import random
num=random.randint(1,10)
tries=0
while(True):
   guess=int(input("guess your num:"))
   if(num==guess):
      tries+=1
      print(f"u guessed the num ryt in {tries} tries")
      break
   elif(num<guess):
      print("go a little lower")
      tries+=1
   elif(num>guess):
      print("go a little higher ")
      tries+=1
   else:
      tries+=1
      print("u r wrong")