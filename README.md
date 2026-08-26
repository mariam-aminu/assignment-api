# Assignment API

A simple REST API built with **FastAPI** for creating and managing assignments.

## Features

- Create a new assignment
- View all assignments
- View a specific assignment by ID
- Delete an assignment
- Automatic ID generation
- Input validation using Pydantic
- Error handling for assignments that do not exist

## Assignment Model

Each assignment contains:

- `id` – automatically generated
- `title` – assignment title
- `due_date` – assignment due date
- `done` – completion status, defaulting to `false`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/assignments` | Get all assignments |
| GET | `/assignments/{id}` | Get an assignment by ID |
| POST | `/assignments` | Create a new assignment |
| DELETE | `/assignments/{id}` | Delete an assignment |

## Example Request

```json
{
  "title": "Complete FastAPI exercise",
  "due_date": "2026-08-30",
  "done": false
}
