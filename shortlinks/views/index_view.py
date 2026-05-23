from shortlinks import app, db
from flask import render_template, redirect, url_for
from ..forms.url_form import UrlForm
from flask import request
from ..services.main import gerar_string
from ..models.url_model import Url

@app.route('/<string:s>')
def redirecionar(s):
    res = Url.query.filter_by(url_destino=s).one_or_none()
    res.cliques += 1
    db.session.commit()
    if not res:
        return render_template('404.html')
    return redirect(res.url_original)

@app.route('/a/<string:s>')
def admin(s):
    res = Url.query.filter_by(url_admin=s).one_or_none()
    if not res:
        return render_template('404.html')
    return render_template('validado.html', res=res, host=request.host_url+res.url_destino)

@app.route("/url", methods=['POST'])
def url():
    form = UrlForm()
    if form.validate_on_submit():
        url = form.url.data
        url_destino = gerar_string()
        url_admin = gerar_string(tamanho=20)
        url_novo = Url(url_original=url, url_destino=url_destino, url_admin=url_admin)
        db.session.add(url_novo)
        db.session.commit()
        return redirect(url_for('admin', s=url_admin))
    return redirect(url_for('main'))

@app.route("/")
def main():
    form = UrlForm()
    return render_template('index.html', form=form)