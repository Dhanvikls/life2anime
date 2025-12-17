from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()  # <-- The variable Uvicorn is looking for is 'app'


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def read_root():
    return {"message": "Welcome to the Anime Generator Backend! Server is running."}


@app.post("/generate")


@app.post("/generate")
async def generate(text: str):
    return {
        "episode": f"Anime episode based on: {text}\nScene 1: Morning...\nScene 2: Adventure...\nScene 3: Ending..."
    }