from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, FileField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, EqualTo, Length, Email
from flask_wtf.file import FileAllowed


class RegisterForm(FlaskForm):
    username = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=3, max=150)]
    )
    email = EmailField(
        "Email",
        validators=[DataRequired(), Email()]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6, message="Password must be at least 6 characters long")]
    )
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo('password', message="Passwords must match")]
    )
    submit = SubmitField("Register")





class LoginForm(FlaskForm):
    email = EmailField(
        "Email",
        validators=[DataRequired(), Email()]
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )
    submit = SubmitField("Login")




class ItemForm(FlaskForm):
    title = StringField(
        "Title",
        validators=[DataRequired(), Length(min=3, max=200)]
    )
    description = TextAreaField(
        "Description",
        validators=[DataRequired(), Length(min=10)]
    )
    category = SelectField(
        "Category",
        choices=[("lost", "Lost"), ("found", "Found")],
        validators=[DataRequired()]
    )
    city = StringField(
        "City",
        validators=[DataRequired(), Length(min=2, max=100)]
    )
    image = FileField(
        "Image",
        validators=[FileAllowed(["jpg", "png", "jpeg"], "Only image files are allowed!")]
    )
    submit = SubmitField("Post")
