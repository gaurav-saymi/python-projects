def add_setting(a_dictionary, a_tuple):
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

some_dictionary = {'Name':'John', 'address':'121 Fort Lane', 'theme':'light'}

print(add_setting(some_dictionary, ('theme', 'dark'))) # theme already exists so it will say key already exists
print(add_setting(some_dictionary, ('notification', 'enabled'))) # this tuple doesn't exist so it will be added
print(some_dictionary) # checking to see if the notificatoin got added




