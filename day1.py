#Q1
a=[1,2,3,4,5,6,7,8,9]
a[::2]=10,20,30,40,50,60
print(a)
````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````
#Q2
a=[1,2,3,4,5]
print(a[3:0:-1])
b={(1,2):1,(2,3):2,(4,5):3}
print(b[4,5])

````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````
#Q3
arr = [[1,2,3,5,6,4],
       [4,5,6,7],
       [8, 9, 10, 11],
       [12, 13, 14, 15]]

for i in range(0, 4): #i= 4
    print(arr[i].pop())
````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````

#Q4
arr = [1, 2, 3, 4, 5, 6]
for i in range(1, 6):
    arr[i - 1] = arr[i]
for i in range(0, 6):
    print(arr [i], end = " ")
````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````

#Q5
# int() used to convert in integer
print(int(3.14))
# print(int(10+5j))
print(int(True)) #=1
print(int(False)) #=0
# print(int("4.22"))
print(int("4"))

# float() used to convert
print(float(3)) #3.0
#print(float(50+2j))
print(float (True))# 1.0
print(float (False))# 0.0
print(float(4.22))
print (float ("4"))

````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````


#Q6
# complex() used to convert
print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
#print(complex("name")
print(complex(5,-3))
print(complex(True, False))

````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````


#Q7
# bool() is used to convert

print(bool(0))
print(bool(15))#
print(bool(3.14))
print(bool(0.0))
print(bool(1+2j))
print(bool(0+0j))
print(bool(-1))
print(bool(False))
print(bool(True))

````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````


#Q8
num = 123
a = num % 10 #a= 3
num = num // 10 #num =12
b = num % 10 #b=2
c = num // 10 # num=1
rev = a*100 + b*10 +c*1 #300+20+1=
print(rev)


````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````

#Q9
# h = float(input("Enter the height in feet: "))

# inch = h * 12
# cm = inch * 2.54

# print("Height in inches:", inch)
# print("Height in cm:", cm)

# centi =float(input("Enter temperature in centimeter:"))

# f = 1.8 * centi + 32

# print("Temperature in Fahrenheit 25=", f)

my_dict = {}
my_dict[(1,2,4)] = 8
my_dict[(4,2,1)] = 10
my_dict[(1,2)] = 12
sum = 0

for k in my_dict:
    sum += my_dict[k]
print (sum)
print(my_dict)
