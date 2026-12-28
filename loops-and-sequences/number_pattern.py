# creating a function that takes a parameter of number for range
def number_pattern(n):
    # creating an empty string variable
    final_value = ''

    # made if statements to make sure the parameter is an int and greater than 0
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    # using loop to go through to the range provided
    for number in range(1, n+1):
        final_value += str(number) + " " # converting the number value to string and concatenating it to the empty string
    return final_value.strip() #finally using strip to remove trailing spaces from both right and left side of the variable.

print(number_pattern(2))