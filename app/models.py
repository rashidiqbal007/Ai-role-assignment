from enum import Enum
from typing import List, Optional, Dict
from pydantic import BaseModel, Field
from datetime import datetime

# --- Input Models ---

class ArticleRequest(BaseModel):
    topic: str = Field(..., description="The main topic or keyword for the article")
    target_word_count: int = Field(1500, description="Target word count for the article")
    language: str = Field("english", description="Language preference")

# --- SERP Models ---

class SerpResult(BaseModel):
    rank: int
    url: str
    title: str
    snippet: str

# --- Content Structure Models ---

class ArticleStructure(BaseModel):
    title: str
    headings: List[str]  # Simplified for outline
    keywords: List[str]

# --- Output Models ---

class ArticleMetadata(BaseModel):
    title_tag: str
    meta_description: str

class InternalLink(BaseModel):
    anchor_text: str
    target_topic: str

class ExternalReference(BaseModel):
    source: str
    url: str
    context: str

class ArticleOutput(BaseModel):
    title: str
    content: str  # Markdown content
    metadata: ArticleMetadata
    keywords_used: List[str]
    internal_links: List[InternalLink]
    external_references: List[ExternalReference]

# --- Job Models ---

class JobStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class Job(BaseModel):
    id: str
    request: ArticleRequest
    status: JobStatus
    result: Optional[ArticleOutput] = None
    created_at: datetime = Field(default_factory=datetime.now)
    error_message: Optional[str] = None
