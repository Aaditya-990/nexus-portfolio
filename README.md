# Nexus - Agentic AI Portfolio 🚀

Welcome to **Nexus**, my interactive, AI-powered resume and portfolio platform. 
Instead of a static PDF, this platform features an integrated Agentic AI assistant that allows recruiters and engineering managers to literally *chat with my resume*.

Built with a focus on high performance, modern UI/UX, and AI-driven workflows.

## ✨ Features

- **Agentic AI Chatbot**: Powered by LangChain and Google's Gemini 2.5 Flash, the AI uses Retrieval-Augmented Generation (RAG) to dynamically answer questions based specifically on my database-stored skills, projects, and experience.
- **JavaScript-Free Interactivity**: Real-time chat streaming and UI updates are handled entirely by **HTMX**, drastically reducing client-side complexity.
- **Robust Backend**: Built on **Django** and **Django REST Framework (DRF)** with a database to easily manage and update portfolio content.
- **Premium Cyberpunk Design**: A completely custom, responsive frontend featuring deep glassmorphism, animated nebulas, shimmering hover states, and "processing" skill bars—all achieved using pure **CSS3**.
- **Secure Configuration**: Strict separation of concerns and environment variable management.

## 🛠️ Tech Stack

- **Backend**: Python, Django, Django REST Framework
- **AI / LLMs**: LangChain, Google GenAI SDK (Gemini)
- **Frontend**: HTMX, Vanilla CSS3
- **Database**: SQLite

## 🚀 How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/Aaditya-990/nexus-portfolio.git
   cd nexus-portfolio
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework langchain langchain-google-genai python-dotenv
   ```

4. **Configure Environment Variables**
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GOOGLE_API_KEY='your_api_key_here'
   ```

5. **Run Database Migrations & Populate Data**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python update_db.py  # Populates the DB with resume data
   ```

6. **Start the Development Server**
   ```bash
   python manage.py runserver
   ```
   Navigate to `http://127.0.0.1:8000` to interact with the portfolio!

## 👤 About the Developer
**Aditya Yadav**  
Computer Science Engineering (2026)  
Focused on scalable backend systems and AI-driven applications.
