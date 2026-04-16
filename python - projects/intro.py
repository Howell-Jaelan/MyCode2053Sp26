print("Hello World!")

# single line comment

'''
comment line 1
comment line 2
'''

#comment multiple lines by highlighting all, ctrl /
# x=10
# y=1
# z=2

x=10
y=1.5
z=2
x="hello"

#floor division is two /
x=100//10
print(x)

y=1.5
x=int(y)
print(x)

min_value=min(1,3)
min_value=min(4,3,5,6)
r=2**4
r=pow(2,4)
print(r)

if x > 10:
    x=5
    y=100

if x > 10 and y < 5:
    x=0
    y=100

if x > 10 or y > 20:
    x=0
    y=100

if x > 10:
    print("x")
elif y > 10:
    print("y")
else:
    print("neither")

for i in range(5):
    print(i)

lst=[1,2,3,4,5]
for i in range(len(lst)-1, -1, -1):
    print(i, lst[i])


#this is the formula we want to use instead of the one above
for i, num in enumerate(lst):
    print(i, num)


#for each loop
for value in lst:
    print(value)


#while loop
count=0
while count < 10:
    print(count)
    count+= 1


#Loops - Exercise 1: Printing numbers - use modulus

for i in range(1, 21):
   if i%3==0:
        print(i)


#Loops - Exercise 2: Sum of even numbers - use modulus
count = 1
sum_even = 0

while count < 50:
    if count%2==0:
        sum_even+=count
    count+=1
print(sum_even)    


#Loops - Exercise 3: List Manipulation - use loop
numbers=[5, 8, 2, 15, 10, 3, 7]
for num in numbers:
    if num>5:
        print(num)
print()


#functions notes

def hello():
    print("Hello World!")

hello()


def greeting(name="buddy"):
    print("Hello", name)
greeting("Bob")
greeting()


#Functions - Exercise 1: Swap Elements
def swap():
    lst = [0, 3, 8, 4, 5]

    swap(lst)

    print(lst)


#Strings - Notes

demo="Bob's email address is"
email="bob@gmail.com"
my_string=demo+" "+email
print(my_string)


for c in demo:
    print(c)
last_char=email[-1]
print(last_char)


if "gmail" in email:
    print("has a gmail address")


#string slicing
domain=email[4:]
print(domain)

username=email[3:]
print(domain)
print(username)
