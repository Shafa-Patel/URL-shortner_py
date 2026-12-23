# Back_URL

A lightweight URL shortener API built with **FastAPI**, **SQLAlchemy**, and **SQLite**.

## Features

- Convert long URLs into short, randomly generated codes
- Reuse existing short URLs for duplicate long URLs
- Redirect short URLs to their original destination
- List all stored URLs
- Automatically create and manage a SQLite database
- Validate URLs using Pydantic

## Project Files


main.py      : FastAPI application and API routes
db.py        : SQLite database configuration and session handling
models.py    : SQLAlchemy database model
schema.py    : Pydantic request and response schemas
URLs.db      : SQLite database (created automatically)

Requirements
Python 3.10 or newer
FastAPI
Uvicorn
SQLAlchemy
Pydantic
