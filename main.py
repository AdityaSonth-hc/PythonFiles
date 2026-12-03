print("Hello World!")
class startup():
    pass

if __name__ == "__main__":
    startup = startup()
    print("Startup class instance created:", startup)

print("I was edited on github")

def add (a, b):
    return a + b

def subtract (a, b):
    return a - b 

def multiply (a, b):
    return a * b

def divide (a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b