# Q:1______________________________wap if a number is enter by user is odd or even_____________________

# num=int(input("number is:"))
# if(num % 2==0):
#     print("odd")
# else:
#     print("even")

# Q:2____________________________wap find the gratest of three number enter by user_____________________

# a=int(input("value of a:"))
# b=int(input("value of b:"))
# c=int(input("value of c:"))
# if(a>b and a>c):
#     print("a is gratest value")
# elif(b>c):
#     print("b is greatest value")
# else:
#     print("c is gratest value")


# Q:3_____________________________wap to chek a numer enter by user it is multiple of 7 or not____________

# a=int(input("enter number:"))
# if(a % 7 == 0):
#     print("a is multiple of 7")
# elif(a % 7 != 0):
#     print("a is not multiple of 7")

#_________________________________concept of list_________________________________________________________

# marks=[12,13,14,15,16,17,181,19]
# print(marks[3])

#__________________________________clicing in list________________________________________________________

# marks=[12,13,14,15,16,17,18,19]
# print(marks)
# print(marks[4])
# print(marks[1:4])
# print(marks[-6:-1])

# ___________________________________list methods_________________________________________________________

# 1:_________________________________add one element ayt the end_________________________________________

# list=[1,2,3,4,5]
# list.append(11)
# print(list)

#2:__________________________________sorts in accending order_________________________________________
# list=[1,4,7,2,9,3]
# list.sort()
# print(list)

#3:__________________________________sorts in deciding order__________________________________________

# list=[1,4,7,2,9,3]
# list.sort(reverse=True)
# print(list)

#4:___________________________________reverse list_____________________________________________________
# list=[1,4,7,2,9,3]
# list.reverse()
# print(list)

#5:___________________________________reverse element at index________________________________________
#  
# list=[1,4,7,2,9,3]
# list.insert(2,"crescent")
# print(list)

#6:___________________________________remove first occurance of element________________________________

# list=[1,4,7,2,9,3]
# list.remove(9)
# print(list)

#7:___________________________________remove element at index__________________________________________

# list=[1,4,7,2,9,3]
# list.pop(4)
# print(list)

#____________________________________simple program in list concept____________________________________

# fruits=["apple","banana","orange",]

# print("\nlist of fruits")
# print(fruits)

# #____________ adding items in list

# fruits.append("graps")
# print("\nupdate list")
# print(fruits)

# # ____________show only first index

# print("\nfirst index or first fruit")
# print(fruits[0])

# # _____________counting length of the all list
# print("\nnumber of fruits")
# print(len(fruits))

#______________________________________tuple concept__________________________________________________

# a=(1,2,3) 
# print(a)
# print(a[0:2])
# print(type(a))

# tuple methods

#1:__________________________________return index of first occurance___________________________________

# tup=(1,2,3,4)
# print(tup.index(4))

#2:___________________________________counts total occurrance___________________________________________

# tup=(1,4,2,3,4)
# print(tup.count(4))

#                               Q:1>>> wap to ask the user to enter names of their fav movies and store them in list

# m1=(input("movie one name:"))
# m2=(input("movie two name:"))
# m3=(input("movie three name:"))

# list=[m1,m2,m3]
# print(list)

#                                   :2>>>wap if a list contain a palindrome of element.......use of copy mathod

# list=[1,2,3,4,3,2,1]

# copy_list=list.copy()
# copy_list.reverse()

# if(copy_list==list):
#     print("palindrome")
# else:
#     print("not palindrome")

#                                        Q:3>>>wap to count the number of students with the "A" grade in the following tuple

# tup=("C","D","A","A","B","B","A")
# print(tup.count("A"))

#                                               Q:4>>>WAP to store the values in a list and sort them

# list=["C","D","A","A","B","B","A"]
# list.sort()
# print(list)

#                                                   Dicitonary concepts

# dict={
#     "name":"muhammad Talha",
#      "cgpa": 12.3,
#      "marks":[12,14,81],
# }

# print(dict)
# print(dict["marks"])

#                                                   Dictionary Methods

# 1:>>>                                               return all keys

# student={
#     "name":"muhammad talha",
#     "subject":{
#         "physics":75,
#         "chem":95,
#         "bio":83,
#     }
# }

# print(student.keys())
# # other concept
# print(list(student.keys()))
# print(len(list(student.keys())))

# 2:>>>                                         return alla values

# student={
#     "name":"muhammad talha",
#     "subject":{
#         "physics":75,
#         "chem":95,
#         "bio":83,
#     }
# }

# print(student.values())

# 3:>>>>                        out put in pairs form or in tuple form


# student={
#     "name":"muhammad talha",
#     "subject":{
#         "physics":75,
#         "chem":95,
#         "bio":83,
#     }
# }

# pairs=(list(student.items()))
# print(pairs[0])


# 4:>>>>                            return key according to the value


# student={
#     "name":"muhammad talha",
#     "subject":{
#         "physics":75,
#         "chem":95,
#         "bio":83,
#     }
# }
# # error
#  print(student["name2"])
# # no error->thy give out (none)
# print(student.get("name2"))


# 5:>>>                                insert the specifid item into the dictionary

# student={
#     "name":"muhammad talha",
#     "subject":{
#         "physics":75,
#         "chem":95,
#         "bio":83,
#     }
# }

# student.update({"class":12})
# print(student)

#                                                       concept of sets

# collection={1,2,3,4,3,"talha","khan",1.2,}
# print(collection)

#                                                         Methods in sets

# 1:>                                                     Add and remove eliments

# collection=set()
# collection.add(1)
# collection.add(2)
# collection.add(1)
# collection.add("talha")
# collection.add(1.2)
# collection.add((1,2,3,4,4,5))

