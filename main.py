from fastapi import FastAPI

app = FastAPI(title="GreenPulse AI")

@app.get("/")
def root():
    return {"message": "GreenPulse AI Backend Running"}
