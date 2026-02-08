from flask import render_template, request, redirect, session, url_for, abort
from app import app
import messages
import topics
import users
import visits
import likes

@app.route("/")
def index():
    visits.add_visit()
    messages_list = messages.get_list()
    visits_count = visits.get_counter()
    users_count = users.get_counter()
    user_is_admin = users.is_admin()
    topics_list = topics.get_list()
    return render_template("index.html", message_count=len(messages_list), messages=messages_list, visits_count=visits_count, users_count=users_count, user_is_admin=user_is_admin, topics=topics_list)

@app.route("/new")
def new():
    if users.user_id():
        topics_list = topics.get_list()
        user_is_admin = users.is_admin()
        if not topics_list:
            return render_template("error.html", message="No topics have been created yet. An administrator must create at least one topic before messages can be sent.")
        return render_template("new.html", topics=topics_list, user_is_admin=user_is_admin)
    else:
        return redirect("/")

@app.route("/topic")
def topic():
    # --- SECURE VERSION AGAINST UNAUTHORIZED ACCESS ---
    # user_is_admin = users.is_admin()
    # if users.user_id() and user_is_admin:
    #     return render_template("topic.html", user_is_admin=user_is_admin)

    # --- INSECURE VERSION VULNERABLE TO UNAUTHORIZED ACCESS ---
    # Only checks if the user is logged in, but not if they are an admin
    if users.user_id():
        return render_template("topic.html", user_is_admin=users.is_admin())
    
    else:
        return redirect("/")

@app.route("/send", methods=["POST"])
def send():
    # --- SECURE VERSION AGAINST CSRF ATTACKS ---
    # check_csrf_token()

    # --- INSECURE VERSION VULNERABLE TO CSRF ATTACKS ---
    # CSRF token is commented out and now vulnerable to CSRF attacks
    topic_name = request.form["topic_name"]
    content = request.form["content"]
    error_message = error_message_for_messagetext(content)
    if error_message:
        return render_template("error.html", message=error_message)
    if messages.send(content, topic_name):
        return redirect("/")
    else:
        return render_template("error.html", message="Error sending message")

@app.route("/create_topic", methods=["POST"])
def create_topic():
    # --- SECURE VERSION AGAINST CSRF ATTACKS ---
    # check_csrf_token()

    # --- INSECURE VERSION VULNERABLE TO CSRF ATTACKS ---
    # CSRF token is commented out and now vulnerable to CSRF attacks
    topic = request.form["topic"]
    error_message = error_message_for_topic(topic)
    if error_message:
        return render_template("error.html", message=error_message)
    if topics.create_topic(topic):
        return redirect("/")
    else:
        return render_template("error.html", message="Error creating topic")

@app.route("/like/<int:message_id>", methods=["POST"])
def like(message_id):
    likes.like(message_id)
    return redirect(url_for("index"))

@app.route("/search")
def search():
    query = request.args["query"]
    user_is_admin = users.is_admin()
    search_result = messages.search(query)
    return render_template("search.html", messages=search_result, user_is_admin=user_is_admin)

@app.route("/filter_by_topic")
def filter_by_topic():
    print(request.args["filter_by_topic"])
    topic = request.args["filter_by_topic"]
    if topic == "None":
        return redirect("/")
    user_is_admin = users.is_admin()
    filter_result = messages.filter_by_topic(topic)
    return render_template("search.html", messages=filter_result, user_is_admin=user_is_admin)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if users.login(username, password):
            return redirect("/")
        else:
            return render_template("error.html", message="Incorrect username or password")

@app.route("/logout")
def logout():
    users.logout()
    return redirect("/")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    if request.method == "POST":
        username = request.form["username"]
        password1 = request.form["password1"]
        password2 = request.form["password2"]
        admin = int(request.form["admin"])

        if password1 != password2:
            return render_template("error.html", message="Passwords do not match")

        error_message = error_message_for_username_password(username, password1)
        if error_message:
            return render_template("error.html", message=error_message)

        if users.register(username, password1, admin):
            return redirect("/")
        else:
            return render_template("error.html", message="Registration failed")


def error_message_for_username_password(username, password):
    if len(username) > 20 or len(password) > 20:
        return "Username and password can be at most 20 characters long"
    elif len(password) < 8:
        return "Password must be at least 8 characters long"
    elif len(username) < 1:
        return "Username must be at least 1 character long"
    else:
        return None

def error_message_for_messagetext(message):
    if len(message) > 1000:
        return "Message can be at most 1000 characters long"
    elif len(message) == 0:
        return "Empty message cannot be sent"
    else:
        return None

def error_message_for_topic(topic):
    if len(topic) > 30:
        return "Topic can be at most 30 characters long"
    elif len(topic) == 0:
        return "Empty topic cannot be created"
    else:
        return None

def check_csrf_token():
    if session["csrf_token"] != request.form["csrf_token"]:
        abort(403)
