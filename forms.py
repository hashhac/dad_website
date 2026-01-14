from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, TextAreaField
from wtforms.validators import DataRequired, URL, Email,Length, Regexp
from flask_ckeditor import CKEditorField

class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(),Length(max=50)])
    email = StringField("Email", validators=[DataRequired(), Email(),Length(max=254)])
    phone = StringField("Phone Number", validators=[Length(max=32)], render_kw={"placeholder": "Optional"})
    message = TextAreaField("Message", validators=[DataRequired(), Length(max=1400)])
    submit = SubmitField("Send")