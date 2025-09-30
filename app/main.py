from fastapi import FastAPI

app = FastAPI(title="RH Events System", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Hello World - RH Events System está funcionando!"}


@app.get("/health")
def health_check():
    return {"status": "OK", "service": "RH Events API"}
