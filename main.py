from flask import Flask, render_template, request
from datetime import date

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate():
    difference = None
    if request.method == 'POST':
        # Getting inputs and converting to integers
        dt1 = int(request.form.get('dt1'))
        m1 = int(request.form.get('m1'))
        year1 = int(request.form.get('year1'))

        dt2 = int(request.form.get('dt2'))
        m2 = int(request.form.get('m2'))
        year2 = int(request.form.get('year2'))

        # Creating date objects
        n1 = date(year1, m1, dt1)
        n2 = date(year2, m2, dt2)

        # Calculating the difference in days
        delta = n2 - n1
        difference = delta.days

    return render_template('index.html', difference=difference)

if __name__ == '__main__':
    app.run(debug=True)
