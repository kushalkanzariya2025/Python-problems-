"""
# question 1 
print("hello world")

# question 2
num1 = int(input("Enter number a : "))
num2 = int(input("Enter number b : "))
print("sum is : ",num1 + num2)
print("Difference is : ",num1 - num2)
print("Product is : ",num1 * num2)
print("Division is : ",num1 / num2)

# question 3 
var1 = 34
var2 = 53
var3 == var1

print(var3)

# question 4
num = int(input("Enter number : "))
if num % 2 == 0: 
    print(num,"is even number.")
else: 
    print(num,"is odd number.")


# question 5
num1 = int(input("Enter number a : "))
num2 = int(input("Enter number b : "))
num3 = int(input("Enter number c : "))
if num1 > num2:
    if num1 > num3: 
        print(num1,"is a max number")
    else:
        print(num3,"is a max number")
elif num2 > num1:
    if num2 > num3: 
        print(num2,"is a max number")
    else:
        print(num3,"is a max number")
else: 
    print(num1, num2, num3 , "are same numbers.")


# question 6
char = input("Enter any name or character : ")
vovals = ["A","a","E","e","I","i","O","o","U","u"]
if char[0] in vovals:
    print("voval")
else: 
    print("consonant")

# question 7
val1 = int(input("Enter amount of tha intrast : "))
val2 = int(input("Enter rate of the intrast : "))
val3 = int(input("Enter duration of the intrast : "))
SI = (val1*val2*val3)/100
print("simple intrast is : ",SI)

# question 8 
num = int(input("Enter number : "))
print("multiplication table of ",num )
for i in range(1,11):
    print(f"{num} X {i} = {num*i}")

# question 9
num = int(input("Ener number : "))
sum = 0
for i in range(1,num+1):
    sum +=i
print("sum of all number from 1 to", num , "=" ,sum)

# question 10 
num = int(input("Enter number : "))
fact = 1
for i in range(2,num+1):
    fact *= i 
print("factroyal of",num ,"=",fact)

# question 11
s = input("Enter any string : ")
reversed_s = ""
for char in s:
    reversed_s = char + reversed_s
print(reversed_s)

# question 12
s = input("Enter any string : ")
reversed_s = ""
for char in s:
    reversed_s = char + reversed_s
if reversed_s == s:
    print("yes , this is a pelodiam ")
else:
    print("no , this is not a pelodiam")

# question 13
sentance = input("Enter any sentance : ")
count = 0
vovals = ["A","a","E","e","I","i","O","o","U","u"]
for i in sentance:
    if i in vovals:
        count+=1
print(count," vovals in",sentance)
print((len(sentance)-count), "consonant in",sentance)

# question 14
list1 = [34,43,223,34,56,4]
sum = 0
for i in list1:
    sum+=i
print(f"sum of all element in {list1} = {sum}")
"""
# question 15
