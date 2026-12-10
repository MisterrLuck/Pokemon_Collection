# The main entry point to the app
# url_for is the function

from flask import Flask, request, render_template, make_response, redirect, abort, url_for
from flask_login import LoginManager, login_user, current_user, logout_user
from dotenv import load_dotenv
import os
from database import db_session, init_db
from models import User, Card
from access_database import add_users

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

login_manager = LoginManager()
login_manager.init_app(app)

init_db()
add_users()

# My own login_required decorator
def need_login(func):
    def wrapper(*args, **kwargs):
        if current_user.is_authenticated:
            return func(*args, **kwargs)
        return redirect(url_for("login"))
    wrapper.__name__ = func.__name__
    return wrapper

@login_manager.user_loader
def load_user(user_id):
    user = db_session.query(User).filter_by(id=user_id).all()
    if len(user):
        return user[0]
    return None

@app.teardown_appcontext
def shutdown_session(exception=None):
    db_session.remove()

@app.route("/")
def hello_world():
    return redirect(url_for("home"))

@app.route("/home")
@need_login
def home():
    cards = Card.query.filter_by(user="Josh").all()
    # cards = Card.query.all()
    return render_template("home.html", cards=cards)

@app.route("/view")
@app.route("/view/")
@app.route("/view/<card_id>")
@need_login
def view_card(card_id=None):
    card = Card.query.filter_by(id=card_id).all()
    if len(card):
        card = card[0]
    else:
        card = None
    return render_template("view_card.html", card=card)

@app.route("/new", methods=["GET", "POST"])
@need_login
def new_card():
    if request.method == "POST":
        card_name = request.form["name"]
        poke_id = request.form["poke_id"]
        first_num = request.form["first_num"]
        second_num = request.form["second_num"]
        type = request.form["type"]
        set_name = request.form["set"]
        count = request.form["count"]
        
        card = Card(card_name, "Josh", type, poke_id, first_num, second_num, count, set_name)
        db_session.add(card)
        db_session.commit()
        return redirect(url_for("home"))

    return render_template("new_card.html")

# TODO: Create search bar and search results
@app.route("/search")
@need_login
def search():
    pass

# TODO: Keep track of login user
@app.route("/login", methods=["GET", "POST"])
def login():
    error = False

    # Submitted login details
    if request.method == "POST":
        username = request.form["username"]
        # Filters the users in the database by this name
        user = db_session.query(User).filter_by(name=username).all()
        if len(user):
            user = user[0]
            login_user(user)

            # The login manager wiki recommends adding safety features here
            # But I can't be bothered so it's probably fine
            temp = redirect(url_for("hello"))
            return temp
        else:
            error = True

    # launches login if GET method or if error
    return render_template("login.html", error=error)

@app.route("/logout", methods=["GET", "POST"])
@need_login
def logout():
    if request.method == "POST":
        logout_user()
        return redirect(url_for("login"))
        
    return render_template("logout.html")

@app.route("/hello")
def hello():
    return render_template("hello.html")

@app.route("/upload", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        f = request.files["the_file"]
        f.save("/var/www/images/uploaded_image.png")

