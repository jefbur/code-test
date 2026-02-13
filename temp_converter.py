import sys

def fahrenheit_to_celsius(fahrenheit):
    """Converts temperature from Fahrenheit to Celsius."""
    try:
        f = float(fahrenheit)
        c = (f - 32) * 5/9
        return c
    except ValueError:
        raise ValueError("Invalid input for Fahrenheit. Please enter a numeric value.")

def celsius_to_fahrenheit(celsius):
    """Converts temperature from Celsius to Fahrenheit."""
    try:
        c = float(celsius)
        f = (c * 9/5) + 32
        return f
    except ValueError:
        raise ValueError("Invalid input for Celsius. Please enter a numeric value.")

def main():
    """Main function to parse arguments and perform conversion."""
    if len(sys.argv) != 3:
        print("Usage: python temp_converter.py <value> <unit>")
        print("  <value>: The temperature value to convert (e.g., 32, 98.6, 0, 100)")
        print("  <unit>: The unit of the input value ('F' for Fahrenheit, 'C' for Celsius)")
        sys.exit(1)

    value_str = sys.argv[1]
    unit = sys.argv[2].upper()

    try:
        if unit == 'F':
            temp_f = float(value_str)
            temp_c = fahrenheit_to_celsius(temp_f)
            print(f"{temp_f:.2f}°F is equal to {temp_c:.2f}°C")
        elif unit == 'C':
            temp_c = float(value_str)
            temp_f = celsius_to_fahrenheit(temp_c)
            print(f"{temp_c:.2f}°C is equal to {temp_f:.2f}°F")
        else:
            print(f"Error: Invalid unit '{unit}'. Please use 'F' for Fahrenheit or 'C' for Celsius.")
            sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
