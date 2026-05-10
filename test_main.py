from main import hello, calculate

def test_hello():
    assert hello() == "Hi, world"

def test_calculate():
    assert calculate(2, 3) == 5
