import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from .models import Skill, Project, Education, Experience, Achievement

def get_resume_context():
    skills = Skill.objects.all()
    projects = Project.objects.all()
    education = Education.objects.all()
    experience = Experience.objects.all()
    achievements = Achievement.objects.all()

    context = "Resume Data:\n"
    context += "Skills: " + ", ".join([f"{s.name} ({s.proficiency}%)" for s in skills]) + "\n\n"
    
    context += "Experience:\n"
    for e in experience:
        context += f"- {e.role} at {e.company} ({e.start_date} to {e.end_date or 'Present'}): {e.description}\n"
    
    context += "\nProjects:\n"
    for p in projects:
        context += f"- {p.title} ({p.technologies}): {p.description}\n"
    
    context += "\nEducation:\n"
    for ed in education:
        context += f"- {ed.degree} from {ed.institution} ({ed.start_date.year}-{ed.end_date.year if ed.end_date else 'Present'}): {ed.description}\n"

    context += "\nAchievements & Awards:\n"
    for ach in achievements:
        context += f"- {ach.title}: {ach.description}\n"

    return context

def ask_resume_agent(question):
    from dotenv import load_dotenv
    from django.conf import settings
    import os
    
    load_dotenv(os.path.join(settings.BASE_DIR, '.env'))
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key or api_key == 'your_gemini_api_key_here':
        return "The AI agent is currently offline. Please configure the GOOGLE_API_KEY in the environment."
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    
    context = get_resume_context()
    
    system_prompt = f"""You are the personal AI assistant for this candidate. Your job is to answer recruiter questions based ONLY on the following resume data. Be professional, enthusiastic, and concise.

{context}

If the user asks something not related to the candidate's resume, politely redirect them to the candidate's skills and experience."""

    try:
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=question)
        ])
        return response.content
    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"
