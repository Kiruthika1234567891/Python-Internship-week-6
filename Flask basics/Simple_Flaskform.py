#________Create a Flask form that takes a name as input and displays “Welcome, {name}”.__________

from flask import Flask, request, render_template_string  

my_FormApp = Flask(__name__)  

@my_FormApp.route("/", methods=["GET", "POST"])  
def home():  
    if request.method == "POST":  
        name = request.form["username"]  
        return render_template_string("<h1>Welcome, {{name}}!</h1>", name=name)  
    return render_template_string("""  
        <form method="POST">  
            Enter your name: <input type="text" name="username">  
            <input type="submit" value="Submit">  
        </form>  
    """)  

if __name__ == "__main__":  
    my_FormApp.run(debug=True)  


