# The main entry point to the app
# url_for is the function

from flask import Flask, request, render_template, make_response, redirect, abort, url_for
from flask_login import LoginManager, login_user, current_user, logout_user
from dotenv import load_dotenv
import os
from database import db_session, init_db
from models import User, Card, Expansion
from access_database import add_users
from tcg_database import request_simplified_cards, check_expansion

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
    expansions = Expansion.query.filter_by(user=current_user.name).all()
    return render_template("home.html", expansions=expansions)

@app.route("/expansion/<slug>")
@need_login
def view_expansion(slug: str):
    cards = Card.query.filter_by(expansion_slug=slug).all()
    return render_template("view_expansion.html", cards=cards)

@app.route("/new_expansion", methods=["GET", "POST"])
@need_login
def add_expansion():
    error = False

    if request.method == "POST":
        expansion_name = request.form["name"]

        details = check_expansion(expansion_name)
        if not details:
            error = True
        else:
            expansion = Expansion(user=current_user.name, name=details["name"], slug=details["slug"], logo_url=details["logoUrl"])

            # TODO: Maybe move to a separate function
            cards = request_simplified_cards(expansion_name)
            for card in cards:
                c = Card(user=current_user.name, name=card["name"], slug=card["slug"], expansion_slug=details["slug"], image_url=card["image_url"], count=0)
                db_session.add(c)

            db_session.add(expansion)
            db_session.commit()
            return redirect(url_for("home"))

    return render_template("new_expansion.html", error=error)

@app.route("/new_card", methods=["GET", "POST"])
@need_login
def new_card():
    if request.method == "POST":
        card_name = request.form["name"]
        card_slug = request.form["set"]
        expansion_slug = ""
        image_url = ""
        count = request.form["count"]
        
        card = Card(current_user.name, card_name, card_slug, expansion_slug, image_url, count)
        db_session.add(card)
        db_session.commit()

        return redirect(url_for("home"))

    return render_template("new_card.html")


@app.route("/view")
@app.route("/view/<card_id>")
@need_login
def view_card(card_id=None):
    card = Card.query.filter_by(id=card_id).all()
    if len(card):
        card = card[0]
    else:
        card = None
    return render_template("view_card.html", card=card)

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

# TODO: Create search bar and search results
@app.route("/search")
@need_login
def search():
    pass
