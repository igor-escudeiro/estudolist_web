import os
from datetime import date
from dotenv import load_dotenv
from flask import Flask, render_template, request, session, redirect, flash
from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    reabrir_tarefa,
    apagar_tarefa,
    alterar_tarefa
)
# --------------------------------------------------------------------------------------------------------------------------------
# CONFIGURAÇÕES INICIAIS
# --------------------------------------------------------------------------------------------------------------------------------
load_dotenv()

app = Flask(__name__, static_folder="public", static_url_path="")

app.secret_key = os.environ["SECRET_KEY"]
ADMIN_EMAIL = os.environ["ADMIN_EMAIL"]
ADMIN_SENHA = os.environ["ADMIN_SENHA"]

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("SESSION_COOKIE_SECURE") == "1",
)


# Constantes
CATEGORIA = ["Escola", "Trabalho", "Projeto", "Pessoal", "Saúde", "Outros"]

# --------------------------------------------------------------------------------------------------------------------------------
# FUNÇÃO DE VALIDAR TAREFA
# --------------------------------------------------------------------------------------------------------------------------------

def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    # Parametros que são analizados.
    erros = []
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")
    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")
    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append("Categoria: de 5 a 30 caracteres, não só números.")
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")
    try:
        data = date.fromisoformat(prazo)

        if data < date.today() and prazo != prazo_atual:
            erros.append("Prazo: a data não pode ser no passado")
    except ValueError:
        erros.append("Prazo: informe um data válida")

    return erros

# --------------------------------------------------------------------------------------------------------------------------------
# ROTA HOME - PÁGINA INICIAL
# --------------------------------------------------------------------------------------------------------------------------------

@app.route("/")  # HomePage- Página Inicial
def home():
    if "login" not in session:
        return redirect("/login")
    # Usuário logado
    tarefas = consultar_tarefas()  # Essa variavel serve para realizar todas as consultas
    return render_template("index.html", tarefas=tarefas)  # A letra T passa a ter o mesmo valor de (TAREFAS)

# --------------------------------------------------------------------------------------------------------------------------------
# ROTA DE LOGIN
# --------------------------------------------------------------------------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if "login" in session:
        return redirect("/")
    if request.method == "GET":
        return render_template("login.html")
    # POST
    email = request.form.get("email")  # Pegando o email que estava no form HTML
    senha = request.form.get("senha")  # Essa informação está no atributo name
    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:
        session["login"] = True  # Cria a sessão login
        return redirect("/")  # Redireciona para a rota inicial
    else:
        return render_template(
            "login.html",
            msgerro="E-mail ou senha estão incorretos!"
        )


# --------------------------------------------------------------------------------------------------------------------------------
# ROTA LOGOUT
# --------------------------------------------------------------------------------------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()  # Apaga a lista sessão
    flash("Você saiu do sistema.")
    return redirect("/login")

# --------------------------------------------------------------------------------------------------------------------------------
# PROTEÇÃO DE ROTAS
# --------------------------------------------------------------------------------------------------------------------------------

@app.before_request
def proteger_rotas():
    publicas = ("login", "static")

    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")

# --------------------------------------------------------------------------------------------------------------------------------
# ROTA ADICIONAR TAREFA
# --------------------------------------------------------------------------------------------------------------------------------
# Rota que mostra o formuláro
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():
    if request.method == "GET":
        return render_template(
            "formulario.html",
            categoria=CATEGORIA,
            dados={},
            erros=[]
        )
    # POST: ler o que veio do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    )
    if erros:
        return render_template(
            "formulario.html",
            categoria=CATEGORIA,
            dados=request.form,
            erros=erros
        )
    if inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa adicionada com sucesso!")
    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")
    return redirect("/")

# --------------------------------------------------------------------------------------------------------------------------------
# ROTA DE CONCLUSÃO
# --------------------------------------------------------------------------------------------------------------------------------

@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None or tarefa["status"] == "Concluída":
        flash("Não há o que concluir nessa tarefa.")
    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. Bom trabalho! ")
    else:
        flash("Não possivel concluir a tarefa.")
    return redirect("/")

@app.route("/reabrir_tarefa/<int:idtarefa>", methods=["POST"])
def reabriar_tarefa(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None or tarefa["status"] == "Pendente":
        flash("Esta tarefa já está pendente.")
    elif reabrir_tarefa(idtarefa):
        flash("Tarefa reabarta. Bom trabalho! ")
    else:
        flash("Não possivel reabrir a tarefa.")
    return redirect("/")

# --------------------------------------------------------------------------------------------------------------------------------
# ROTA DE EXCLUSÃO
# --------------------------------------------------------------------------------------------------------------------------------

@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":
        return render_template("confirmar_exclusao.html", tarefa=tarefa)
    apagar_tarefa(idtarefa)
    flash("Tarefa excluída.")
    return redirect("/")


# --------------------------------------------------------------------------------------------------------------------------------
# ROTA EDITAR TAREFA
# --------------------------------------------------------------------------------------------------------------------------------
# Editar tarefa
@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":
        return render_template(
            "formulario.html",
            categoria=CATEGORIA,
            dados=tarefa,
            erros=[]
        )
    # POST: nome vazio mantém o valor atual
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()
    data_prazo = request.form.get("data_prazo", "") or prazo_atual
    prioridade = request.form.get("prioridade", "").strip()
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade,
        prazo_atual
    )
    if erros:
        return render_template(
            "formulario.html",
            categoria=CATEGORIA,
            dados=request.form,
            erros=erros
        )
    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
    return redirect("/")

# --------------------------------------------------------------------------------------------------------------------------------
# TRATAMENTO DE ERRO - CÓDIGO 404
# --------------------------------------------------------------------------------------------------------------------------------
@app.errorhandler(404)
def not_found(erro):
    return render_template("erro404.html")

# --------------------------------------------------------------------------------------------------------------------------------
# EXECUÇÃO DO SISTEMA
# --------------------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
