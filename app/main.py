from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 先允許所有來源，之後部署再修改
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "FastAPI is running!"
    }


@app.get("/hello")
def hello():
    return {
        "message": "Hello from FastAPI!"
    }

@app.get("/api/hello")
def hello():
    return {"message": "Hello from FastAPI By API"}


