import math
import sys

class MathematicalCalculator:
    """
    A comprehensive mathematical calculator supporting:
    - Basic arithmetic operations
    - Trigonometric functions
    - Logarithmic and exponential functions
    - Power and root operations
    """
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Addition"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Subtraction"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiplication"""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Division"""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def power(self, base, exponent):
        """Power operation (base^exponent)"""
        result = base ** exponent
        self.history.append(f"{base}^{exponent} = {result}")
        return result
    
    def square_root(self, number):
        """Square root"""
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number!")
        result = math.sqrt(number)
        self.history.append(f"√{number} = {result}")
        return result
    
    def nth_root(self, number, n):
        """Nth root"""
        if n == 0:
            raise ValueError("Cannot calculate 0th root!")
        if number < 0 and n % 2 == 0:
            raise ValueError("Cannot calculate even root of negative number!")
        result = number ** (1/n)
        self.history.append(f"{n}√{number} = {result}")
        return result
    
    # Trigonometric functions
    def sin(self, angle, unit='radians'):
        """Sine function"""
        if unit.lower() == 'degrees':
            angle = math.radians(angle)
        result = math.sin(angle)
        self.history.append(f"sin({angle} {unit}) = {result}")
        return result
    
    def cos(self, angle, unit='radians'):
        """Cosine function"""
        if unit.lower() == 'degrees':
            angle = math.radians(angle)
        result = math.cos(angle)
        self.history.append(f"cos({angle} {unit}) = {result}")
        return result
    
    def tan(self, angle, unit='radians'):
        """Tangent function"""
        if unit.lower() == 'degrees':
            angle = math.radians(angle)
        result = math.tan(angle)
        self.history.append(f"tan({angle} {unit}) = {result}")
        return result
    
    def asin(self, value):
        """Arcsine function (inverse sine)"""
        if not -1 <= value <= 1:
            raise ValueError("Arcsine input must be between -1 and 1!")
        result = math.asin(value)
        self.history.append(f"arcsin({value}) = {result} radians")
        return result
    
    def acos(self, value):
        """Arccosine function (inverse cosine)"""
        if not -1 <= value <= 1:
            raise ValueError("Arccosine input must be between -1 and 1!")
        result = math.acos(value)
        self.history.append(f"arccos({value}) = {result} radians")
        return result
    
    def atan(self, value):
        """Arctangent function (inverse tangent)"""
        result = math.atan(value)
        self.history.append(f"arctan({value}) = {result} radians")
        return result
    
    # Logarithmic and exponential functions
    def log(self, number, base=10):
        """Logarithm"""
        if number <= 0:
            raise ValueError("Logarithm input must be positive!")
        if base <= 0 or base == 1:
            raise ValueError("Logarithm base must be positive and not equal to 1!")
        result = math.log(number, base)
        self.history.append(f"log_{base}({number}) = {result}")
        return result
    
    def ln(self, number):
        """Natural logarithm (base e)"""
        if number <= 0:
            raise ValueError("Natural logarithm input must be positive!")
        result = math.log(number)
        self.history.append(f"ln({number}) = {result}")
        return result
    
    def exp(self, exponent):
        """Exponential function (e^x)"""
        result = math.exp(exponent)
        self.history.append(f"e^{exponent} = {result}")
        return result
    
    # Additional mathematical functions
    def factorial(self, n):
        """Factorial"""
        if n < 0:
            raise ValueError("Factorial input must be non-negative!")
        if not isinstance(n, int):
            raise ValueError("Factorial input must be an integer!")
        result = math.factorial(n)
        self.history.append(f"{n}! = {result}")
        return result
    
    def absolute(self, number):
        """Absolute value"""
        result = abs(number)
        self.history.append(f"|{number}| = {result}")
        return result
    
    def ceil(self, number):
        """Ceiling function"""
        result = math.ceil(number)
        self.history.append(f"ceil({number}) = {result}")
        return result
    
    def floor(self, number):
        """Floor function"""
        result = math.floor(number)
        self.history.append(f"floor({number}) = {result}")
        return result
    
    def round_number(self, number, decimals=0):
        """Round to specified decimal places"""
        result = round(number, decimals)
        self.history.append(f"round({number}, {decimals}) = {result}")
        return result
    
    def show_history(self):
        """Display calculation history"""
        if not self.history:
            print("No calculations performed yet.")
            return
        print("\n=== Calculation History ===")
        for i, calculation in enumerate(self.history, 1):
            print(f"{i}. {calculation}")
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        print("History cleared!")

def get_number_input(prompt):
    """Get a valid number from user input"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")

def get_positive_number_input(prompt):
    """Get a valid positive number from user input"""
    while True:
        try:
            num = float(input(prompt))
            if num <= 0:
                print("Please enter a positive number!")
                continue
            return num
        except ValueError:
            print("Please enter a valid number!")

def get_integer_input(prompt):
    """Get a valid integer from user input"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer!")

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("           MATHEMATICAL CALCULATOR")
    print("="*50)
    print("1.  Basic Arithmetic")
    print("2.  Trigonometric Functions")
    print("3.  Logarithmic & Exponential")
    print("4.  Power & Root Operations")
    print("5.  Additional Functions")
    print("6.  View History")
    print("7.  Clear History")
    print("8.  Exit")
    print("="*50)

