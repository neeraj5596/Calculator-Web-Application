from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        a = request.form.get('operand1', '').strip()
        b = request.form.get('operand2', '').strip()
        op = request.form.get('operation')
        try:
            x = float(a)
            y = float(b)
            if op == 'add':
                result = x + y
            elif op == 'sub':
                result = x - y
            elif op == 'mul':
                result = x * y
            elif op == 'div':
                if y == 0:
                    error = 'Division by zero'
                else:
                    result = x / y
            else:
                error = 'Unknown operation'
        except ValueError:
            error = 'Please enter valid numbers'
    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)
