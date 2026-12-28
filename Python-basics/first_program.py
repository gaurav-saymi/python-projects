print("Hello")
print(type("Hello"))
# print(type()) # will give an error message

balance = "12"

print(isinstance(balance, int)) # this will give false since balance is currently a string

print(isinstance(balance, (int, float, str))) # isinstance can also take multiple types at once. this will give True

