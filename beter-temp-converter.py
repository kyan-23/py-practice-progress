def celsius_to_fahrenheit(cels):
    return (1.8 * cels) + 32



def fahrenheit_to_celsius(faren):
    return (faren - 32) / 1.8
    
try: 
    temperature = float(input("Enter a temperature: "))
    print(celsius_to_fahrenheit(temperature))
    print(fahrenheit_to_celsius(temperature))
except ValueError:
    print("Invalid number!")