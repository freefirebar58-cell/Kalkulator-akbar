from flask import Flask, render_template, request
import os

app = Flask(__name__, static_folder='static')

@app.route('/', methods=['GET','POST'])
def index():
    result = None
    expression = ''
    if request.method == 'POST':
        expression = request.form.get('expression', '')
        allowed_chars = '0123456789+-*/(). '
        if all(c in allowed_chars for c in expression):
            try:
                result = eval(expression)
            except Exception:
                result = 'Error'
        else:
            result = 'Invalid'
    return render_template('index.html', result=result, expression=expression)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
