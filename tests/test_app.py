@"
from app.app import hello

def test_hello():
    assert hello() == "Hello from Jenkins!"
"@ | Set-Content tests\test_app.py