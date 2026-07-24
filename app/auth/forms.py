from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class LoginForm(FlaskForm):
    username = StringField(
        "Username", validators=[DataRequired(message="Username diperlukan."), Length(max=80)]
    )
    password = PasswordField(
        "Password", validators=[DataRequired(message="Password diperlukan.")]
    )
    remember = BooleanField("Remember Me")
    submit = SubmitField("Masuk")
