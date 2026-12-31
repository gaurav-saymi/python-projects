# creating a simple program to separate data from a data set.

raw_data = "10,20,hello,40,50"

# using split method to split the data at commas
split_data = raw_data.split(",") # this will also make a new list
print(split_data) # pritning the data we split

# creating 2 empty lists to append datas
valid_data = []
invalid_data = []

# looping through each item of the data
for item in split_data:
    item = item.strip() # striping them of any leading and trailing spaces

    # starting a try block
    try:
        item = int(item) # trying to see if the data can be converted to int

    except ValueError as v: # if the data can't be converted then we catch that value error. Found out it was value error from the error I got when i tested
        invalid_data.append(item) # if it is the wrong data, append it to the invalid list
        print(f"Got a value error. '{item}' cannot be converted to type int.") # printing the error message

    else:
        valid_data.append(item) # if the data is valid and the try block got successfully run then the else will run and append the good data to the valid data list.

print("Valid data: ", valid_data)
print("Invalid data: ", invalid_data)

