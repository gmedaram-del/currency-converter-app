from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    converted = None
    if request.method == 'POST':
        amount = float(request.form['amount'])
        from_currency = request.form['from']
        to_currency = request.form['to']

        # Use ExchangeRate API (free, no key needed)
        url = f'https://api.exchangerate-api.com/v4/latest/{from_currency}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            rate = data['rates'].get(to_currency)
            if rate:
                converted = round(amount * rate, 2)
            else:
                converted = "Invalid target currency."
        else:
            converted = "Error fetching rates."
    return render_template('index.html', converted=converted)
    

if __name__ == '__main__':
    app.run(debug=True)
