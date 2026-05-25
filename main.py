from fastapi import FastAPI
from course import course_router  

app = FastAPI(title="수강기록 관리 API 서버")

@app.get("/")
def read_root():
    return {
        "message": "수강기록 관리 서버입니다.",
        "endpoints": {"전체조회": "/courses", "과목추가": "/courses"}
    }

app.include_router(course_router)