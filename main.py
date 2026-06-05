from fastapi import FastAPI
app = FastAPI()
# Temporary storage
students = []
# Home route
@app.get("/")
def home():
    return {"message": "Student API is running!"}
@app.post("/students")
def create_student(name: str, subject: str, marks: int):
    student = {
        "id": len(students) + 1,
        "name": name,
        "subject": subject,
        "marks": marks,
    }
    students.append(student)
    return {"message": "Student added!", "student": student}
@app.get("/students")
def get_student():
    return students
@app.put("/students/{id}")
def update_student(id: int, name: str, subject: str, marks: int ):
    for student in students:
        if student["id"] == id:
            student["name"] = name
            student["subject"] = subject
            student["marks"] = marks
            return{"message": "Updated!", "student":student}
        return {"message": "Student not found"}
@app.delete("/students/{id}")
def delete_student(id: int):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return {"message": "Deleted!"}
        return {"message": "Student not found"}
    
