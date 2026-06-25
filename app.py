from flask import Flask, render_template, request
from flask_mail import Mail, Message
from dotenv import load_dotenv
import os 

load_dotenv()

app = Flask(__name__)

#Email Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

mail = Mail(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    service = request.form.get('service')
    message = request.form.get('message')

    msg = Message(
        subject='New Contact Form Submission - Cephas Property Solutions',
        recipients=['tech.projects2103@gmail.com'],
        body=f'''
        Name: {name}
        Email: {email}
        Phone: {phone}
        Service: {service}
        Message: {message}
                '''
    )
    mail.send(msg)
    return render_template('thank_you.html')


if __name__=='__main__':
    app.run(debug=True)