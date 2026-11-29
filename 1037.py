from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="1.0.0")


class NoteCreate(BaseModel):
    """Schema for validating incoming note creation payloads."""

    title: str = Field(..., min_length=1, max_length=100)
    content: str = Field(..., min_length=1)


class Note(NoteCreate):
    """Schema representing a stored note returned to clients."""

    id: int


# Temporary in-memory store (we will replace this with PostgreSQL in Phase 3)
_notes_db: dict[int, Note] = {}
_next_id: int = 1


@app.get("/notes", response_model=list[Note])
def list_notes() -> list[Note]:
    """Return all stored notes."""
    return list(_notes_db.values())


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int) -> Note:
    """Return a single note by its ID, or raise 404 if not found."""
    note = _notes_db.get(note_id)
    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note {note_id} not found",
        )
    return note


@app.post("/notes", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate) -> Note:
    """Validate and store a new note."""
    global _next_id
    note = Note(id=_next_id, title=payload.title, content=payload.content)
    _notes_db[_next_id] = note
    _next_id += 1
    return note


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int) -> None:
    """Delete a note by ID, or raise 404 if it does not exist."""
    if note_id not in _notes_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note {note_id} not found",
        )
    del _notes_db[note_id]