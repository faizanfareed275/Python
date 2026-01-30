from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy # to initialize the SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# now we will give a string to config it
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db =  SQLAlchemy(app)


# Now we will create a Schema
class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(200), nullable = False)
    desc = db.Column(db.String(200), nullable = False)
    date_created = db.Column(db.DateTime, default = datetime.utcnow)

    def __repr__(self) -> set:
        return f"{self.sno} - {self.title} - {self.desc}"



# @app.route("/")
# def hello_world():
#     return "<p>Hello, World!</p>"

# to render html template 
@app.route("/")
def index():
    todo = Todo(title = 'First Todo', desc = 'This is first todo description')
    db.session.add(todo)
    db.session.commit()
    return render_template('index.html')

# For product Page
@app.route("/products")
def products():
    return "<p>This is product Page</p>"

if __name__ == "__main__":
    app.run(debug = True, port = 8000)