from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key

# Simulated accounts database
accounts = {
    '1234': {'balance': 1000.0, 'name': 'John Doe'},
    '5678': {'balance': 500.0, 'name': 'Jane Smith'}
}

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        pin = request.form['pin']
        if pin in accounts:
            session['user'] = pin
            return redirect(url_for('menu'))
        else:
            return render_template('login.html', error='Invalid PIN')
    return render_template('login.html')

@app.route('/menu')
def menu():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('menu.html')

@app.route('/balance')
def balance():
    if 'user' not in session:
        return redirect(url_for('login'))
    bal = accounts[session['user']]['balance']
    return render_template('balance.html', balance=bal)

@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    if 'user' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            if amount <= 0:
                return render_template('withdraw.html', error='Amount must be positive')
            if amount > accounts[session['user']]['balance']:
                return render_template('withdraw.html', error='Insufficient funds')
            accounts[session['user']]['balance'] -= amount
            return redirect(url_for('menu'))
        except ValueError:
            return render_template('withdraw.html', error='Invalid amount')
    return render_template('withdraw.html')

@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    if 'user' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            if amount <= 0:
                return render_template('deposit.html', error='Amount must be positive')
            accounts[session['user']]['balance'] += amount
            return redirect(url_for('menu'))
        except ValueError:
            return render_template('deposit.html', error='Invalid amount')
    return render_template('deposit.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)