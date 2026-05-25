import json
import os
from fastapi import APIRouter
from pydantic import BaseModel

course_router = APIRouter()
DATA_FILE = "courses.json"

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

def load_courses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_courses(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@course_router.get("/courses")
def get_courses():
    return load_courses()


@course_router.post("/courses")
def create_course(course: Course):
    courses = load_courses()
    new_course = course.model_dump()
    courses.append(new_course)
    save_courses(courses)
    return {"message": "과목 추가에 성공했습니다!", "course": new_course}