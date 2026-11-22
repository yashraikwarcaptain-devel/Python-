from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


PROFILE_DATA = {
    "name": "Yash Raikwar",
    "role": "B.Tech AI & Data Science | Full-Stack & Systems Developer",
    "location": "ujjain, Madhya Pradesh",
    "bio": "Building AI health companions, computer vision tools, and fast Python web backends.",
    "skills": {
        "Languages": ["Python", "C++", "C", "JavaScript", "SQL"],
        "AI & Data": ["Seaborn", "NumPy", "Pandas", "Matplotlib"],
        "Web & Tools": ["FastAPI", "Django", "Bootstrap", "Git", "Linux"],
    },
    "projects": [
        {
            "title": "E.D.I.T.H. (EDITH)",
            "tag": "Personal AI Healthcare system",
            "desc": "Full-body AI health companion with  anatomical visualization and voice copilot.",
            "tech": "Python, AI Vision, 3D UI",
        },
        {
            "title": "NutriScan",
            "tag": "Computer Vision",
            "desc": "Real-time food detection and nutrition analysis system.",
            "tech": "Python, PyTorch, YOLO, Pandas",
        },
        {
            "title": "Sentio",
            "tag": "Web App",
            "desc": "Student career readiness and wellness tracking platform.",
            "tech": "HTML, CSS, JavaScript",
        },
    ],
}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Home", "profile": PROFILE_DATA},
    )


@app.get("/projects", response_class=HTMLResponse)
async def projects(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="projects.html",
        context={"title": "Projects", "projects": PROFILE_DATA["projects"]},
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={"title": "About", "profile": PROFILE_DATA},
    )


@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={"title": "Contact"},
    )


@app.post("/contact", response_class=HTMLResponse)
async def submit_contact(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
):
    print(f"New message from {name} ({email}): {message}")
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={
            "title": "Contact",
            "success": f"Thanks {name}, your message has been received!",
        },
    )