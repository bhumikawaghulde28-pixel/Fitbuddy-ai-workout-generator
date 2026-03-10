from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal
from ai_service import generate_plan

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate")
def generate(
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    weight: int = Form(...),
    goal: str = Form(...),
    intensity: str = Form(...)
):

    user = schemas.UserInput(
        name=name,
        age=age,
        weight=weight,
        goal=goal,
        intensity=intensity
    )

    plan = generate_plan(user)

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "plan": plan}
    )