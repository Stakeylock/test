from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('registration_form.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    return f"Thank you for registering, {name}! Confirmation sent to {email}."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
