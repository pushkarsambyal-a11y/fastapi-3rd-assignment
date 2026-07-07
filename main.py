from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Starter data
notes = [
    {
        "id": 1,
        "title": "FastAPI Intro",
        "content": "FastAPI is used to build backend APIs in Python.",
        "category": "Backend",
        "priority": "High"
    },
    {
        "id": 2,
        "title": "Request Body",
        "content": "A request body carries data sent by the client.",
        "category": "API",
        "priority": "Medium"
    }
]


# Task 4: Request body model
class NoteCreate(BaseModel):
    title: str
    content: str
    category: str
    priority: str


# Task 2: Home route
@app.get("/")
def home():
    return {"message": "Notes API is running"}


# Task 3: Get all notes
@app.get("/notes")
def get_notes():
    return notes


# Task 5-13: Create a note
@app.post("/notes", status_code=201)
def create_note(note: NoteCreate):
    # Generate the next id in the backend
    new_id = max([n["id"] for n in notes], default=0) + 1

    # Build the new note dictionary from the validated Pydantic object
    new_note = {
        "id": new_id,
        "title": note.title,
        "content": note.content,
        "category": note.category,
        "priority": note.priority
    }

    # Store it
    notes.append(new_note)

    # Return success message + created note
    return {"message": "Note added successfully", "note": new_note}