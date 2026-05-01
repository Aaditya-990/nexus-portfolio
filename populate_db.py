import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'resume_project.settings')
django.setup()

from core.models import Skill, Project, Education, Experience

def populate():
    print("Populating database...")
    
    # Skills
    Skill.objects.get_or_create(name="Python", category="Backend", proficiency=90)
    Skill.objects.get_or_create(name="Django & DRF", category="Backend", proficiency=85)
    Skill.objects.get_or_create(name="LangChain & RAG", category="AI/ML", proficiency=80)
    Skill.objects.get_or_create(name="LLMs (OpenAI, Gemini)", category="AI/ML", proficiency=85)
    Skill.objects.get_or_create(name="HTMX & CSS", category="Frontend", proficiency=75)

    # Projects
    Project.objects.get_or_create(
        title="Interactive AI Resume",
        description="A dynamic web portfolio with a built-in RAG chatbot that answers questions about my experience.",
        technologies="Django, LangChain, Gemini, HTMX, Tailwind CSS",
        link="https://github.com/yourusername/ai-resume"
    )
    Project.objects.get_or_create(
        title="Smart Document Analyzer",
        description="An AI agent that extracts key insights from financial documents.",
        technologies="Python, FastAPI, OpenAI, ChromaDB",
        link="#"
    )

    # Education
    Education.objects.get_or_create(
        degree="B.S. in Computer Science",
        institution="University of Technology",
        start_date=date(2022, 9, 1),
        end_date=date(2026, 5, 1),
        description="Focus on Software Engineering and Artificial Intelligence."
    )

    # Experience
    Experience.objects.get_or_create(
        role="Backend & AI Intern",
        company="Tech Innovators Inc.",
        start_date=date(2025, 6, 1),
        end_date=date(2025, 9, 1),
        description="Developed LLM-powered internal tools and maintained Django backend services."
    )

    print("Database populated successfully!")

if __name__ == '__main__':
    populate()
