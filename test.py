from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get("/mujahid")
def add(a:int,b:int):
    return a+b

class multiplymodel(BaseModel):
    a: int
    b: int

def multiply(a:int,b:int):
    return a*b

@app.post("/multiply")
def multipy_numbers(model:multiplymodel):
    return multiply(model.a,model.b)


class subtractmodel(BaseModel):
    a: int
    b: int


def subtract(a:int,b:int):
    return a-b

@app.post("/subtract")
def subtract_numbers(model: subtractmodel):
    return subtract(model.a, model.b)

class calcinput(BaseModel):
   a:int
   b:int 
   operation:str 

@app.post("/calculator")
def calculator (model:calcinput):
  a=model.a
  b=model.b
  op=model.operation.lower()

  if op in ['add', '+']:
      result= a+b 
  elif op in ['subtract','sub','-']:
      result= a-b 
  elif op in ['mul','*']:
      result= a*b
  elif op in ['divide', 'div', '/']:
        if b == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed")
        result = a / b
  else:
        raise HTTPException(status_code=400, detail="Invalid operation. Use add/subtract/multiply/divide.")
  return{"result":result}

print(add(3,4))
