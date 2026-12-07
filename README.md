
# Student Management API

A beginner-friendly REST API built using FastAPI
to manage student records.

## Features

- Add new students
- View all students
- Retrieve a student by ID
- Update student information
- Delete student records
- Data validation
- Error handling
- Permanent database storage

## Technologies Used

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Swagger UI

## Project Structure

- main.py - API endpoints
- database.py - Database configuration
- models.py - Database models
- schemas.py - Data validation
- requirements.txt - Project dependencies

## Installation

Install the required dependencies:

    pip install -r requirements.txt

## Run the Project

    uvicorn main:app --reload

## API Documentation

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Homepage |
| GET | /students | View all students |
| POST | /students | Add a student |
| GET | /students/{student_id} | View a student |
| PUT | /students/{student_id} | Update a student |
| DELETE | /students/{student_id} | Delete a student |

## Author

Sameera Furqan
