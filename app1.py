from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('diii1.html')
@app.route('/submit',methods=['POST'])
def submit():
    name=request.form['name']
    email=request.form['email']
    phonenumber=request.form['phonenumber']
    return f"Hello {name},your email is {email},your phonenumber is{number}" 

if __name__== '__main__':
    app.run(debug=True) 