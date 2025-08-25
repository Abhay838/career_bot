from fastapi import FastAPI
from router import chat_router

app = FastAPI(title="Career Bot Api")

# Router
app.include_router(chat_router.router, prefix="/api",tags=["Chat"])

@app.get("/")
def root():
    return {"message":"Career Bot Apu is running"}
