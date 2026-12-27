import uuid


def dados_cadastro():
    identificador = uuid.uuid4().hex[:8]

    return {
        "first_name": "Aragorn",
        "last_name": "SobreNome Teste",
        "address": "Rua Teste, 123",
        "city": "Sao Paulo",
        "state": "SP",
        "zip_code": "01234567",
        "phone": "11999999999",
        "ssn": "123456789",
        "username": f"aragorn_{identificador}",
        "password": "Teste@123",
        "confirm_password": "Teste@123"
    }