def basic_arithmetic_menu(calc):
    """Handle basic arithmetic operations"""
    print("\n--- Basic Arithmetic Operations ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        a = get_number_input("Enter first number: ")
        b = get_number_input("Enter second number: ")
        result = calc.add(a, b)
        print(f"Result: {result}")
    
    elif choice == '2':
        a = get_number_input("Enter first number: ")
        b = get_number_input("Enter second number: ")
        result = calc.subtract(a, b)
        print(f"Result: {result}")
    
    elif choice == '3':
        a = get_number_input("Enter first number: ")
        b = get_number_input("Enter second number: ")
        result = calc.multiply(a, b)
        print(f"Result: {result}")
    
    elif choice == '4':
        a = get_number_input("Enter first number: ")
        b = get_number_input("Enter second number: ")
        try:
            result = calc.divide(a, b)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")

def trigonometric_menu(calc):
    """Handle trigonometric operations"""
    print("\n--- Trigonometric Functions ---")
    print("1. Sine (sin)")
    print("2. Cosine (cos)")
    print("3. Tangent (tan)")
    print("4. Arcsine (arcsin)")
    print("5. Arccosine (arccos)")
    print("6. Arctangent (arctan)")
    
    choice = input("Enter your choice (1-6): ")
    
    if choice in ['1', '2', '3']:
        angle = get_number_input("Enter angle: ")
        unit = input("Enter unit (radians/degrees): ").lower()
        if unit not in ['radians', 'degrees']:
            unit = 'radians'
        
        if choice == '1':
            result = calc.sin(angle, unit)
        elif choice == '2':
            result = calc.cos(angle, unit)
        elif choice == '3':
            result = calc.tan(angle, unit)
        
        print(f"Result: {result}")
    
    elif choice in ['4', '5', '6']:
        value = get_number_input("Enter value: ")
        
        try:
            if choice == '4':
                result = calc.asin(value)
            elif choice == '5':
                result = calc.acos(value)
            elif choice == '6':
                result = calc.atan(value)
            
            print(f"Result: {result} radians")
            print(f"Result in degrees: {math.degrees(result)}°")
        except ValueError as e:
            print(f"Error: {e}")

def logarithmic_menu(calc):
    """Handle logarithmic and exponential operations"""
    print("\n--- Logarithmic & Exponential Functions ---")
    print("1. Logarithm (base 10)")
    print("2. Natural Logarithm (ln)")
    print("3. Custom Base Logarithm")
    print("4. Exponential (e^x)")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        number = get_positive_number_input("Enter number: ")
        try:
            result = calc.log(number)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif choice == '2':
        number = get_positive_number_input("Enter number: ")
        try:
            result = calc.ln(number)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif choice == '3':
        number = get_positive_number_input("Enter number: ")
        base = get_positive_number_input("Enter base: ")
        try:
            result = calc.log(number, base)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif choice == '4':
        exponent = get_number_input("Enter exponent: ")
        result = calc.exp(exponent)
        print(f"Result: {result}")

def power_root_menu(calc):
    """Handle power and root operations"""
    print("\n--- Power & Root Operations ---")
    print("1. Power (x^y)")
    print("2. Square Root")
    print("3. Nth Root")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == '1':
        base = get_number_input("Enter base: ")
        exponent = get_number_input("Enter exponent: ")
        result = calc.power(base, exponent)
        print(f"Result: {result}")
    
    elif choice == '2':
        number = get_number_input("Enter number: ")
        try:
            result = calc.square_root(number)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif choice == '3':
        number = get_number_input("Enter number: ")
        n = get_number_input("Enter root (n): ")
        try:
            result = calc.nth_root(number, n)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")

def additional_functions_menu(calc):
    """Handle additional mathematical functions"""
    print("\n--- Additional Functions ---")
    print("1. Factorial")
    print("2. Absolute Value")
    print("3. Ceiling")
    print("4. Floor")
    print("5. Round")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == '1':
        n = get_integer_input("Enter number: ")
        try:
            result = calc.factorial(n)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
    
    elif choice == '2':
        number = get_number_input("Enter number: ")
        result = calc.absolute(number)
        print(f"Result: {result}")
    
    elif choice == '3':
        number = get_number_input("Enter number: ")
        result = calc.ceil(number)
        print(f"Result: {result}")
    
    elif choice == '4':
        number = get_number_input("Enter number: ")
        result = calc.floor(number)
        print(f"Result: {result}")
    
    elif choice == '5':
        number = get_number_input("Enter number: ")
        decimals = get_integer_input("Enter decimal places: ")
        result = calc.round_number(number, decimals)
        print(f"Result: {result}")

def main():
    """Main function to run the calculator"""
    calc = MathematicalCalculator()
    
    print("Welcome to the Mathematical Calculator!")
    print("This calculator supports all mathematical operations including trigonometric functions.")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            basic_arithmetic_menu(calc)
        elif choice == '2':
            trigonometric_menu(calc)
        elif choice == '3':
            logarithmic_menu(calc)
        elif choice == '4':
            power_root_menu(calc)
        elif choice == '5':
            additional_functions_menu(calc)
        elif choice == '6':
            calc.show_history()
        elif choice == '7':
            calc.clear_history()
        elif choice == '8':
            print("Thank you for using the Mathematical Calculator!")
            break
        else:
            print("Invalid choice! Please enter a number between 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
