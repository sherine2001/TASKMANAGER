# Claude Instructions — Task Manager

## What This Project Is
A simple task manager API built with Flask + SQLite.
React frontend built with Vite.

## The Most Important Rule
Every layer has ONE job. Never mix them.

- app.py        → routes only. Parse request, call schema, call model, return JSON.
- schemas.py    → validation only. Reject bad data before it reaches the database.
- models.py     → database only. All SQL lives here and nowhere else.

## Code Style Rules
- Keep it simple and readable. A beginner should understand every line.
- No clever one-liners that are hard to read.
- Use plain variable names. No abbreviations.
- Max 20 lines per function.
- Add a comment if something is not obvious.

## Validation Rules (never skip these)
- title: must not be empty, must be a string, max 200 characters
- priority: must be exactly one of — low, medium, high
- Always validate in schemas.py before calling any model function

## When Adding a New Feature
1. Add the column to schema.sql first
2. Add validation in schemas.py
3. Add the query in models.py
4. Add the route in app.py
5. Write a test in tests/test_api.py

## What NOT to Do
- Do not put SQL in app.py
- Do not put validation in models.py
- Do not return Python error details to the user
- Do not add new packages without a good reason
- Do not skip writing tests