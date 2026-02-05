# list-ordered,mutable,duplicates,[]

# 1:traversing a list
# a=[1,2,3,4,5,67,12,0]
# for i in range(len(a)):
#     print(a[i])
# 2:traverse directly on values
# for i in a:
#     print(i)

# list methods
# l=[0,3,4,1,5,6]
# l.append(7)
# print(l)
# l.insert(1,2)
# print(l)
# l.extend([8,9])
# print(l)
# l.remove(2)
# print(l) # remove first occurence of element
# l.pop()
# print(l)
# print(l.index(1))
# print(l.count(3))
# l.sort()
# print(l)
# l.reverse()
# print(l)
# l2=l.copy()
# print(l2)
# l.clear()
# print(l)

# mutable
# l=[1,2,3,4,5]
# l[2]=20
# print(l)

# print positive and negative num in a list
# l=[-12,23,-34,45,68,-46,-89]
# print("positive num are:")
# for i in l:
#     if(i>=0):
#         print( i)
# print("negative num are:")
# for i in l:
#     if(i<0):
#         print(i)

# mean of a list
# l=[12,435,67,89,23,25,69]
# sum=0
# for i in l:
#     sum+=i
# print(sum/len(l))

# greatest num in list and print its index too
# l=[12,435,67,89,23,25,69]
# greatest=l[0]
# index=0
# for i in range(len(l)):
#     if(l[i]>greatest):
#         greatest=l[i]
#         index=i
# print(f"ur largest num is {greatest} at index {index}")

# second greatest element
# l=[12,435,67,89,23,25,69]
# largest=l[0]
# sec_largest=l[0]
# for i in l:
#     if(i>largest):
#         sec_largest=largest
#         largest=i
#     elif(i>sec_largest):
#         sec_largest=i
# print(largest,sec_largest)

# check if list is sorted or not
# l=[12,435,67,89,23,25,69]
# for i in range(len(l)-1):
#     if(l[i]<l[i-1]):
#         continue
#     else:
#         print("ur list is not sorted")
#         break
# else:
#     print("ur list is sorted")



# tuple-immutable,ordered,duplicate allowed ()

# a=(1,2,3,4,5)
# print(type(a)) #<class 'tuple'>

# immutable
# a=(1,2,3,4,5)
# a[0]=10
# print(a)  error occur

# duplicacy allowed and heterogeneous
# a=(1,2,2,3,4,5,5,6,"hello",34,print())

# can be access through index values
# a=(1,2,3,4)
# print(a[0])

# can be accessed through thus also
# a=(1,2,3,4,5)
# for i in a:
#     print(i)

# methods only two types
# to find index
# a=(1,2,3,4,5,5)
# index=a.index(5)
# print(index)
# count=a.count(5)
# print(count)

# tuples unpacking
# a,b,c,d=(1,2,3,5)
# print(a)
# print(b)
# print(c)
# print(d)

# a=(1)
# print(type(a))  #<class 'int'>
# a=(1,)
# print(type(a)) #<class 'tuple'>



# set-mutable,unordered,duplicates not allowed {}

# a={1,2,3,4,5,5}  #duplicates not allowed and mutable and are unordered
# print(s)
# unordered can't access them through index values

# methods
# s={1,2,3,4}
# s.add(5)
# print(s)
# s.remove(2) #raises an error if not found
# print(s)
# s.discard(5) #not raises an error
# print(s)
# s.pop()
# print(s)
# s.clear()
# print(s)

# a={1,2,3,4,5}
# b={4,5,6,7,8}
# union_set=a.union(b)  # or we use this (a|b)
# print(union_set)
# intersection_set=a.intersection(b) # oe we use (a & b)
# print(intersection_set)
# diff_set=a.difference(b) # can be use (a-b)
# print(diff_set)
# symmetric_diff=a.symmetric_difference(b) # we use (a^b)
# print(symmetric_diff)



# dictionary-mutable,duplicates,ordered {}

# d={1:"hello",2:"sonali"}
# print(type(d))

# can be accessed
# d={1:"hello",2:"sonali"}
# print(d[1])
 
# d={1:100,2:200,3:300,4:400}
# d[1]=1000 #updating
# d[5]=500 #creating
# del d[3] #deleting
# print(d)

# can be traverse
# d={1:100,2:200,3:300,4:400}
# for i in d:
#     print(d[i]) #values printed
#     print(i) #keys printed

# help(dict)

# shallow copy
# d={1:100,2:200,3:300,4:400}
# d2=d.copy()
# d2[1]=1000
# print(d)
# print(d2)


# d={1:100,2:200,3:300,4:400}
# d2=d.get(2)
# print(d2) #200
# print(d.items())
# print(d.keys())  some more methods through help(dict)

# write a pyhton script to merge two python dictionaries
# d1={1:100,2:200,3:300,4:400}
# d2={5:500,6:600,7:700}
# for i in d2:
#     d1[i]=d2[i]
# print(d1)

# wap to sum all the values of dict
# d={1:100,2:200,3:300,4:400}
# sum=0
# for i in d:
#     sum+=d[i]
# print(sum)

# count the frq of each element in a list
# l=[1,2,2,3,3,3,4,4,4,4,5,5]
# d={}
# for i in l:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)

# wap to combine two dict by adding values for common keys
# d1={1:100,2:200,3:300,4:400}
# d2={4:500,6:600,7:700}
# for i in d2:
#     if i in d1.keys():
#         d1[i]+=d2[i] 
#     else:
#         d1[i]=d2[i]
# print(d1)























        




    




