#  Celsius to Fahrenheit.
def celsius_to_fahrenheit(cels):
    return (1.8 * cels) + 32



# Fahrenheit to Celsius.
def fahrenheit_to_celsius(faren):
    return (faren - 32) / 1.8


# Now change 0C to F:
print(celsius_to_fahrenheit(0))

# Change 100C to F:
print(celsius_to_fahrenheit(100))

# Change 40F to C:
print(fahrenheit_to_celsius(40))

# Change 80F to C:
print(fahrenheit_to_celsius(80))