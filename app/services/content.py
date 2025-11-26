from typing import List
from app.models import ArticleStructure, ArticleOutput, ArticleMetadata, InternalLink, ExternalReference, SerpResult

class ContentService:
    def generate_outline(self, topic: str, serp_data: List[SerpResult]) -> ArticleStructure:
        """
        Generates an article outline based on the topic and SERP data.
        """
        # Mock LLM logic to generate outline
        return ArticleStructure(
            title=f"The Complete Guide to {topic}",
            headings=[
                "Introduction",
                f"What is {topic}?",
                f"Benefits of {topic}",
                f"Best Practices for {topic}",
                f"Top Tools for {topic}",
                "Future Trends",
                "Conclusion"
            ],
            keywords=[topic, "guide", "best practices", "tools", "strategy"]
        )

    def generate_article(self, topic: str, structure: ArticleStructure, word_count: int) -> ArticleOutput:
        """
        Generates the full article content based on the outline.
        """
        # Mock LLM logic to generate content
        
        # Generate dummy content for each heading
        content_parts = []
        content_parts.append(f"# {structure.title}\n")
        
        for heading in structure.headings:
            content_parts.append(f"## {heading}\n")
            content_parts.append(f"This is a generated section about {heading}. It contains relevant information and keywords like {', '.join(structure.keywords[:2])}.\n")
            content_parts.append("Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.\n")

        full_content = "\n".join(content_parts)

        return ArticleOutput(
            title=structure.title,
            content=full_content,
            metadata=ArticleMetadata(
                title_tag=f"{structure.title} | Expert Insights",
                meta_description=f"Learn everything about {topic} in this comprehensive guide. Covers best practices, tools, and future trends."
            ),
            keywords_used=structure.keywords,
            internal_links=[
                InternalLink(anchor_text="related topic", target_topic="related-topic"),
                InternalLink(anchor_text="advanced strategies", target_topic="advanced-strategies")
            ],
            external_references=[
                ExternalReference(source="Industry Report", url="https://example.com/report", context="Cited in the 'Future Trends' section"),
                ExternalReference(source="Academic Study", url="https://edu.org/study", context="Referenced for statistical data")
            ]
        )

# Singleton instance
content_service = ContentService()
