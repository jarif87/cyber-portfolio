from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Sadik Al Jarif - Cybersecurity Portfolio",
    description="Ethical Hacker & Penetration Tester Portfolio",
)

# Mount static files (CSS, images, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Set up Jinja2 templates folder
templates = Jinja2Templates(directory="templates")

@app.get("/", name="home")
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )