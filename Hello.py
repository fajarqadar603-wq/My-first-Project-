print("Hello World from Fajar!")
#Variables and basic arithmetic
a = 10
b = 5
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Division:", a / b)

#Loop example
for i in range(3):
    print("Counting:", i+1)

#User input
name = input("Enter your name: ")
print("Hello, " + name + "!")

#Conditional statement
age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

#Function example
def greet(person):
    return f"Welcome, {person}!"

print(greet(name))
