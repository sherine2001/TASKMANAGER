## Key Technical Decisions

SQLite over PostgreSQL
No setup needed — SQLite is just a file. Easy to run locally.
For production with multiple users, swap get_connection() in models.py to use PostgreSQL.

Three layer separation
- app.py handles routes only
- schemas.py handles all validation
- models.py handles all database queries

This means adding a new feature only touches the right file.
Nothing bleeds into everything else.

No ORM (like SQLAlchemy)
Plain SQL is easier to read and understand.
Every query is visible and predictable.

**Vite + React with no backend framework on frontend**
Simple fetch() calls to the Flask API.
No Redux, no extra libraries — just React useState and useEffect.

**Validation before database**
Bad data is rejected in schemas.py before it ever reaches the database.
The database never sees invalid input.

## Known Weaknesses

- SQLite does not support multiple users writing at the same time
- No login or authentication — anyone can delete any task
- No pagination — if you have 1000 tasks it will slow down
- Frontend runs on a dev server — not production ready

## How I Would Extend This

To add a due date field:
1. Add `due_date TEXT` column to schema.sql
2. Add due_date validation in schemas.py
3. Add due_date to INSERT query in models.py
4. Show due_date in App.jsx

Only 3 files change. app.py barely changes at all.
This is the benefit of the layered structure.

## AI Usage

I used Claude (claude.ai) to help generate boilerplate code.
I reviewed every file that was generated, fixed bugs manually,
and made structural decisions myself (the three layer separation,
what to validate, how tests are organized).

The claude.md file was used to give the AI clear rules
so it would not mix concerns or generate messy code.
