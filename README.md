# Mathematical Calculator

A comprehensive Python calculator that supports all mathematical operations including trigonometric functions. Available as both a command-line application and a modern web interface.

## 🌐 Web Application (Flask)

### Quick Start
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the web application:
   ```bash
   python app.py
   ```

3. Open your browser and go to: `http://localhost:5000`

### Alternative: Use the startup script
```bash
python run_calculator.py
```

## 💻 Command Line Application

1. Run the calculator:
   ```bash
   python calculator.py
   ```

2. Follow the interactive menu to select operations
3. Enter the required numbers when prompted
4. View your calculation history
5. Clear history when needed

## Features

### Basic Arithmetic Operations
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)

### Trigonometric Functions
- Sine (sin) - supports both radians and degrees
- Cosine (cos) - supports both radians and degrees
- Tangent (tan) - supports both radians and degrees
- Arcsine (arcsin) - inverse sine function
- Arccosine (arccos) - inverse cosine function
- Arctangent (arctan) - inverse tangent function

### Logarithmic and Exponential Functions
- Logarithm (base 10)
- Natural Logarithm (ln) - base e
- Custom Base Logarithm
- Exponential (e^x)

### Power and Root Operations
- Power (x^y)
- Square Root
- Nth Root

### Additional Mathematical Functions
- Factorial (n!)
- Absolute Value
- Ceiling Function
- Floor Function
- Round to specified decimal places

## Web Interface Features

- 🎨 **Modern UI**: Beautiful, responsive design with gradient backgrounds
- 📱 **Mobile Friendly**: Responsive layout that works on all devices
- 🧮 **Interactive Calculator**: Click buttons to select operations
- 📊 **Real-time Results**: Instant calculation results with error handling
- 📝 **Calculation History**: Track all your calculations
- 🎯 **Input Validation**: Smart input validation with helpful error messages
- ⚡ **Fast Performance**: Optimized for quick calculations

## Testing

Run the test suite to verify all functions work correctly:
```bash
python test_calculator.py
```

## Example Usage

### Web Application
- Open the web interface in your browser
- Click on operation buttons to select functions
- Enter values in the input fields
- View results instantly
- Check calculation history
- Clear history when needed

### Command Line Application
The calculator provides an interactive menu system where you can:
- Choose from different categories of mathematical operations
- Enter numbers and get results
- View your calculation history
- Handle errors gracefully with informative messages

## Error Handling

The calculator includes comprehensive error handling for:
- Division by zero
- Square root of negative numbers
- Invalid inputs for trigonometric functions
- Factorial of negative numbers
- And more...

## Requirements

- Python 3.6 or higher
- Flask 2.3.3 (for web application)
- No additional dependencies for command-line version

## File Structure

```
├── app.py                 # Flask web application
├── calculator.py          # Command-line calculator
├── test_calculator.py     # Test suite
├── run_calculator.py      # Startup script for web app
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface template
└── README.md             # This file
```
