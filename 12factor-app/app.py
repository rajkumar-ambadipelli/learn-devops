#This is python example for understanding this 12factor apps

from flask import flask
app = Flask(__name__)

@app.route('/')
def welcomeToLearningDevOps():
    return "Welcome to Learning DevOps!!!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)