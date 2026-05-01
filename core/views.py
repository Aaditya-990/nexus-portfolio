from django.shortcuts import render
from django.http import HttpResponse
from .models import Skill, Project, Education, Experience, Achievement
from .ai_agent import ask_resume_agent

def index(request):
    context = {
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'education': Education.objects.all().order_by('-start_date'),
        'experience': Experience.objects.all().order_by('-start_date'),
        'achievements': Achievement.objects.all(),
    }
    return render(request, 'core/index.html', context)

def chat_agent(request):
    if request.method == "POST":
        question = request.POST.get('question', '')
        if question:
            # First, render the user's message
            user_msg_html = f'<div class="message user-message">{question}</div>'
            
            # Then get the AI response
            ai_response = ask_resume_agent(question)
            
            # Render the AI's message
            ai_msg_html = f'<div class="message ai-message">{ai_response}</div>'
            
            # Return both wrapped so they append correctly
            return HttpResponse(user_msg_html + ai_msg_html)
    return HttpResponse("")
