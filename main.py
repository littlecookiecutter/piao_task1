def hello(name="world"):
    if not name or name.strip() == "":
        return "Hello, stranger!"
    return f"Hi, {name}"

def goodbye():
    return "Goodbye!"

def welcome():
    return "Welcome!"
