from fastapi import FastAPI 

app = FastAPI()

@app.get("/intro")
def get_intro():
    return {"Welcome": "Be glad to be at My cave"}
