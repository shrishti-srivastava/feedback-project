from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
feedback_list = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form['name']
        course = request.form['course']
        comments = request.form['comments']
        feedback_list.append({'name': name, 'course': course, 'comments': comments})
        return redirect(url_for('thank_you'))
    return render_template('feedback.html')

@app.route('/thankyou')
def thank_you():
    
    return render_template('thankyou.html')

@app.route('/admin')
def admin():
    return render_template('admin.html', feedbacks=feedback_list)

if __name__ == '__main__':
    app.run(debug=True)
