from flask import Flask, render_template, request

# The Flask application object
app = Flask(__name__)

# --- Python-driven Backend Function (Requirement 3: Unit Conversion) ---
def convert_celsius_to_fahrenheit(celsius):
    """Converts a temperature from Celsius to Fahrenheit."""
    # Formula: F = (C * 9/5) + 32
    fahrenheit = (celsius * 9/5) + 32
    return round(fahrenheit, 2)


# --- Flask Route for Frontend (Requirement 2: Handles the main page) ---
@app.route('/')
def home():
    # Renders the index.html file found in the 'templates' folder
    return render_template('index.html')


# --- Flask Backend Route (Requirement 2 & 3 Integration) ---
# This route handles the form submission from the index.html
@app.route('/convert', methods=['POST'])
def convert():
    try:
        # 1. Retrieve the input from the HTML form using the 'name' attribute 'celsius_temp'
        celsius_str = request.form['celsius_temp']

        # 2. Convert the string input to a number
        celsius_value = float(celsius_str)

        # 3. Call the backend function
        fahrenheit_value = convert_celsius_to_fahrenheit(celsius_value)

        # 4. Return the result to the user
        return f"""
        <h1>Conversion Result</h1>
        <p>{celsius_value}°C is equal to <strong>{fahrenheit_value}°F</strong>.</p>
        <p><a href='/'>Convert another temperature</a></p>
        """

    except ValueError:
        # Handle cases where the user enters non-numeric text
        return """
        <h1>Error</h1>
        <p>Invalid input. Please enter a valid number for Celsius.</p>
        <p><a href='/'>Go back</a></p>
        """
    except Exception as e:
        return f"An unexpected error occurred: {e}"