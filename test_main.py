from main import hello, goodbye

def test_hello_default():
    assert hello() == "Hi, world"

def test_hello_empty():
    assert hello("") == "Hello, stranger!"

def test_goodbye():
    assert goodbye() == "Goodbye!"
