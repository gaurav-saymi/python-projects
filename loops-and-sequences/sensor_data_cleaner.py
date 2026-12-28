# In this workshop, you'll practice list comprehensions and lambda functions by cleaning the readings 
# of a temperature sensor and comparing them to the usual average temperature of its location.

readings = [215, 243, -999, 280, 316, 339, -999, 262, 305]
average_temperature = 28.0


def analyze_temperatures(readings, average):
    # using filter with a lambda function to only have values which are not equal to -999
    # then passing it to a list to get a new list of valid readings
    valid_readings = list(filter(lambda reading: reading != -999, readings))

    # Making the temperatures in normal format and passing it to a list
    temperatures = list(map(lambda reading: reading / 10, valid_readings))

    # getting the differences between the temperature found and the average
    differences = [round(temperature - average, 1) for temperature in temperatures]

    # using list comprehension to add + and °C to positive values, leave negative as is and show average for average values
    difference_labels = [
        f'+{difference} °C' if difference > 0
        else f'{difference} °C' if difference < 0
        else 'average'
        for difference in differences
    ]

    # finally using list comprehension again to print the report using lambda function with 2 parameters to get the print statement for the temperature and the difference
    report = list(map(
        lambda temperature, difference_label: f'{temperature} °C ({difference_label})',
        temperatures,
        difference_labels
    ))
    print("Valid readings: ",valid_readings)
    print("Temperatures: ", temperatures)
    print("Differences: ",differences)
    print("Difference Labels: ",difference_labels)
    return (average, report)


# unpacking values of the function to 2 variables
average, report = analyze_temperatures(readings, average_temperature)

# printing value fo average after unpacking
print(f'Average temperature: {average} °C')

# using join to add new line to the report values since they are strings
print('\n'.join(report))