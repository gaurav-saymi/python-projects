# creating a program that mimics a caesar cipher

# What do I need for this program?
# I need a logic to change a set of characters to something else.
# Then i want that logic to be inside a function so I can use it as many times as I want.

# Logic for a basic cipher
# created a list of alphabet
# Made a shift number, can be anything, I chose 5. 
# The idea is that the first letter will shift to the spot of the shift variable defines.
# Then i make a new variable that will be a slice of the list of alphabet based on the shift.
# I will have a slice that starts from the shift to the end and the second one that ends at the shift.
# so it makes it seem that the first number of letters that shifted come to the end.

# once the basic logic is done, I need a way to store them in something that will mimic that behavior.
# Python has two methods for string. First is called the str.maketrans(variable1, variable2) in equal length and then replaces the letter from the first variable to the second.
# Second method is the translate() method that takes the variable that gets the value of the str.maketrans() method and applies it to the text we want.

# alphabet = "abcdefghijklmnopqrstuvwxyz"
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# print(shifted_alphabet)
# translation_table = str.maketrans(alphabet, shifted_alphabet)
# print(translation_table) # this creates a mapping for each variable
# text = "hello world"
# print(text.translate(translation_table))

# In the above section I have now a good basic logic for the cipher.
# Now I use the same thing in a function

# def caesar(text, shift):
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     # print(shifted_alphabet)
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     # print(translation_table) # this creates a mapping for each variable
#     #text = "hello world"
#     encrypted_text = text.translate(translation_table)
#     return encrypted_text

# print(caesar("aaa", 5)) # --> This works
# print(caesar("AAA", 5)) # --> This does not

# In the above function, I have an issue, if I use the small letters it works, but if I capitalize them it doesn't.
# I think the reason is cause the above function doesn't take in the capitalized values.
# Since the translation table variable keeps a mapping of the letters, what if I concatenate the capitalized versions of the letters.
# In python we can capitalize a string using the upper() method and concatenate using the + sign

# def caesar(text, shift):
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     # print(shifted_alphabet)
#     translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
#     # print(translation_table) # this creates a mapping for each variable
#     #text = "hello world"
#     encrypted_text = text.translate(translation_table)
#     return encrypted_text


# print(f"Capitalized: {caesar("HELLO WORLD", 3)}")
# print(f"Not Capitalized: {caesar("hello world", 3)}")


# now my program works as expected but I also want to make sure that the user gets some sort of error message if they input the wrong information
# So I will add if statements for that

def caesar(text, shift, encrypt=True):
    if type(text) is not str:
        return "Text must be a string value"
    if type(shift) is not int:
        return "Shift must be an integer value"
    if encrypt == False:
        shift = -shift
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    # print(shifted_alphabet)
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    # print(translation_table) # this creates a mapping for each variable
    #text = "hello world"
    encrypted_text = text.translate(translation_table)
    return encrypted_text


print(f"Capitalized: {caesar("HELLO WORLD", 3)}")
print(f"Not Capitalized: {caesar("hello world", 3)}")
print(f"Using wrong shift value gives an error message: {caesar("abc", "abc")}")
print(f"Using wrong text value gives an error message: {caesar(123, 2)}")

# Now the other thing I want is to have functions that will encrypt and decrypt the texts
# Rather than just have a single functoin that does it all
# For this I added a third argument in the above caesar function and gave it a default value of True
# if that value is False it will make shift a negative value which basically means the primary text remains the same

# For the encrypt function I just need to pass the caesar function to it and it does the job
def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, False)

print(encrypt("Hello", 5))
print(decrypt("Mjqqt", 5))