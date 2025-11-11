# Program to accept temperature (in Celsius) and print weather condition
import sys

# Take input from Jenkins (or use default)
if len(sys.argv) == 2:
    temp = int(sys.argv[1])
else:
    temp = 14
    print("No temperature value provided. Using default value of 14°C.")

# Check temperature range
if temp <= 15:
    print("It's cold.")
elif 16 <= temp <= 30:
    print("It's normal.")
else:
    print("It's hot.")
