from contextlib import asynccontextmanager
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import AsyncMongoClient

MONGO_URL = "mongodb://localhost:27017"
DB_NAME = "my_website_db"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.mongodb_client = AsyncMongoClient(MONGO_URL)
    app.database = app.mongodb_client[DB_NAME]
    yield
    await app.mongodb_client.close()


app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# Page 1: Home
@app.get("/", response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"title": "Home"}
    )


# Page 2: About
@app.get("/about", response_class=HTMLResponse)
async def about_page(request: Request):
    return templates.TemplateResponse(
        request=request, name="about.html", context={"title": "About"}
    )


# Page 3: Contact (GET displays the page)
@app.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request):
    return templates.TemplateResponse(
        request=request, name="contact.html", context={"title": "Contact"}
    )


# Page 3: Contact (POST saves form data to MongoDB)
@app.post("/contact", response_class=HTMLResponse)
async def submit_contact(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
):
    await app.database["messages"].insert_one(
        {"name": name, "email": email, "message": message}
    )
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={"title": "Contact", "success": f"Thanks {name}, message saved!"},
    )