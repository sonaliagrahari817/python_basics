# p=open('fileHandling.py')
# print(p.read())


# project

from pathlib import Path
import os

def readfileandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i,items in enumerate(items):
       print(f"{i+1} : {items} ") 


def createfile():
  try:
    readfileandfolder()
    name=input("please tell your file name:")
    p=Path(name)
    if not p.exists() :
        with open(p,"w") as fs:
            data=input("what u want to write in this file:")
            fs.write(data)
        print(F"FILE CREATED SUCCESSFULLY")
    else:
      print("this file already exist") 
  except Exception as err:
     print(f"an error occured as {err}")

def readfile():
   try:  
     readfileandfolder()
     name=input("which file u want to read :")
     p=Path(name)
     if p.exists() and p.is_file():
        with open(p,'r') as fs:
           data=fs.read()
           print(data)
        print("readed successfully")  
     else:
        print("the file doesnot exist")
   except Exception as err:
      print(f"an error occured as {err}")

def updatefile():
   try:
      readfileandfolder()
      name=input("tell which file u want to update:")
      p=Path(name)
      if p.exists() and p.is_file():
         print("press 1 for changing the name of ur file:-")
         print("press 2 for overwriting the data of ur file:-")
         print("press 3 for appending some content in ur file:-")
      

         res= int(input("tell ur response:-"))
      if res==1:
         name2=input("tell ur new file name:-")
         p2=Path(name2)
         p.rename(p2)
      if res==2:
         with open(p,'w') as fs:
            data=input("tell what u want to write this to overwrite the data:-")
            fs.write(data)
      if res==3:
         with open(p,'a') as fs:
            data=input("tell what u want to append:-")
            fs.write(""+data)

   except Exception as err:
        print(f"an error occured as {err}")

def deletefile():
   try:
      readfileandfolder()
      name=input("tell which file u want to delete:")
      p=Path(name)
      if p.exists() and p.is_file():
         os.remove(name)
         print("file removes successfully")
      else:
         print("no such file exist")
   except Exception as err:
        print(f"an error occured as {err}")
    
         
          




print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion a file")
check=int(input("please tell ur response:"))
if check==1:
    createfile()
if check==2:
   readfile()
if check==3:
   updatefile()
if check==4:
   deletefile()
