from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample courses and services
courses = [
    {"id": 1, "name": "Automation Testing with Selenium", "price": 16999},
    {"id": 2, "name": "Only Automation Testing", "price": 9999},
    {"id": 3, "name": "Automation Testing in Java", "price": 16999},
    {"id": 3, "name": "Automation Testing in Python", "price": 16999}

]

services = [
    "Training on Automation Testing",
    "Automation Testing in java",
    "Project Support",
    "Job Placement Assistance on Testing and Devops",
    "Internship Programs on Testing",
]

payment_info = {
    "upi_id": "8985256492@ybl",
    "phone_number": "+91-8985256492",
    "Name": "METTA SURESH"
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/courses')
def courses_page():
    return render_template('courses.html', courses=courses)


@app.route('/services')
def services_page():
    return render_template('services.html', services=services)


@app.route('/register/<int:course_id>', methods=["GET", "POST"])
def register(course_id):
    course = next((c for c in courses if c["id"] == course_id), None)
    if not course:
        return "Course not found", 404

    if request.method == "POST":
        name = request.form['name']
        phone = request.form['phone']
        return render_template("thankyou.html", name=name, course=course, payment=payment_info)

    return render_template('register.html', course=course)


if __name__ == '__main__':
    app.run(debug=True)
