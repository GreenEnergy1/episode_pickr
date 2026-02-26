from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")

class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=25)])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Register")

class ShowForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    seasons = IntegerField("Seasons", validators=[DataRequired()])
    episodes_per_season = IntegerField("Episodes per Season", validators=[DataRequired()])
    submit = SubmitField("Add Show")
