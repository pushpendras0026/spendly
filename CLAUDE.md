# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a personal finance expense tracker built with Flask. Users can log expenses, track spending patterns by category, and filter transactions by date range. The application uses Indian Rupees (₹) as the currency.

The project is structured as a **step-based learning implementation** where core functionality is built incrementally. Placeholder routes indicate future implementation steps.

## Tech Stack

- **Framework**: Flask 3.1.3 (Python web framework)
- **Database**: SQLite (with row_factory and foreign keys enabled)
- **Templating**: Jinja2
- **Frontend**: HTML, CSS (DM Sans/DM Serif Display fonts), vanilla JavaScript
- **Testing**: pytest, pytest-flask
- **WSGI**: Werkzeug 3.1.6
- **Styling**: Custom CSS with CSS variables for theming (dark ink/light paper aesthetic with green/gold accents)

## Directory Structure

```
.
├── app.py                           # Flask application, route definitions
├── requirements.txt                 # Python dependencies
├── database/
│   └── db.py                        # Database setup (get_db, init_db, seed_db) — placeholder
├── templates/
│   ├── base.html                    # Base template with navbar, footer, block hooks
│   ├── landing.html                 # Marketing landing page with hero, features, CTA
│   ├── login.html                   # Login form
│   └── register.html                # Registration form
├── static/
│   ├── css/style.css                # Global styles, responsive layout
│   └── js/main.js                   # Client-side interactivity
└── .gitignore                       # Excludes venv/, __pycache__/, .env, etc.
```

## Common Commands

### Development

```bash
# Install dependencies (requires Python 3.8+)
pip install -r requirements.txt

# Run Flask development server (http://localhost:5001)
python app.py

# Or use Flask CLI
FLASK_APP=app.py FLASK_ENV=development flask run
```

### Testing

```bash
# Run all tests
pytest

# Run a single test file
pytest tests/test_auth.py

# Run a single test function
pytest tests/test_auth.py::test_register

# Run with verbose output
pytest -v

# Run with coverage (if pytest-cov installed)
pytest --cov=app
```

### Database

```bash
# Initialize database and seed sample data (when db.py is implemented)
python -c "from database.db import init_db, seed_db; init_db(); seed_db()"
```

## Architecture

### Flask Application (`app.py`)

Routes are organized by functional area:
- **Public routes** (no auth required): `/` (landing), `/register`, `/login`
- **Auth routes** (to implement): `/logout`
- **User routes** (to implement): `/profile`
- **Expense routes** (to implement): `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`

Each route currently returns a placeholder or renders a template. Authentication and session management will be added in later steps.

### Database Layer (`database/db.py`)

Should contain three functions:
- `get_db()` — Returns SQLite connection with `row_factory=sqlite3.Row` and `PRAGMA foreign_keys=ON`
- `init_db()` — Creates tables using `CREATE TABLE IF NOT EXISTS` (users, expenses, categories)
- `seed_db()` — Populates sample data for development

Expected schema:
- **users**: id, username, email, password_hash, created_at
- **expenses**: id, user_id, category, amount, date, description, created_at
- **categories** (optional): id, name (Bills, Food, Health, Transport, etc.)

### Frontend Templates

All templates inherit from `base.html`, which provides:
- Navbar with brand and auth links
- Main content block
- Footer with branding
- Static CSS/JS includes

Landing page (`landing.html`) showcases:
- Hero section with value proposition
- Feature cards (Log instantly, Understand patterns, Filter by period)
- Category breakdown visualization (Bills, Food, Health, Transport)
- CTA buttons to register/sign in

### Styling

CSS uses CSS custom properties for theming:
- **Colors**: Ink (dark: #0f0f0f) and Paper (light: #f7f6f3) palette with accent green (#1a472a) and gold (#c17f24)
- **Fonts**: DM Sans (body, 300–600 weight) and DM Serif Display (headings)
- **Layout**: Max-width container (--max-width: 1200px), responsive mobile-first
- **Spacing**: Radius tokens (--radius-sm/md/lg) for consistent border-radius

## Implementation Steps

The codebase is structured around incremental steps:

1. **Step 1**: Database setup (`database/db.py` — `get_db`, `init_db`, `seed_db`)
2. **Step 2**: User registration form and logic
3. **Step 3**: Logout functionality
4. **Step 4**: User profile page
5. **Step 5–6**: Login and session management
6. **Step 7**: Add expense form and logic
7. **Step 8**: Edit expense functionality
8. **Step 9**: Delete expense functionality

Placeholder routes in `app.py` return "coming in Step X" messages and are marked with comments.

## Development Notes

- **Port**: App runs on `http://localhost:5001` (see `app.py:55`)
- **Indian currency**: All monetary displays use ₹ symbol
- **No authentication yet**: Routes like `/profile` and expense operations require session/auth implementation
- **Test coverage**: Use pytest-flask fixtures (e.g., `client` fixture from `conftest.py` if it exists)
- **CSS-in-JS**: Keep styling in `static/css/style.css`; avoid inline styles
- **Forms**: Use standard HTML forms; JavaScript enhancements in `static/js/main.js` are optional

## Key Files to Read

- `app.py` — Entry point, route definitions
- `templates/landing.html` — Feature showcase, brand messaging
- `static/css/style.css` — Design system and layout
- `database/db.py` — Where schema is defined (currently a placeholder)
