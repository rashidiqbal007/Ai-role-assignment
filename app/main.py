from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import ArticleRequest, Job, JobStatus
from app.database import engine, Base, get_db
from app.services.jobs import job_service
from app.db_models import JobDB

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SEO Content Generation Agent",
    description="Backend service for generating SEO-optimized articles.",
    version="0.1.0"
)

@app.post("/api/v1/articles", response_model=Job, status_code=202)
def create_article_job(request: ArticleRequest, db: Session = Depends(get_db)):
    """
    Submit a new article generation job.
    Returns the Job ID and initial status.
    """
    job_id = job_service.create_job(db, request)
    
    # Return initial job state
    return Job(
        id=job_id,
        request=request,
        status=JobStatus.PENDING
    )

@app.get("/api/v1/jobs/{job_id}", response_model=Job)
def get_job_status(job_id: str, db: Session = Depends(get_db)):
    """
    Get the status and result of a job.
    """
    job = job_service.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@app.get("/")
def read_root():
    return {"message": "Welcome to the SEO Content Generation Agent API. Visit /docs for Swagger UI."}
