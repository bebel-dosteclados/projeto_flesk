from flask import Flask, render_template, request, redirect

app = Flask(__name__)
import aluno_service
import curso_service
import professor_service
import disciplina_service

alunos = aluno_service.listar()
curso = curso_service.listar()
professor = professor_service.listar()
disciplina = disciplina_service.listar() 

@app.route("/")
def index():
    return render_template("index.html", titulo="Programação Web")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.route("/ola/<nome>")
def ola(nome):
    return render_template("ola.html",nome=nome)

@app.route("/idade/<int:idade>")
def idade(idade):
    return render_template("idade.html",idade=idade)
    
@app.route("/disciplinas")
def disciplinas():
    lista = ["Programação Web" , "Potuguês" ,  "Historia"]
    return render_template("disciplinas.html",disciplinas=lista)

@app.route("/tabuada/<int:n>")
def tabuada(n):
    return render_template("tabuada.html", n=n)

@app.route("/tabuadas")
def tabuadas():
    return render_template("tabuadas.html")

@app.route("/aluno/")
def listar_aluno():
    aluno = aluno_service.listar()
    return render_template("aluno/listar.html", aluno=aluno)

@app.route("/aluno/novo")
def novo_aluno():

    return render_template("aluno/form.html", aluno=None)

@app.route("/aluno/<int:id_aluno>/editar")
def editar_aluno(id_aluno):
    aluno = aluno_service.buscar(id_aluno)
    if aluno is None:
        return redirect("/aluno/")
    return render_template("aluno/form.html", aluno=aluno)

@app.route("/aluno/salvar", methods=["POST"])
def salvar_aluno():

    id_aluno = request.form["id"]

    nome = request.form["nome"]

    telefone = request.form["telefone"]

    cidade = request.form["cidade"]

    if id_aluno == "":
        aluno_service.cadastrar(nome, telefone, cidade)
    else:
        aluno_service.editar(int(id_aluno), nome, telefone, cidade)

    return redirect("/aluno/")

@app.route("/aluno/<int:id_aluno>/remover", methods=["POST"])
def remover_aluno(id_aluno):
    aluno_service.remover(id_aluno)
    return redirect("/aluno/")


 
@app.route("/curso/")
def listar_curso():
    curso = curso_service.listar()
    return render_template("curso/curso.html", curso=curso)


@app.route("/curso/novo")
def novo_curso():
    return render_template("curso/formc.html", curso=None)


@app.route("/curso/salvar", methods=["POST"])
def salvar_curso():

    id_curso = request.form["id"]
    nome = request.form["nome"]
    area = request.form["area"]

    if id_curso == "":
        curso_service.cadastrar(nome, area)
    else:
        curso_service.editar(int(id_curso), nome, area)

    return redirect("/curso/")


@app.route("/curso/<int:id_curso>/editar")
def editar_curso(id_curso):
    curso = curso_service.buscar(id_curso)
    return render_template("curso/formc.html", curso=curso)


@app.route("/curso/<int:id_curso>/remover", methods=["POST"])
def remover_curso(id_curso):
    curso_service.remover(id_curso)
    return redirect("/curso/")


from flask import render_template, request, redirect, url_for

@app.route("/professor/")
def listar_professor():
    professor = professor_service.listar()
    return render_template("professor/professor.html", professor=professor)


@app.route("/professor/novo")
def novo_professor():
    return render_template("professor/formp.html", professor=None)


@app.route("/professor/salvar", methods=["POST"])
def salvar_professor():

    id_professor = request.form["id"]
    nome = request.form["nome"]
    email = request.form["email"]
    titulacao = request.form["titulação"]

    if id_professor == "":
        professor_service.cadastrar(nome, email, titulacao)
    else:
        professor_service.editar(int(id_professor), nome, email, titulacao)

    return redirect("/professor/")


@app.route("/professor/<int:id_professor>/editar")
def editar_professor(id_professor):
    professor = professor_service.buscar(id_professor)
    return render_template("professor/formp.html", professor=professor)


@app.route("/professor/<int:id_professor>/remover", methods=["POST"])
def remover_professor(id_professor):
    professor_service.remover(id_professor)
    return redirect("/professor/")





@app.route("/disciplina/")
def listar_disciplina():
    disciplina = disciplina_service.listar()
    return render_template("disciplina/disciplina.html", disciplina=disciplina)


@app.route("/disciplina/novo")
def novo_disciplina():
    return render_template("disciplina/formd.html", disciplina=None)


@app.route("/disciplina/salvar", methods=["POST"])
def salvar_disciplina():

    id_disciplina = request.form["id"]
    nome = request.form["nome"]
    carga_horaria = request.form["carga_horaria"]
    semestre = request.form["semestre"]

    if id_disciplina == "":
        disciplina_service.cadastrar(nome, carga_horaria, semestre)
    else:
        disciplina_service.editar(int(id_disciplina), nome, carga_horaria, semestre)

    return redirect("/disciplina/")


@app.route("/disciplina/<int:id_disciplina>/editar")
def editar_disciplina(id_disciplina):
    disciplina = disciplina_service.buscar(id_disciplina)
    return render_template("disciplina/formd.html", disciplina=disciplina)


@app.route("/disciplina/<int:id_disciplina>/remover", methods=["POST"])
def remover_disciplina(id_disciplina):
    disciplina_service.remover(id_disciplina)
    return redirect("/disciplina/")




if __name__ == "__main__":
    # host=0.0.0.0 permite o encaminhamento da porta no Codespaces.
    app.run(host="0.0.0.0", port=5000, debug=True)
