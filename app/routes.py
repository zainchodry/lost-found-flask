from flask import Blueprint, render_template, request, url_for, flash, redirect, current_app
from flask_login import login_user, logout_user, login_required, current_user
from app.forms import *
from .models import *
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from app.utils import find_matches
from datetime import datetime

main = Blueprint("main", __name__)




@main.route("/")
def home():
    lost_items = Item.query.filter_by(category="lost").order_by(Item.date_posted.desc()).all()
    found_items = Item.query.filter_by(category="found").order_by(Item.date_posted.desc()).all()
    return render_template("home.html", lost_items=lost_items, found_items=found_items)




@main.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        try:
            if User.query.filter_by(email=form.email.data).first():
                flash("Email already exists", "danger")
                return redirect(url_for("main.register"))

            if len(form.password.data) < 8:
                flash("Password must be at least 8 characters long", "danger")
                return redirect(url_for("main.register"))

            if form.password.data != form.confirm_password.data:
                flash("Passwords must match", "danger")
                return redirect(url_for("main.register"))

            user = User(
                username=form.username.data,
                email=form.email.data,
                password=generate_password_hash(form.password.data)
            )
            db.session.add(user)
            db.session.commit()
            flash("Account created successfully", "success")
            return redirect(url_for("main.login"))
            
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"Registration error: {str(e)}")
            flash("Error creating account. Please try again.", "danger")
    
    return render_template("register.html", form=form)

@main.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        try:
            user = User.query.filter_by(email=form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                flash("Successfully logged in", "success")
                return redirect(url_for("main.home"))
            flash("Invalid credentials", "danger")
        except Exception as e:
            current_app.logger.error(f"Login error: {str(e)}")
            flash("Error during login. Please try again.", "danger")
            
    return render_template("login.html", form=form)

@main.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You logged out successfully", "info")
    return redirect(url_for("main.login"))

@main.route("/post/lost", methods=["GET", "POST"])
@login_required
def post_lost():
    form = ItemForm()
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            f = form.image.data
            filename = secure_filename(f.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            f.save(filepath)
        item = Item(
            title=form.title.data,
            description=form.description.data,
            category=form.category.data,
            city=form.city.data,
            image=filename,
            user_id=current_user.id
        )
        db.session.add(item)
        db.session.commit()
        flash("Lost item posted!", "success")
        return redirect(url_for("main.home"))
    return render_template("post_lost.html", form=form)

@main.route("/post/found", methods=["GET", "POST"])
@login_required
def post_found():
    form = ItemForm()
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            f = form.image.data
            filename = secure_filename(f.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            f.save(filepath)
        item = Item(
            title=form.title.data,
            description=form.description.data,
            category=form.category.data,
            city=form.city.data,
            image=filename,
            user_id=current_user.id,
            date_posted=datetime.utcnow()
        )
        db.session.add(item)
        db.session.commit()
        flash("Found item posted!", "success")
        return redirect(url_for("main.home"))
    return render_template("post_found.html", form=form)




@main.route("/matches/<int:item_id>")
@login_required
def matches(item_id):
    item = Item.query.get_or_404(item_id)
    matched_items = find_matches(item)
    return render_template("matches.html", item=item, matches=matched_items)