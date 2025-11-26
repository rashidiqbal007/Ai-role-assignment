import uuid
from sqlalchemy.orm import Session
from app.models import ArticleRequest, Job, JobStatus, ArticleOutput
from app.db_models import JobDB
from app.services.serp import serp_service
from app.services.content import content_service
from app.database import SessionLocal
import threading

class JobService:
    def create_job(self, db: Session, request: ArticleRequest) -> str:
        job_id = str(uuid.uuid4())
        db_job = JobDB(
            id=job_id,
            topic=request.topic,
            status=JobStatus.PENDING.value
        )
        db.add(db_job)
        db.commit()
        db.refresh(db_job)
        
        # Start background processing
        thread = threading.Thread(target=self.process_job, args=(job_id, request))
        thread.start()
        
        return job_id

    def get_job(self, db: Session, job_id: str) -> Job:
        db_job = db.query(JobDB).filter(JobDB.id == job_id).first()
        if not db_job:
            return None
        
        return Job(
            id=db_job.id,
            request=ArticleRequest(topic=db_job.topic), # Simplified reconstruction
            status=JobStatus(db_job.status),
            result=ArticleOutput(**db_job.result) if db_job.result else None,
            created_at=db_job.created_at,
            error_message=db_job.error_message
        )

    def process_job(self, job_id: str, request: ArticleRequest):
        db = SessionLocal()
        try:
            # Update status to RUNNING
            db_job = db.query(JobDB).filter(JobDB.id == job_id).first()
            if db_job:
                db_job.status = JobStatus.RUNNING.value
                db.commit()

            # 1. Fetch SERP data
            serp_results = serp_service.fetch_top_results(request.topic)
            
            # 2. Analyze competitors (optional step, implicitly used in outline generation)
            # analysis = serp_service.analyze_competitors(serp_results)

            # 3. Generate Outline
            structure = content_service.generate_outline(request.topic, serp_results)

            # 4. Generate Article
            article = content_service.generate_article(request.topic, structure, request.target_word_count)

            # Update status to COMPLETED and save result
            db_job = db.query(JobDB).filter(JobDB.id == job_id).first()
            if db_job:
                db_job.status = JobStatus.COMPLETED.value
                db_job.result = article.dict()
                db.commit()

        except Exception as e:
            # Update status to FAILED
            db_job = db.query(JobDB).filter(JobDB.id == job_id).first()
            if db_job:
                db_job.status = JobStatus.FAILED.value
                db_job.error_message = str(e)
                db.commit()
        finally:
            db.close()

# Singleton instance
job_service = JobService()
