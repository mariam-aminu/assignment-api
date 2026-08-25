from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date
app = FastAPI(title="Assignment API")
class AssignmentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    due_date: date
    done: bool = False

class Assignment(AssignmentCreate):
    id: int

assignments = []
next_id = 1

@app.get("/assignments")
def get_assignments():
    return assignments

@app.get("/assignments/{id}")
def get_assignment(id: int):
    for assignment in assignments:
        if assignment.id == id:
            return assignment
    raise HTTPException(status_code=404, detail="Assignment not found")
@app.post("/assignments", status_code=201)
def create_assignment(assignment: AssignmentCreate):
    global next_id

    new_assignment = Assignment(
        id=next_id,
        title=assignment.title,
        due_date=assignment.due_date,
        done=assignment.done
    )

    assignments.append(new_assignment)
    next_id += 1
    return new_assignment
@app.delete("/assignments/{id}")
def delete_assignment(id: int):
    for assignment in assignments:
        if assignment.id == id:
            assignments.remove(assignment)
            return {"message": "Assignment deleted"}
    raise HTTPException(status_code=404, detail="Assignment not found")