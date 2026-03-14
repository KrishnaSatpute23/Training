#Q1

#whileloop
#intialization
# while condition:
#     statement
#     inc/dec

i=1
while i<=5:
    print(i)
    i+=1

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q2

username= " "
password= " "
while username != "admin" and password != "hello":
    username = input("Enter username: ")
    password = input("Enter password: ")

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q3

mycart=[10,20,200,300,800,60,700]
for i in mycart:
    if i>400:
        print("this my purchased cart item")
        continue
    print(i)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q4

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q5

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}

#with the help of key we have to print values
a= mydict[102]
print(a)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q6

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

#we will replace old value with new value
mydict[102]="peter"
print(mydict)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q7

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

#only print key x=0,1
for x in mydict:
    print(x)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q8

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

#only print values
for x in mydict.values():
    print(x)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q9

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

#print key value and values both
for x,y in mydict.items():
    print(x,y)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q10

mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

#if i had to had new key and values pair in my dictionary
mydict["mobile no"]="4646463738" 
print(mydict)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q11
mydict ={
    101: "prashant",
    102:"ashish",
    "103":"mohini",
    "104":"trivani",
    101:"ashish",
    104:"ashish"
}
print(mydict)

mydict.pop(101)
print(mydict)

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Q12

# check for palindrome
s= "racecar"
rev= s[::-1]
if s==rev:
    print("Palindrome")
else:
    print("Not a palindrome")

    
#user input
s= input("Enter a string: ")
rev= s[::-1]
if s==rev:
    print("Palindrome string")
else:
    print("Not a palindrome string")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q13

#nested for loop
# 1 1 1
# 2 2 2
# 3 3 3

for i in range(1,4):#outer loop ==>row's
    for j in range(1,4):#inner loop ==>col's
        print(i,end=" ")
    print()

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q14

n=int(input("Enter number of rows: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(n+1-i,end=" ")
    print()
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q15

n=int(input("Enter number of rows: "))
for i in range(1,n+1):
    for j in range(1,1+i):
        print(i,end=" ") 
    print()
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Q16

n=int(input("Enter number of students: "))
d={}
for i in range(n):
    name=input("Enter student name: ")
    marks=int(input("Enter student marks: "))
    d[name]=marks
while True:
    name=input("Enter student name to get marks:")
    marks=d.get(name,-1)
    if marks== -1:
        print("Student not found")
    else:
        print("The Marks of",name,"are",marks)
    option=input("Do you want to continue? (yes/no): ")
    if option.lower()=="no":
        break
print("Thanks for using our applications")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
