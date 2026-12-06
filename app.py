
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():

    emp_id = request.form['emp_id']
    name = request.form['name']

    salary = float(request.form['salary'])
    hra = float(request.form['hra'])
    pf = float(request.form['pf'])
    tax = float(request.form['tax'])

    gross = salary + hra
    deductions = pf + tax
    net = gross - deductions

    return f"""
    <h1>Employee Payslip</h1>
    Employee ID: {emp_id}<br>
    Employee Name: {name}<br>
    Gross Salary: Rs. {gross}<br>
    Total Deductions: Rs. {deductions}<br>
    <h2>Net Salary: Rs. {net}</h2>
    <a href="/">Back to Home</a>
    """

if __name__ == '__main__':
    app.run(debug=True)

