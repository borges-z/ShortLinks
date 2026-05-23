from flask_wtf import FlaskForm
from wtforms import URLField
from wtforms.validators import DataRequired

class UrlForm(FlaskForm):
    url = URLField("url", validators=[DataRequired()], render_kw={"placeholder":"https://exemplo.com/minha-url-muito-grande"})