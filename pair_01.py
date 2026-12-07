a = 10 #int
b = 21.4 #float
c = '12' #str
word = "Прислів\'я"
d = True #bool

print('Hello world')
age = input('Скільки тобі років? ')
print(age + '2') #конкатенація, склеювання 2х або більше стрінгових частин
print(int(age) + 2)

# + -
# * /
# // %
# **
print(5**2)
a = 5
b = 3
print(a / b)
print(a // b)
print(a % b)
> < >= <= != ==
a, b = map(int, input().split())
if a > b:
    print(a)
elif a < b:
    print(b)
else:
    print('a == b')

input()
print()
max()
min()
type()
int() float() str()
