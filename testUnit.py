import requests

"""
    La idea del testUnit es correrlo por fuera de los contenedores,
    como si fuera una persona real haciendo un request.
    Para correrlo, instalen requests y pytest, inician el compose y
    ejecutan en una consola
    > pytest testUnit.py
"""

connAck = requests.get("http://localhost:8000")
errorAck = requests.post("http://localhost:8000")
testInsert = requests.post("http://localhost:8000/register", json=
                           {
                               "name": "1",
                               "mail": "test@mail.com",
                               "password": "password",
                               "role": 1
                           })

def test_answers():
    assert connAck.status_code == 200 and connAck.json()["message"] == "Connection acknowledge"
    assert errorAck.status_code == 405
    assert testInsert.status_code == 200 and testInsert.json()["message"] == "User registered successfully"
