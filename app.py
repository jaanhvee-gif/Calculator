from flask import Flask, render_template, request, jsonify
import math
import json

app = Flask(__name__)

class WebCalculator:
    """Web version of the mathematical calculator"""
    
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

# Global calculator instance
calculator = WebCalculator()

@app.route('/')
def index():
    """Main calculator page"""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    """Handle calculation requests"""
    try:
        data = request.get_json()
        operation = data.get('operation')
        inputs = data.get('inputs', {})
        
        result = None
        error = None
        
        # Basic arithmetic operations
        if operation == 'add':
            result = calculator.add(inputs['a'], inputs['b'])
        elif operation == 'subtract':
            result = calculator.subtract(inputs['a'], inputs['b'])
        elif operation == 'multiply':
            result = calculator.multiply(inputs['a'], inputs['b'])
        elif operation == 'divide':
            result = calculator.divide(inputs['a'], inputs['b'])
        
        # Power and root operations
        elif operation == 'power':
            result = calculator.power(inputs['base'], inputs['exponent'])
        elif operation == 'sqrt':
            result = calculator.square_root(inputs['number'])
        elif operation == 'nth_root':
            result = calculator.nth_root(inputs['number'], inputs['n'])
        
        # Trigonometric functions
        elif operation == 'sin':
            result = calculator.sin(inputs['angle'], inputs.get('unit', 'radians'))
        elif operation == 'cos':
            result = calculator.cos(inputs['angle'], inputs.get('unit', 'radians'))
        elif operation == 'tan':
            result = calculator.tan(inputs['angle'], inputs.get('unit', 'radians'))
        elif operation == 'asin':
            result = calculator.asin(inputs['value'])
        elif operation == 'acos':
            result = calculator.acos(inputs['value'])
        elif operation == 'atan':
            result = calculator.atan(inputs['value'])
        
        # Logarithmic and exponential functions
        elif operation == 'log':
            result = calculator.log(inputs['number'], inputs.get('base', 10))
        elif operation == 'ln':
            result = calculator.ln(inputs['number'])
        elif operation == 'exp':
            result = calculator.exp(inputs['exponent'])
        
        # Additional functions
        elif operation == 'factorial':
            result = calculator.factorial(int(inputs['number']))
        elif operation == 'abs':
            result = calculator.absolute(inputs['number'])
        elif operation == 'ceil':
            result = calculator.ceil(inputs['number'])
        elif operation == 'floor':
            result = calculator.floor(inputs['number'])
        elif operation == 'round':
            result = calculator.round_number(inputs['number'], int(inputs.get('decimals', 0)))
        
        else:
            error = "Unknown operation"
        
        return jsonify({
            'success': True,
            'result': result,
            'error': error
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'result': None,
            'error': str(e)
        })

@app.route('/history')
def get_history():
    """Get calculation history"""
    return jsonify({
        'history': calculator.history
    })

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear calculation history"""
    calculator.history.clear()
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
