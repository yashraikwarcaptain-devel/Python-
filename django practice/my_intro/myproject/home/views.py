from django.shortcuts import render, HttpResponse
from datetime import datetime

# Create your views here.
PROFILE_DATA = {
    "name": "Yash Raikwar",
    "role": "B.Tech AI & Data Science | Full-Stack & Computer Vision Developer",
    "location": "Ratlam & Indore, MP",
    "bio": "Building intelligent computer vision systems, 3D healthcare assistants, and full-stack Python web applications.",
    "skills": {
        "Languages": ["Python", "C++", "C", "SQL", "JavaScript", "HTML/CSS"],
        "AI & Data": ["PyTorch", "YOLO", "Pandas", "NumPy", "Matplotlib", "Seaborn"],
        "Web & Tools": ["Django", "FastAPI", "Bootstrap 5", "Git", "Kali Linux"]
    },
    "projects": [
        {
            "title": "E.D.I.T.H. Health AI",
            "tag": "3D AI Companion",
            "desc": "Interactive 3D anatomical visualization and AI emergency healthcare assistant with voice commands and wound/skin scanning.",
            "tech": "Python, PyTorch, 3D Web, Voice AI"
        },
        {
            "title": "NutriScan Vision",
            "tag": "Computer Vision",
            "desc": "Real-time food detection and nutritional breakdown pipeline engineered for hackathon deployment.",
            "tech": "Python, YOLO, PyTorch, Pandas"
        },
        {
            "title": "Sentio Wellness Platform",
            "tag": "Full-Stack Web",
            "desc": "Student wellness tracking web application with authentication flows and responsive analytics.",
            "tech": "Python, HTML/CSS, JavaScript, Bootstrap"
        }
    ]
}
def index(request):
    return render(request,'index.html',{"title": "Home",
        "profile": PROFILE_DATA
    })
def about(request):
    return render(request,'about.html',{
        "title":"about & skills",
                "profile":PROFILE_DATA,
    })
def projects(request):
    return render(request,'projects.html',{
        "title":"projects",
        "profile":PROFILE_DATA,
        "projects":PROFILE_DATA["projects"]
    })
def contact(request):
    success_msg = None
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        # Optional: save to a Django Contact model here
        success_msg = f"Transmission received, {name}! I'll get back to you soon."
    return render(request, "contact.html", {"title": "Contact", "profile": PROFILE_DATA, "success": success_msg})


