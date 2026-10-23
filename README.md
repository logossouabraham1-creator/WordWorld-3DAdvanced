# WordWorld 3D

WordWorld 3D is an interactive visual encyclopedia designed to help
people discover and explore subjects through reliable information,
appropriate visuals, and meaningful connections.

## Technology

- Python
- FastAPI
- HTML
- CSS
- Vanilla JavaScript
- SQLite (planned)

## Development setup

Create and activate a virtual environment:

```bash
python3 -m venv env
source env/bin/activate
---

# 7. Continue building WordWorld 3D: Add the database

The homepage is currently a visual foundation. Our next milestone is to make it **search real subject data** instead of displaying placeholder messages.

We'll start with a small collection of subjects, including Mars, Earth, DNA, the African elephant, and the ancient Egyptian civilization.

For this stage, we'll build:

- A SQLite database.
- A collection of starter subjects.
- A search service that searches the database.
- A FastAPI endpoint that returns search results.
- A connection between the frontend and backend.

We will not add AI search or 3D models yet. First, let's make ordinary searching work reliably.

## Step 1: Create the database file

From your project root, `WordWorld3D`, make sure your virtual environment is activated.

Run:

```bash
mkdir -p app/database app/services data