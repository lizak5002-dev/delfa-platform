from fastapi import FastAPI

app = FastAPI(title="Delfa Platform")

@app.get("/")
def root():
    return {"message": "Delfa Platform is running"}