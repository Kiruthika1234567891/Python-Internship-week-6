# ____Create a Flask app with a “Hello World” page.______

from flask import Flask

my_Homepage = Flask(__name__)

@my_Homepage.route("/")
def hello_world():
    return "Hello World!"

if __name__ == "__main__":
    my_Homepage.run(debug=True)


