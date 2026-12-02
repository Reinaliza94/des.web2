from flask import  render_template, request
from models import Servicos
from main import app, Session
from flask_login import login_required


@app.route("/servicos/cadastro", methods=["GET", "POST"])
@login_required
def cadastro_servicos():
    return render_template("/servicos/cad.html")

@app.route("/servicos/salvar", methods=[ "POST"])
@login_required
def salvar_servicos():
    if request.form.get('id'):
        session = Session() 
        servico = session.get(Servicos.Servicos, request.form.get('id'))
        if servico:
            servico.nome = request.form['nome']
            servico.descricao = request.form['descricao']
            servico.valor = request.form['valor']
            session.commit()
            return lista_servicos("Serviço editado com sucesso!!")
    else:
        obj = Servicos.Servicos(
            id=None,
            nome=request.form['nome'],
            descricao=request.form['descricao'],
            valor=request.form['valor']
        )
        session = Session() 
        session.add(obj)
        session.commit()

    return lista_servicos("Serviço cadastrado com sucesso!!")

@app.route("/servicos", methods=["GET", "POST"])
@login_required
def lista_servicos(msg=None):
    session = Session() 
    all = session.query(Servicos.Servicos).all()
    return render_template("servicos/list.html", servicos=all, msg = msg)

@app.route("/servicos/deletar/<id>", methods=[ "GET"])
@login_required
def deletar_servicos(id):
    session = Session() 
    servico = session.get(Servicos.Servicos, id)
    if servico:
        session.delete(servico)
        session.commit()
    else:
        return lista_servicos("Serviço não existe!")
    return lista_servicos("Serviço apagado com sucesso!!")

@app.route("/servicos/editar/<id>", methods=[ "GET"])
@login_required
def pre_editar_servicos(id):
    session = Session() 
    servico = session.get(Servicos.Servicos, id)
    if servico:
        return render_template("/servicos/cad.html", obg=servico)
    else:
        return lista_servicos("Serviço não existe!")