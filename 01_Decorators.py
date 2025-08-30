# Decorators is a function that takes a function,
# it creates a new function inside its body (wrapper). Then it returns that new function

def decorator(func):
    def wrapper():
        print("i am about to execute a function...")
        func()
        print("i have executed this function....")
    return wrapper

@decorator #alteranative method 
def say_hello():
    print("hello!")

say_hello()
# f = decorator(say_hello)
# f()

'''
f will look like this
def wrapper():
        print("i am about to execute a function...")
        func()
        print("i have executed this function....")
'''

