from flask import Flask

app = Flask(__name__)


@app.route('/square/<int:number>')
def square(number):
    result = number * number
    return f"The square of {number} is {result}"

@app.route('/api/status')
def status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }

@app.route('/add/<int:num1>/<int:num2>')
def add(num1, num2):
    total = num1 + num2
    return f"{num1} + {num2} = {total}"

if __name__ == '__main__':
    app.run(debug=True)
    
    