from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(# Cross-Origin Resource Sharing (CORS) middleware to allow requests from any origin, which is useful for development and testing purposes.
    CORSMiddleware, # Middleware that handles Cross-Origin Resource Sharing (CORS) to allow or restrict resources on a web server based on the origin of the request.
    allow_origins=["*"],# Allow requests from any origin (you can specify specific origins in production).
    allow_credentials=True,# Allow cookies and authentication credentials to be included in requests.
    allow_methods=["*"],# Allow all HTTP methods (GET, POST, PUT, DELETE, etc.) to be used in requests.
    allow_headers=["*"],# Allow all headers to be included in requests.
)
class NumberRequest(BaseModel):
    number: int = Field(..., description="The number to be squared", example=5)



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

# ASGI server for running the FastAPI application. It listens on localhost at port 8000.



