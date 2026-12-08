
professores = [
    {
        "id": 1,
        "nome": "Marcos Oliveira",
        "email": "marcos@exemplo.com",
        "titulacao": "Mestre"
    },
    {
        "id": 2,
        "nome": "Paula Ribeiro",
        "email": "paula@exemplo.com",
        "titulacao": "Doutora"
    },
    {
        "id": 3,
        "nome": "Renato Alves",
        "email": "renato@exemplo.com",
        "titulacao": "Especialista"
    }
]


def listar():
    return professores


def cadastrar(nome, email, titulacao):
    novo_professor = {
        "id": len(professores) + 1,
        "nome": nome,
        "email": email,
        "titulacao": titulacao
    }

    professores.append(novo_professor)
