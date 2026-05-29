from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Calculator API is Running!"

@app.route('/calculate', methods=['GET'])
def calculate():

    # Get values from URL
    num1 = request.args.get('num1', type=float)
    num2 = request.args.get('num2', type=float)
    operation = request.args.get('operation')

    # Check missing values
    if num1 is None or num2 is None or operation is None:
        return jsonify({
            "error": "Please provide num1, num2 and operation"
        })

    # Perform calculation
    if operation == 'add':
        result = num1 + num2

    elif operation == 'subtract':
        result = num1 - num2

    elif operation == 'multiply':
        result = num1 * num2

    elif operation == 'divide':
        if num2 == 0:
            return jsonify({
                "error": "Cannot divide by zero"
            })

        result = num1 / num2

    else:
        return jsonify({
            "error": "Invalid operation"
        })

    # Return result
    return jsonify({
        "num1": num1,
        "num2": num2,
        "operation": operation,
        "result": result
    })

if __name__ == '__main__':
    app.run(debug=True)