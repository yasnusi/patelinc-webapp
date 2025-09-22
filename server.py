import os
from flask import Flask, render_template, url_for, send_from_directory, request, redirect

app = Flask(__name__)

@app.route("/")
@app.route("/index.html")
def hello_world():
    return render_template("index.html")

@app.route("/<string:page_name>")
def html_page(page_name):
    return render_template(page_name)

def write_to_file(data):
    with open("database.txt", mode="a") as database:
        email = data["email"]
        firstname = data["firstname"]
        lastname = data["lastname"]
        reason = data["Reason"]
        file = database.write(f"\n{email},{firstname},{lastname}")



@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
                               'ip.ico', mimetype='image/vnd.microsoft.icon')

@app.route('/submit_form', methods=['POST', 'GET'])
def submit():
    if request.method == 'POST':
        data = request.form.to_dict()
        print(data)
        write_to_file(data)
#if valid_login(request.form['username'],
                       #request.form['password']):
            #return log_the_user_in(request.form['username'])
        #else:
            #error = 'Invalid username/password'
    # the code below is executed if the request method
    # was GET or the credentials were invalid
    return redirect("/thankyou.html")
#@app.route("/onecolumn.html")
#def onecolumn():
 #   return render_template("onecolumn.html")

#@app.route("/threecolumn.html")
#def threecolumn():
 #   return render_template("threecolumn.html")

#@app.route("/twocolumn1.html")
#def twocolumn1():
 #   return render_template("twocolumn1.html")

#@app.route("/twocolumn2.html")
#def twocolumn2():
 #   return render_template("twocolumn2.html")
