# FLASK
# Importing flask
from flask import Flask, render_template,request,redirect,url_for
from db import fetch_students, search_student,add_student
# import db

# Create flask application

app = Flask (__name__) 

# Home page route
@app.route("/")
def home():
    return render_template('index.html')

# Teachers route
@app.route("/teachers")
def teacher():
    return render_template('teacher.html')

# Department route
@app.route("/departments")
def department():
    return render_template('department.html')

# # Students route
@app.route("/students")
def student():
    students = fetch_students()
    return render_template('student.html', students = students)

# Search student route

@app.route("/search", methods = ['POST'])
def search():
    name = request.form['student_name']
    results = search_student(name)
    
    return render_template("index.html", results = results)

# Add student
@app.route("/add", methods = ['GET','POST'])
def insert_student():
    if request.method == 'POST':
        name = request.form['name']
        department_id = request.form['department_id']
        add_student(name,department_id)
        return redirect(url_for('student'))

    return render_template('add.html')
    
 
# Course route
@app.route("/courses")
def course():
    return render_template('course.html')
# Enrollment route
@app.route("/enrollments")
def enrollment():
    return render_template('enrollment.html')
# Results route
@app.route("/results")
def result():
    return render_template('result.html')







# Run app

if __name__ == "__main__":
    app.run(debug=True)

