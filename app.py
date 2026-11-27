from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello Shirisha!</h1><p>My Day 1 Python Flask App is Working!</p>"

if __name__ == '__main__':
    app.run(debug=True)
