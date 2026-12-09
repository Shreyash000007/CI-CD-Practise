from app import greet

def test_greet():
    assert greet("Developer") == "Welcome to CI/CD, Developer!"
    