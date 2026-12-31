def add_setting(a_dictionary, a_tuple):
    # unpacking the data of tuple so we can use lower() method on it. 
    # Tuple doesn't contain the lower() method that is why we are unpacking it
    key, val = a_tuple
    key = key.lower()
    val = val.lower()
    print(key, val) # to check if the key and value got changed into lowercase

    # checking to see if the key already exists in the dictionary
    if key in a_dictionary.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    # if the key doesn't exist adding it to the dictionary
    # in python dictionary if the key doesn't exist, the assignment adds it to the end of the dictionary
    else:
        a_dictionary[key] = val
        return f"Setting '{key}' added with value '{val}' successfully!"

test_settings = {'Name':'John', 'address':'121 Fort Lane', 'theme':'light'}

print(add_setting(test_settings, ('theme', 'dark'))) # theme already exists so it will say key already exists
print(add_setting(test_settings, ('notification', 'enabled'))) # this tuple doesn't exist so it will be added
print(test_settings) # checking to see if the notificatoin got added

# Creating a function to update an existing data set in the original dictionary
# this one follows the same idea as the first function add_setting
def update_setting(a_dictionary, a_tuple):
    # Unpacking values of tuple to run the lower() method
    key, val = a_tuple
    key = key.lower()
    val = val.lower()
    print(key, val)

    #checking to see if the key doesn't exist 
    if key not in a_dictionary.keys():
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

    # if key exists update the data set with new value
    else:
        a_dictionary[key] = val
        return f"Setting '{key}' updated to '{val}' successfully!"

print(update_setting(test_settings, ('theme','dark'))) # providing a tuple where theme has new value

print("Test settings after updates")
print(test_settings) # printing the dictionary to check if the value got updated
print()

# Creating a function to delete an existing key in the original dictionary
def delete_setting(a_dictionary, key):
    # converting the key to lowercase so that there are no errors
    key = key.lower()
    print(key)

    # checking to see if the key doesn't exist
    if key not in a_dictionary.keys():
        return f"Setting not found!"

    # if the key exists we delete that key from the original dictionary
    else:
        a_dictionary.pop(key)
        return f"Setting '{key}' deleted successfully!"

print("Test settings before delete")
print(test_settings)
print()
print("Test Setting after delete")
print(delete_setting(test_settings, 'THEME')) # using capitalized THEME to see if the lower() method worked and if it gets deleted
print(test_settings) # printing the original dictionary to see if the delete worked

def view_settings(a_dicationary):
    # initializing a variable to keep the header required by the program
    result = "Current User Settings:\n"
    # using not is the cleanest way to check if a dictioanry is empty in python. 
    # another is using the len(a_dictionary) == 0
    if not a_dicationary:
        return 'No settings available.'
    else:
        # using a for loop to get the key, value from dictionary and concatenating that to the variable result
        for key, val in a_dicationary.items():
            result += key.title() + ": " + val + "\n"
    return result # finally returning the final value of result

second_dictionary = {}
print(view_settings(test_settings))