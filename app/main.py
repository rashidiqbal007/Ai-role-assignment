from fastapi import FastAPI

app = FastAPI(
    title="SEO Content Generation Agent",
    description="Backend service for generating SEO-optimized articles.",
    version="0.1.0"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the SEO Content Generation Agent API"}
