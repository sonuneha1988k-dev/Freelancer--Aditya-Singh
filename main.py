from flask import Flask, render_template, request
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sonuneha1988k@gmail.com'   # replace
app.config['MAIL_PASSWORD'] = 'puin ghqg opxv tizv'      # replace
app.config['MAIL_DEFAULT_SENDER'] = 'sonuneha1988k@gmail.com'

mail = Mail(app)   # ✅ fixed: don't overwrite app

@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/send', methods=['POST', 'GET'])   # ✅ fixed: allow POST for form data
def hire_massage():
    name = request.form.get("user_name")
    package = request.form.get("package")
    description = request.form.get("description")
    features = request.form.get("features")
    email = request.form.get("email-id")

    msg = Message("YOU ARE HIRED!",
                  recipients=["sonuneha1988k@gmail.com"])  # ✅ fixed: recipients must be a list
    msg.body = ("Hey Aditya! Somebody has hired you on your app Freelancers - Aditya Singh. Their details are:\n"
                f"Name: {name}\n"
                f"Package: {package}\n"
                f"Description: {description}\n"
                f"Features: {features}\n"
                f"Email: {email}")   # ✅ fixed: msg.body should be assigned, not called

    mail.send(msg)
    return render_template('index.html', response="We’ve informed Aditya of your request. After a few hours, you may receive a response email from him.")

if __name__ == '__main__':
    app.run(debug=True)
