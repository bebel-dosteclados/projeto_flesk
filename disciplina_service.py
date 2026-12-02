lista_disciplina = [
    {"id": 1, "Nome": "Programação",
     "Carga horária": "80h", "Semestre": "3"},
    {"id": 2, "Nome": "Banco de dados",
     "Carga horária": "80h", "Semestre": "2"},
    {"id": 3, "Nome": "Redes",
     "Carga horária": "60h", "Semestre": "3"},
]
def listar():
    return lista_disciplina


def cadastrar(nome, cargahorária , semestre) :

    if len(lista_disciplina) == 0:
        novo_id = 1

    else:
        ultimo = lista_disciplina[-1]
        novo_id = ultimo["id"] + 1

    disciplina = {
        "id": novo_id,
        "nome": nome,
        "cargahorária": cargahorária,
        "semestre": semestre,
    }

    lista_disciplina.append(disciplina)

    return disciplina
