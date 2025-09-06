from flask import Flask, render_template, request, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = 'secret'

# Dummy NGO requests (simulate database/AI agent)
ngo_requests = [
    {"ngo": "Feeding Hope", "need": "10 meals", "location": "Downtown"},
    {"ngo": "HungerFree", "need": "20 lunch boxes", "location": "Uptown"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/donate', methods=['GET', 'POST'])
def donate():
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'food_type': request.form['food_type'],
            'quantity': request.form['quantity'],
            'location': request.form['location']
        }

         # 🔗 Relay webhook URL
        relay_webhook_url = 'https://hook.relay.app/api/v1/playbook/cmdxh317s0ipa0pm1h3gobw0c/trigger/-SH_LzRIeCtnAk5Tew_2DA'
        try:
            response = requests.post(relay_webhook_url, json=data)
            if response.status_code == 200:
                flash("Donation submitted. Awaiting NGO match.")
            else:
                flash(f"Error from Relay: {response.text}")
        except Exception as e:
            flash(f"Relay connection error: {str(e)}")

        return redirect(url_for('donate'))

    return render_template('donate.html')

@app.route('/requests')
def requests_view():
    return render_template('requests.html', requests=ngo_requests)

if __name__ == '__main__':
    app.run(debug=True)
