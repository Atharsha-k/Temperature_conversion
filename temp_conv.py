def convert_temperature(value, unit):
    if unit == 'C':
        fahrenheit = (value * 9/5) + 32
        kelvin = value + 273.15
        print(f"\nTemperature in Fahrenheit: {fahrenheit:.2f} °F")
        print(f"Temperature in Kelvin: {kelvin:.2f} K")

    elif unit == 'F':
        celsius = (value - 32) * 5/9
        kelvin = celsius + 273.15
        print(f"\nTemperature in Celsius: {celsius:.2f} °C")
        print(f"Temperature in Kelvin: {kelvin:.2f} K")

    elif unit == 'K':
        celsius = value - 273.15
        fahrenheit = (celsius * 9/5) + 32
        print(f"\nTemperature in Celsius: {celsius:.2f} °C")
        print(f"Temperature in Fahrenheit: {fahrenheit:.2f} °F")

    else:
        print("\nInvalid unit! Please enter C, F, or K.")


# Main Program
print("Temperature Conversion Program")
print("Choose unit:")
print("C - Celsius")
print("F - Fahrenheit")
print("K - Kelvin")

unit = input("Enter the unit (C/F/K): ").upper()
value = float(input("Enter the temperature value: "))

convert_temperature(value, unit)
