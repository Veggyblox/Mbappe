from flask import Flask, render_template, request

app = Flask(__name__)

# Route for the input form
@app.route('/')
def index():
    return render_template('index.html')

# Route to process form data and display the resume
@app.route('/generator', methods=['POST', 'GET'])
def generator():
    if request.method == 'POST':
        # Retrieve form data submitted by the user
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        summary = request.form.get('summary')
        skills = request.form.get('skills')
        experience = request.form.get('experience')
        education = request.form.get('education')

        # Pass variables to the resume HTML template
        return render_template(
            'resume.html',
            name=name,
            email=email,
            phone=phone,
            summary=summary,
            skills=skills,
            experience=experience,
            education=education
        )
    
    # If accessed directly via GET, redirect back to the home form
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
