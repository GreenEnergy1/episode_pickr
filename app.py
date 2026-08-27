import random
from datetime import datetime
from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from config import Config
from models import db, User, Show, History, Favorite
from forms import LoginForm, RegisterForm, ShowForm

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"

@app.context_processor
def inject_current_year():
    return {"current_year": datetime.now().year}

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.before_request
def create_tables():
    db.create_all()

@app.route("/")
def index():
    shows = Show.query.order_by(Show.title.asc()).all()
    return render_template("index.html", shows=shows)

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        hashed_pw = generate_password_hash(form.password.data)

        # check if this is the first user
        existing_users = User.query.count()
        role = "admin" if existing_users == 0 else "user"

        new_user = User(username=form.username.data, password=hashed_pw, role=role)
        db.session.add(new_user)
        db.session.commit()

        flash(f"Registration successful. You are registered as {role}.", "success")
        return redirect(url_for("login"))
    return render_template("register.html", form=form)

@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for("dashboard"))
        flash("Invalid login", "danger")
    return render_template("login.html", form=form)



@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    shows = Show.query.all()
    return render_template("dashboard.html", shows=shows)

@app.route("/picker")
@login_required
def picker():
    requested_show = request.args.get("show")
    requested_season = request.args.get("season", type=int)
    requested_episode = request.args.get("episode", type=int)
    if requested_show:
        shows = Show.query.filter_by(title=requested_show).all()
        if not shows:
            flash("Show not found.", "warning")
            return redirect(url_for("favorites"))
    else:
        shows = Show.query.all()

    if not shows:
        flash("No shows available", "warning")
        return redirect(url_for("dashboard"))

    if (requested_season is None) != (requested_episode is None):
        flash("Both season and episode are required.", "warning")
        return redirect(url_for("dashboard"))

    watched = {
        (record.show_title, record.season, record.episode)
        for record in History.query.filter_by(user_id=current_user.id).all()
    }
    unwatched_episodes = [
        (show, season, episode)
        for show in shows
        for season in range(1, show.seasons + 1)
        for episode in range(1, show.episodes_per_season + 1)
        if (show.title, season, episode) not in watched
    ]

    if requested_season is not None:
        show = shows[0]
        selected_episode = (show.title, requested_season, requested_episode)
        if not (
            1 <= requested_season <= show.seasons
            and 1 <= requested_episode <= show.episodes_per_season
        ):
            flash("That episode does not exist.", "warning")
            return redirect(url_for("dashboard"))
        if selected_episode in watched:
            flash("You have already watched that episode.", "info")
            return redirect(url_for("dashboard"))
        season, episode = requested_season, requested_episode
    else:
        if not unwatched_episodes:
            flash("You have watched every available episode for this selection.", "info")
            return redirect(url_for("favorites" if requested_show else "dashboard"))

        show, season, episode = random.choice(unwatched_episodes)

    history = History(user_id=current_user.id, show_title=show.title, season=season, episode=episode)
    db.session.add(history)
    db.session.commit()

    return render_template("picker.html", show=show.title, season=season, episode=episode)

@app.route("/history")
@login_required
def history():
    records = History.query.filter_by(user_id=current_user.id).all()
    return render_template("history.html", records=records)

@app.route("/favorites")
@login_required
def favorites():
    favs = Favorite.query.filter_by(user_id=current_user.id).all()
    return render_template("favorites.html", favorites=favs)

@app.route("/add_favorite/<title>")
@login_required
def add_favorite(title):
    existing = Favorite.query.filter_by(
        user_id=current_user.id, show_title=title
    ).first()
    if existing:
        flash("That show is already in your favorites.", "info")
        return redirect(url_for("favorites"))

    fav = Favorite(user_id=current_user.id, show_title=title)
    db.session.add(fav)
    db.session.commit()
    return redirect(url_for("favorites"))

@app.route("/remove_favorite/<title>")
@login_required
def remove_favorite(title):
    fav = Favorite.query.filter_by(user_id=current_user.id, show_title=title).first()
    if fav:
        db.session.delete(fav)
        db.session.commit()
        flash("Removed from favorites.", "success")
    else:
        flash("Favorite not found.", "danger")
    return redirect(url_for("favorites"))

@app.route("/shows", methods=["GET", "POST"])
@login_required
def shows():
    if current_user.role not in ["dev", "admin"]:
        flash("Unauthorized", "danger")
        return redirect(url_for("dashboard"))

    form = ShowForm()
    if form.validate_on_submit():
        show = Show(title=form.title.data, seasons=form.seasons.data, episodes_per_season=form.episodes_per_season.data)
        db.session.add(show)
        db.session.commit()
        return redirect(url_for("shows"))

    shows = Show.query.all()
    return render_template("shows.html", form=form, shows=shows)

@app.route("/users")
@login_required
def users():
    if current_user.role != "admin":
        flash("Unauthorized", "danger")
        return redirect(url_for("dashboard"))
    users = User.query.all()
    return render_template("users.html", users=users)

@app.route("/remove_history/<int:history_id>")
@login_required
def remove_history(history_id):
    record = History.query.get_or_404(history_id)
    if record.user_id == current_user.id:
        db.session.delete(record)
        db.session.commit()
        flash("History entry removed.", "success")
    else:
        flash("Unauthorized action.", "danger")
    return redirect(url_for("history"))

@app.route("/edit_show/<int:show_id>", methods=["GET", "POST"])
@login_required
def edit_show(show_id):
    show = Show.query.get_or_404(show_id)
    form = ShowForm(obj=show)
    if form.validate_on_submit():
        show.title = form.title.data
        show.seasons = form.seasons.data
        show.episodes_per_season = form.episodes_per_season.data
        db.session.commit()
        flash("Show updated successfully.", "success")
        return redirect(url_for("shows"))
    return render_template("edit_show.html", form=form, show=show)

# Promote user to admin
@app.route("/promote_user/<int:user_id>")
@login_required
def promote_user(user_id):
    if current_user.role != "admin":
        flash("Unauthorized.", "danger")
        return redirect(url_for("users"))
    user = User.query.get_or_404(user_id)
    if user.role != "admin":
        user.role = "admin"
        db.session.commit()
        flash(f"{user.username} promoted to admin.", "success")
    return redirect(url_for("users"))

# Demote admin to user (cannot demote self)
@app.route("/demote_user/<int:user_id>")
@login_required
def demote_user(user_id):
    if current_user.role != "admin":
        flash("Unauthorized.", "danger")
        return redirect(url_for("users"))
    user = User.query.get_or_404(user_id)
    if user.role == "admin":
        if user.id == current_user.id:
            flash("You cannot demote yourself.", "warning")
        else:
            user.role = "user"
            db.session.commit()
            flash(f"{user.username} demoted to user.", "success")
    else:
        flash("User is not an admin.", "info")
    return redirect(url_for("users"))

# Delete user (with option to keep data)
@app.route("/delete_user/<int:user_id>", methods=["POST"])
@login_required
def delete_user(user_id):
    if current_user.role != "admin":
        flash("Unauthorized.", "danger")
        return redirect(url_for("users"))
    user = User.query.get_or_404(user_id)
    keep_data = "keep_data" in request.form
    if not keep_data:
        # Remove all related data
        History.query.filter_by(user_id=user.id).delete()
        Favorite.query.filter_by(user_id=user.id).delete()
    db.session.delete(user)
    db.session.commit()
    flash(f"User {user.username} deleted.", "success")
    return redirect(url_for("users"))

if __name__ == "__main__":
    from waitress import serve

    serve(app, host="0.0.0.0", port=5000)
