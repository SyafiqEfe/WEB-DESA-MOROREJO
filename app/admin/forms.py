from flask_wtf import FlaskForm
from wtforms import FileField, StringField, SubmitField, TextAreaField
from wtforms.fields import EmailField
from wtforms.validators import DataRequired, Email, Length, Optional


class VillageProfileForm(FlaskForm):
    name = StringField("Nama Desa", validators=[DataRequired(), Length(max=120)])
    history = TextAreaField("Sejarah", validators=[DataRequired()])
    vision = TextAreaField("Visi", validators=[DataRequired()])
    mission = TextAreaField("Misi", validators=[DataRequired()])
    address = StringField("Alamat", validators=[Optional(), Length(max=255)])
    phone = StringField("Telepon", validators=[Optional(), Length(max=50)])
    email = EmailField("Email", validators=[Optional(), Email(), Length(max=120)])
    website = StringField("Website", validators=[Optional(), Length(max=255)])
    submit = SubmitField("Simpan")
