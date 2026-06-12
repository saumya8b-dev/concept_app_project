from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
#establish connectivity with sql
import mysql.connector

conn = mysql.connector.connect(host="localhost",
    user="root",
    password="",
    database="bridgexi")

cursor = conn.cursor()






app = Flask(__name__)
app.secret_key = 'flaskisfun123!@#secure'
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/login", methods = ['GET', 'POST'])
def login():
         msg = ''
         flag = False
         if request.method == 'POST':
             username = request.form['username']
             password = request.form['password']
             
             email = request.form.get('email')
             cursor.execute("SELECT * FROM users WHERE username = %s AND email = %s", (username,email))
             user = cursor.fetchone()
             
             if user and check_password_hash(user[1], password):
                 session['username'] = user[0]
                 session['email'] = user[2]
                 return redirect(url_for("dashboard"))
             else:
                 msg = 'invalid credentials'
         return render_template("login.html", msg = msg)



@app.route("/signup", methods = ['GET', 'POST'])
def signup():
            
         message = ""
         if request.method == 'POST':
             username = request.form['username']
             password = request.form['password']
             cpassword = request.form['cpassword']
             email = request.form.get('email')
             hashed_password = generate_password_hash(password)
             
             try:
                if password == cpassword:
                     query = "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)"
                     values = (username, email, hashed_password)
                     cursor.execute(query, values)
                     conn.commit()
                else:
                    return render_template("signup.html", message = "passwords do not match!" )
                    
             except mysql.connector.IntegrityError as e:
                if "Duplicate entry" in str(e):
                    message = "Email or username already exists!"
                else:
                    message = "Something went wrong."
             
             
              

         return render_template("signup.html", message = message )


        #user = session.get('username')



@app.route("/dashboard")
def dashboard():
    
    if 'username' not in session:
        return redirect(url_for("login"))
        
    return render_template("dashboard.html")
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))
@app.route("/profile")
def profile():
    
    return render_template("profile.html")


if __name__ == "__main__":
    app.run(debug=True)

