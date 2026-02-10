from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from flask import jsonify


app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb+srv://user1:rayyan@cluster0.oqmselk.mongodb.net/?appName=Cluster0")
db = client["studentDB"]
collection = db["students"]

@app.route('/todo')
def todo():
    return render_template('todo.html')

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = {
        "itemName": request.form['itemName'],
        "itemDescription": request.form['itemDescription']
    }
    db.todo.insert_one(data)
    return "Item Added!"

@app.route('/api/students')
def get_students():
    students = list(collection.find({}, {"_id": 0}))
    return jsonify(students)

@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = {
            "name": request.form['name'],
            "email": request.form['email'],
            "course": request.form['course']
        }
        collection.insert_one(data)
        return redirect(url_for('success'))   # MUST redirect
    except Exception as e:
        return render_template('form.html', error=str(e))

@app.route('/success')
def success():
    return render_template('success.html')
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)

