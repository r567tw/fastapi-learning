from fastapi import FastAPI

app = FastAPI()

@app.get("/hi")
def greet():
    return "Hello World"

@app.get("/hello/{who}")
def greet(who: str):
    return "Hello {}".format(who)

@app.get("/greet")
def greet(who: str):
    return "Hi {}".format(who)