import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'resume_project.settings')
django.setup()

from core.models import Skill, Project, Education, Experience, Achievement

def update():
    print("Clearing old data...")
    Skill.objects.all().delete()
    Project.objects.all().delete()
    Achievement.objects.all().delete()
    Experience.objects.all().delete()

    print("Populating new data...")
    
    # Skills inferred from resume & new app
    Skill.objects.create(name="Python", category="Backend & AI", proficiency=95)
    Skill.objects.create(name="Django & DRF", category="Backend", proficiency=90)
    Skill.objects.create(name="TypeScript", category="Full-Stack", proficiency=80)
    Skill.objects.create(name="REST APIs", category="Backend", proficiency=90)
    Skill.objects.create(name="LangChain", category="AI/ML", proficiency=85)
    Skill.objects.create(name="Gemini / OpenAI API", category="AI/ML", proficiency=85)
    Skill.objects.create(name="HTMX & CSS", category="Frontend", proficiency=80)
    Skill.objects.create(name="Vector Databases", category="AI/ML", proficiency=80)
    Skill.objects.create(name="SQL", category="Database", proficiency=80)

    # Projects
    Project.objects.create(
        title="Nexus — Agentic AI Portfolio",
        technologies="Python, Django, DRF, LangChain, Gemini API, HTMX",
        description="A highly dynamic, interactive web portfolio built with Django and HTMX. Features a fully integrated Agentic AI chatbot powered by LangChain and Google Gemini. The system allows recruiters to converse directly with my resume, providing accurate, context-aware responses about my skills and experience. The frontend implements a premium glassmorphism design with responsive micro-animations—achieved entirely without writing custom JavaScript.",
        link="http://127.0.0.1:8000"
    )
    
    Project.objects.create(
        title="RAG-Based Knowledge Assistant",
        technologies="Python, LangChain, OpenAI API, Vector Database",
        description="Built a Retrieval-Augmented Generation (RAG) system for accurate, context-aware AI responses over custom document collections. Implemented semantic document embedding pipelines and vector similarity search for high-precision information retrieval."
    )
    
    Project.objects.create(
        title="Multi-Modal Airline Support Agent",
        technologies="Python, Gradio, LLM Function Calling",
        description="Developed an AI-powered chatbot with LLM function calling for end-to-end airline booking and support workflows. Implemented robust input validation, error handling, and fallback mechanisms ensuring fault-tolerant task execution."
    )
    
    Project.objects.create(
        title="AI Chatbot – Personalized Assistant",
        technologies="Python, SQL, Groq API",
        description="Built a low-latency personalized AI assistant using Groq API achieving sub-second inference response times. Designed custom function-calling workflows for dynamic, context-aware interactions and faster user responses.",
        link="https://huggingface.co/spaces/aditya33333/ai-chatbot"
    )

    # Achievements & Awards
    Achievement.objects.create(
        title="Solved 100+ DSA problems",
        description="Solved 100+ Data Structures and Algorithms problems on competitive programming platforms."
    )
    
    Achievement.objects.create(
        title="Smart India Hackathon 2023",
        description="Participant — national-level government technology hackathon."
    )
    
    Achievement.objects.create(
        title="3rd Prize – Science Day",
        description="College Level"
    )

    # Education
    Education.objects.all().delete()
    Education.objects.create(
        degree="B.Tech in Computer Science Engineering",
        institution="University",
        start_date=date(2022, 8, 1),
        end_date=date(2026, 5, 1),
        description="Focused on AI-driven and backend dev."
    )

    # Experience (from images)
    Experience.objects.create(
        role="Software Engineering Intern",
        company="TCIL, Chandigarh",
        start_date=date(2024, 6, 1),
        end_date=date(2024, 11, 1),
        description="• Developed full-stack features using Django and Python, improving overall application performance by 25%\n• Designed and optimized REST APIs using Django REST Framework (DRF), reducing API response time by 30%\n• Collaborated in Agile development teams for sprint planning, code reviews, and iterative deployments\n• Implemented reusable backend modules and contributed to system design discussions to reduce development time"
    )

    print("Update complete!")

if __name__ == '__main__':
    update()
