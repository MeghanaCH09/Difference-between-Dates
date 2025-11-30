from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')

def home():
    return render_template("index.html", difference=None, error=None)

@app.route('/difference', methods=['POST'])

def difference():
    try:
        date1 = request.form['date1']
        date2 = request.form['date2']

        d1 = datetime.strptime(date1, "%Y-%m-%d")
        d2 = datetime.strptime(date2, "%Y-%m-%d")

        difference = abs((d2-d1).days)

        difference = f"Difference between the two dates is: {difference} days"

        return render_template("index.html", difference=difference, error=None)
    except ValueError:
        return render_template("index.html", age=None, error="Please select valid dates")

if __name__ == "__main__":
    app.run(debug=True)