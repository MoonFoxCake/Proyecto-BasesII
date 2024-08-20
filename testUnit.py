import requests

"""
    La idea del testUnit es correrlo por fuera de los contenedores,
    como si fuera una persona real haciendo un request.
    Para correrlo, instalen requests y pytest, inician el compose y
    ejecutan en una consola
    > pytest testUnit.py
"""

token = None

connAck = requests.get("http://localhost:8000")
errorAck = requests.post("http://localhost:8000")
testInsert = requests.post(
    "http://localhost:8000/registerUser",
    json={"name": "1", "mail": "test@mail.com", "password": "password", "role": 1},
)
errorInsert = requests.post(
    "http://localhost:8000/registerUser",
    json={"name": "1", "mail": "test@mail.com", "password": "password", "role": 1},
)
fetchToken = requests.post(
    "http://localhost:8000/token",
    files={"username": (None, "admin@db.com"),
           "password": (None, "1234")}
)
token = fetchToken.json()["access_token"]
errorRemove = requests.post(
    "http://localhost:8000/removeUser",
    json={"mail": "test@mail.com"}
)
errorRemove2 = requests.post(
    "http://localhost:8000/removeUser",
    json={"mail": "test@mail.com"},
    headers={"Authorization": "Esto no deberia ser un token"}
)
testRemove = requests.post(
    "http://localhost:8000/removeUser",
    json={"mail": "test@mail.com"},
    headers={"Authorization": token}
)

def test_answers():
    assert (
        connAck.status_code == 200
        and connAck.json()["message"] == "Connection acknowledge"
    )
    assert errorAck.status_code == 405
    assert (
        testInsert.status_code == 200
        and testInsert.json()["message"] == "User created successfully"
    )
    assert (
        errorInsert.status_code == 409
        and errorInsert.json()["message"] == "This element already exists on the database."
    )
    assert (
        errorRemove.status_code == 400
        and errorRemove.json()["message"] == "Invalid or missing token."
    )
    assert (
        errorRemove.status_code == 400
        and errorRemove.json()["message"] == "Invalid or missing token."
    )
    assert (
        fetchToken.status_code == 200
    )
    assert (
        testRemove.status_code == 200
        and testRemove.json()["message"] == "User deleted successfully"
    )
