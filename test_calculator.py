#!/usr/bin/env python3
"""
Test script for the Mathematical Calculator
"""

import math
from calculator import MathematicalCalculator

def test_calculator():
    """Test all calculator functions"""
    calc = MathematicalCalculator()
    
    print("Testing Mathematical Calculator...")
    print("="*50)
    
    # Test basic arithmetic
    print("Testing Basic Arithmetic:")
    assert calc.add(5, 3) == 8
    assert calc.subtract(10, 4) == 6
    assert calc.multiply(3, 4) == 12
    assert calc.divide(15, 3) == 5
    print("+ Basic arithmetic operations work correctly")
    
    # Test power and root operations
    print("\nTesting Power and Root Operations:")
    assert calc.power(2, 3) == 8
    assert abs(calc.square_root(16) - 4) < 0.0001
    assert abs(calc.nth_root(8, 3) - 2) < 0.0001
    print("+ Power and root operations work correctly")
    
    # Test trigonometric functions
    print("\nTesting Trigonometric Functions:")
    assert abs(calc.sin(math.pi/2) - 1) < 0.0001
    assert abs(calc.cos(0) - 1) < 0.0001
    assert abs(calc.tan(math.pi/4) - 1) < 0.0001
    assert abs(calc.sin(90, 'degrees') - 1) < 0.0001
    print("+ Trigonometric functions work correctly")
    
    # Test inverse trigonometric functions
    print("\nTesting Inverse Trigonometric Functions:")
    assert abs(calc.asin(1) - math.pi/2) < 0.0001
    assert abs(calc.acos(0) - math.pi/2) < 0.0001
    assert abs(calc.atan(1) - math.pi/4) < 0.0001
    print("+ Inverse trigonometric functions work correctly")
    
    # Test logarithmic functions
    print("\nTesting Logarithmic Functions:")
    assert abs(calc.ln(math.e) - 1) < 0.0001
    assert abs(calc.log(100) - 2) < 0.0001
    assert abs(calc.exp(1) - math.e) < 0.0001
    print("+ Logarithmic and exponential functions work correctly")
    
    # Test additional functions
    print("\nTesting Additional Functions:")
    assert calc.factorial(5) == 120
    assert calc.absolute(-5) == 5
    assert calc.ceil(4.1) == 5
    assert calc.floor(4.9) == 4
    assert calc.round_number(3.14159, 2) == 3.14
    print("+ Additional functions work correctly")
    
    # Test error handling
    print("\nTesting Error Handling:")
    try:
        calc.divide(5, 0)
        print("- Division by zero should raise an error")
    except ValueError:
        print("+ Division by zero correctly raises ValueError")
    
    try:
        calc.square_root(-1)
        print("- Square root of negative should raise an error")
    except ValueError:
        print("+ Square root of negative correctly raises ValueError")
    
    try:
        calc.factorial(-1)
        print("- Factorial of negative should raise an error")
    except ValueError:
        print("+ Factorial of negative correctly raises ValueError")
    
    print("\n" + "="*50)
    print("All tests passed! The calculator is working correctly.")
    print("="*50)

if __name__ == "__main__":
    test_calculator()
