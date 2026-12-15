from fastapi import FastAPI

app = FastAPI(
    title="Dark Knight API",
    description="AI-powered phishing detection system",
    version="1.0.0"
)

@app.get("/")
async def root():

    return {
        "message": "Dark Knight API is running",
        "status": "healthy"
    }