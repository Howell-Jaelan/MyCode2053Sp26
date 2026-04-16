#creating lists
#adding elements through the a.append()
a=[10, 20, 30, 40, 50]
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

a.remove(50)
print(a)

if 99 in a:
    a.remove(99)

#removes the last element of the list
a.pop()
print(a)

#removes the second element of the list
a.pop(2)
print(a)

#sorting a list
a.sort()
print(a)

#reversing a list
a.reverse()
print(a)

#slicing a list
slice=a[2:4]
print(a, slice)

b=a
print(a,b)

b[0]=99
print(b,a)

#b = a and a = b because it is the same memory address... which is what is stored

#instead, do this...
b=a.copy()
b=a[:]

#negative indexing
print(b[-2])

#creating empty list
empty=[]

empty.append(5)

#for loop iterating through list a, add all of the values 20-100
for value in a:
    if value >=20 and value <=100:
        empty.append(value)
    print(empty)


empty=[0]*5
print(empty)
empty[0]=50
print(empty)


squares=[]
#for loop that adds the squares 1-9
for value in range(1,10):
    squares.append(value*value)
print(squares)


squares=[2*x for x in range(1,10) if x%2 ==0]
print(squares)

#creating a set
aset=set()
aset.add(1)
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3)
print(aset)

#simple way to get rid of duplicates in a set
no_dups=set([1,1,1,2,2,2,3,3, 33,3,3])
print(no_dups)

#tesing out dictionary
fav_foods={'kathleen': 'tacos', 'steve':'pizza', 'svannah':'fries', 'jamie':'alfredo', 'alex':'lasagna'}

print(fav_foods)

if 'dan' in fav_foods:
    food=fav_foods['dan']
else:
    fav_foods['dan']='brownies'

#use this "get" option if you do not want to see an error
food=fav_foods.get('bob','pizza')

print(food)


#iterating through a dictionary
for key, value in fav_foods.items():
    print(key,value)


for key in fav_foods:
    print(key)


for value in fav_foods:
        print(value)