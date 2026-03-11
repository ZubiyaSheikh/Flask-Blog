from flask import Flask, render_template, request,session,redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
import os
import json

local_server=True
with open('config.json', 'r',encoding='utf-8') as c:
    params = json.load(c)["params"]

app = Flask(__name__)
app.secret_key="your_secret_key"
if local_server:
    app.config['SQLALCHEMY_DATABASE_URI'] = params['local_uri']
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = params['sqlite_uri']


db_path = r"C:/Users/Zubiya Tabassum/OneDrive/Desktop/databases/codingJourney.sqlite"
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)


class Contact(db.Model):
    srno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(30), nullable=False)
    phone_num = db.Column(db.String(12), nullable=False)
    msg = db.Column(db.String(120), nullable=False)

class Posts(db.Model):
    srno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(40), nullable=False)
    content = db.Column(db.Text(120), nullable=False)
    date = db.Column(db.String(12), nullable=False)
    slug = db.Column(db.String(20), nullable=False)
    img_file = db.Column(db.String(25), nullable=False)
    tagline = db.Column(db.Text(70), nullable=True)

# Create tables once at startup
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    posts=Posts.query.filter_by().all()[0:params['no_of_posts']]
    return render_template('index.html', params=params, posts=posts)

@app.route('/about')
def about():
    return render_template('about.html', params=params)

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
         if request.method=='POST':
             pass
         else:
             return render_template('login.html', params=params)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')

        entry = Contact(name=name, email=email, phone_num=phone, msg=message)
        db.session.add(entry)
        db.session.commit()

        flash("Message sent successfully!", "success")
        redirect(url_for('contact'))

    return render_template('contact.html', params=params)

@app.route('/post/<string:post_slug>',methods=['GET'])
def post_route(post_slug):
    post = Posts.query.filter_by(slug=post_slug).first()
    return render_template('post.html', params=params, post=post)


if __name__ == "__main__":
    app.run(debug=True)