# collection.remove("talha")
# print(collection)


# 2:>>>                                       clear the set


# collection=set()
# collection.add(1)
# collection.add(2)
# collection.add(1)
# collection.add("talha")
# collection.add(1.2)
# collection.add((1,2,3,4,4,5))

# collection.clear()
# print(len(collection))

# 3:>>>                                         pop method

# collection={1,2,3,4,3,"talha","khan",1.2,}

# print(collection.pop())
# print(collection.pop())

# 4>>>                                          Union method

# set1={1,2,3,4}
# set2={3,4,5,6}

# print(set1.union(set2))

# 5>>                                        intersection method

# set1={1,2,3,4}
# set2={3,4,5,6}

# print(set1.intersection(set2))                


#                                        loops concept

#                                         while loop

#                                    print numbers 1 to 100

# i=1
# while i<=100:
#     print(i)
#     i+=1

#                                        print numbers 100 to 1
 
# i=100
# while i>=1:
#     print(i)
#     i-=1      

#                                        print the multiplication table of n number
              
# n=1
# while n<=10:
#     print(3*n)
#     n+=1

#                                          print eliment of the following list using looo

# num=[1,12,23,34,45,56,67,78,89,90]
# indx=0
# while indx < len(num):
#     print(num[indx])
#     indx+=1 

#            search for a number x in this tuple using loop

# num=(1,12,23,34,45,56,67,78,89,90,67)

# x=67

# indx=0

# while indx < len(num):
#     if (num[indx]==x):
#         print("found x=",indx)
#     indx += 1

#                                          using break keyword in loop

# num=(1,12,23,34,45,56,67,78,89,90,67)

# x=67

# indx=0

# while indx < len(num):
#     if (num[indx]==x):
#         print("found x=",indx)
#         break
#     indx += 1

#                                         using continue keyword in loop

# i = 1
# while i <= 10:
#     if(1%3 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1 

#_____________________concept of for_______________________________________________________________________ 

#_____________________print the element of the following list using for loop_______________________________

# num=[1,4,2,5,8,2,0,2,5,9,4,32,90,321,78989]

# for elm in num:
#     print(elm)

# else:
#     print("THE END")

#_________________________________CONCEPT OF RANG IN LOOP___________________________________________________

# ________________________________PRINT NUMBER FROM 1 TO 100________________________________________________

# for i in range(1,100):
#     print(i)

# ________________________________print the multiplication number of n number______________________________

# n=int(input("enter number:"))
# for i in range(1,11):
#     print(n*i)

# _______________________________WAP to find the sum of first n number(using for loop)_____________________

# n=6
# sum=0
# for i in range(1,n+1):
#     sum += i
# print("total sum=",sum)

# ____________________________WAP to find the factoryal of first n number (uding while loop)_______________
# n=5
# fact=1
# i=1
# while i<=5:
#     fact*=i
#     i +=1
# print("factoryal=",fact)

# OOP CONCEPT_____________________________________________________________________________________________

# constructor concept_____________________________________________________________________________________

# class Student:
#         def __init__(self,name,marks):
#                 self.name=name
#                 self.marks=marks
#                 print("ading new students in database")

# s1=Student("talha",94)
# print(s1.name,s1.marks)

# s2=Student("ahmed",95)
# print(s2.name,s2.marks)            

# creat student class that take name and marks of three subject as argument in the contstructor.then creat the method to print the avrage________      

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#         def get_avg(self):
#             sum=0
#             for value in self.marks:
#                 sum+=value
#                 print("hi",self.name,"youe avrage score is:",sum/3)
            
# s2=Student("talha",[12,13,14])
# s2.get_avg()

# Abctraction concepyt _______________________________________________________________________

# class Car:
#     def __init__(self):
#         self.acc= False
#         self.brk=False
#         self.clutch=False

#     def strt(self):
#         self.acc=True
#         self.brk=True
#         self.clutch=True
#         print("car started..")

# car1 = Car()
# car1.strt()    

#creat account class with 2 attribute-balance and account no....Creat method for debit,credit and printing the balance

# class Account:
#     def __init__(self,bal,acc):
#          self.balance=bal
#          self.acc_nu=acc
      
#         # debit metod
#     def debit(self,amount):
#          self.balance -=amount
#          print("RS",amount,"was debited")
#          print("total balance=",self.get_balance())
         
#         # credit metod
#     def credit(self,amount):
#          self.balance +=amount
#          print("RS",amount,"was credited")
#          print("total balance=",self.get_balance())

#     def get_balance(self):
#          return self.balance 

# Account1=Account(10000,39898)
# Account1.debit(1000)
# Account1.credit(500)         

# # inheritance concept________________________________________________________________________________

# class Car:
#     @staticmethod
#     def start():
#         print("car started")
        
#     @staticmethod
#     def stop():
#         print("car stoped")

# class ToyotaCar(Car):
#      def __int__(self,name):
#         self.name=name

# car1=ToyotaCar("fortuner")
# car2=ToyotaCar("prius")

# print(car1.name)

# polymorohisam conept___________________________________________________________________________________

# class Employee:
#     def __init__(self,role,dept,sal):
#         self.role=role
#         self.dept=dept
#         self.salary=sal

#     def showdetails(self):
#         print("role=",self.role)
#         print("depatment=",self.dept)
#         print("salary=",self.salary)

# class Engineer(Employee):
#     def __init__(self, name,age):
#         self.name=name
#         self.age=age
#         super().__init__("Engineer","iT", "70000")
        
# eng1=Engineer("talha",25)
# eng1.showdetails()   

def countdown(n):
    while n>0:
        yield n
        n-=1
for num in countdown(3):
    print("t-",num)