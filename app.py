from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import uvicorn

class NumberRequest(BaseModel):
    number: int = Field(..., description="The number to be squared", example=5)



app = FastAPI()
#here we create api of number square 

@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}

@app.post("/square")
def square_num(response : NumberRequest):
    try:
        ans=response.number ** 2
        return JSONResponse(content={"result": ans})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)



