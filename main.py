from datetime import date
import bleach
import datetime

import secrets
from flask import Flask, abort, render_template, redirect, url_for, flash, request
from flask_bootstrap import Bootstrap5
from flask_ckeditor import CKEditor
from flask_gravatar import Gravatar
from flask_login import UserMixin, login_user, LoginManager, current_user, logout_user
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship, DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Text
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import dotenv 
from forms import ContactForm
import os
from send_email import send_email


dotenv.load_dotenv()
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY")
ckeditor = CKEditor(app)
Bootstrap5(app)

year = date.today().year

@app.route('/')
def home():
    return render_template("index.html", year=year)


@app.route('/about')
def about():
    return render_template("about.html", year=year)

@app.route('/contact', methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        raw_name = form.name.data
        name = raw_name.strip()
        raw_email = form.email.data
        email = raw_email.strip().lower()
        raw_message = form.message.data
        stripped_message = raw_message.strip()
        allowed_tags = ['p', 'br', 'strong', 'em', 'u', 'ol', 'ul', 'li', 'a']
        allowed_attrs = {'a': ['href', 'rel']}
        clean_message = bleach.clean(stripped_message, tags=allowed_tags, attributes=allowed_attrs)
        success = send_email(name, email, clean_message)
        if not success:
            flash("An error occurred while sending your message. Please try again later. In the mean time please contact me directly at my email address. On the about page.", 'danger')
            return redirect(url_for('contact'))
        flash("Message sent successfully!", 'success')
        return redirect(url_for('message_sent'))
    return render_template("contact.html", form=form, year=year)

@app.route('/message_sent')
def message_sent():
    return render_template("message_sent.html", year=year)



@app.route("/privacy")
def privacy():
    return render_template("privacy.html", year=year)

@app.route("/terms")
def terms():
    return render_template("terms.html", year=year)

if __name__ == "__main__":
    app.run(debug=True, port=5001)