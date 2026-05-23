from fastapi import FastAPI

app = FastAPI(title="hello-sdlc-test", description="極簡之無狀態 Web API 服務")

@app.get("/")
def read_root():
    return {"message": "Hello SDLC"}
