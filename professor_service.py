lista_professor = [
    {"id": 1, "Nome": "Ana Souza",
     "Email": "ana@gmail.com", "Titulação": "Mestre"},
    {"id": 2, "Nome": "Bruno Lima",
     "Email": "bruno@gmail.com", "Titulação": "Doutor"},
    {"id": 3, "Nome": "Carla Mendes",
     "Email": "carla@gmail.com", "Titulação": "Especialista"},
]
def listar():
    return lista_professor


def cadastrar(nome, email , titulação):

    if len(lista_professor) == 0:
        novo_id = 1

    else:
        ultimo = lista_professor[-1]
        novo_id = ultimo["id"] + 1

    professor = {
        "id": novo_id,
        "nome": nome,
        "email": email,
        "titulação": titulação,
    }

    lista_professor.append(professor)

    return professor
