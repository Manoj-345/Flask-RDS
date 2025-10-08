from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

# RDS MySQL connection details
db = pymysql.connect(
    host="your-rds-endpoint.amazonaws.com",
    user="admin",
    password="yourpassword",
    database="flaskdb"
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add_user():
    name = request.form['name']
    email = request.form['email']
    
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
    db.commit()
    
    return "Data added successfully! <a href='/view'>View Data</a>"

@app.route('/view')
def view():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()
    return render_template('view.html', data=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
