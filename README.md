# 🎯 Number Guessing Game

A full-stack, production-styled **Number Guessing Game** built with **Python
and Flask**. Register an account, pick a difficulty, and try to guess the
secret number the server picked — then track your stats on a live
dashboard with charts, a full game history, and a profile page.

Built as a learning project: the codebase favors clarity and separation of
concerns (routes / services / models) over cleverness, with comments
explaining the non-obvious parts.

---

## ✨ Features

**Authentication**
- Register / login / logout with hashed passwords (Werkzeug, never plain text)
- Login with either username or email
- "Remember me" persistent sessions
- Protected routes (redirect to login if not authenticated)
- Friendly validation errors (duplicate username/email, weak password, etc.)

**Gameplay**
- Three difficulty levels: Easy (1–50, 10 attempts), Medium (1–100, 7
  attempts), Hard (1–500, 10 attempts)
- The secret number is generated **server-side** and is never sent to the
  browser until the game ends — the client can't cheat by reading the page source
- Guesses are submitted over AJAX (Fetch API), so there's no full page reload
  after every guess
- Live "too high / too low / correct" feedback with a running guess history
- A scoring system that rewards fewer guesses and more attempts remaining,
  isolated in its own function (`services/game_service.py`) so it's easy to
  tune later

**Dashboard**
- Cards for total games, wins, losses, win rate, average guesses, best
  score, min/max guesses
- A circular "win rate" accuracy indicator + progress bars
- Three Chart.js charts: games played over time (line), win/loss split
  (doughnut), and guesses-per-game (bar)

**History**
- Full table of past games, filterable by difficulty and result, sortable
  by date / score / guesses
- Scoped to the logged-in user only — no one can see another user's games

**Profile**
- View account info and lifetime stats, update your username

**Design**
- Dark, gradient, glassmorphism-styled UI built with vanilla CSS (CSS
  variables for the whole color system), Font Awesome icons, and no
  frontend framework
- Responsive layout with a mobile nav menu

---

## 🧱 Technology Stack

| Layer      | Technology                                                   |
|------------|---------------------------------------------------------------|
| Backend    | Python 3, Flask, Flask-SQLAlchemy, Flask-Login, Werkzeug      |
| Database   | SQLite                                                        |
| Frontend   | HTML5, CSS3 (vanilla), Vanilla JavaScript (Fetch/AJAX), Jinja2|
| Icons      | Font Awesome (CDN)                                             |
| Charts     | Chart.js (CDN)                                                 |
| Config     | python-dotenv                                                   |

No React/Vue/Angular — everything on the frontend is plain HTML/CSS/JS so
it stays easy to read for someone learning Python and web dev.

---

## 🏗️ Architecture

The app follows a simple layered structure instead of one big `app.py`:

- **`models/`** — SQLAlchemy models only (`User`, `Game`). No business logic.
- **`routes/`** — Flask blueprints. Each function handles an HTTP
  request/response and delegates actual logic to `services/`.
- **`services/`** — Business logic: game rules, scoring, statistics
  calculations. Framework-agnostic-ish and easy to unit test on their own.
- **`templates/`** — Jinja2 templates, one `base.html` layout the rest extend.
- **`static/`** — CSS and vanilla JS, split by purpose (`game.js` for
  gameplay, `dashboard.js` for charts).

**Why this split matters for security:** every place that fetches a `Game`
row goes through `services/game_service.get_user_game(user, game_id)`,
which filters by `user_id` — so there's exactly one place in the whole app
where "can this user see this game?" is decided, instead of that check
being duplicated (and potentially forgotten) in multiple routes.

**Why the secret number is safe:** `Game.secret_number` is only read
inside `services/game_service.py`. `Game.to_public_dict()` — the only
method that turns a game into JSON — explicitly omits `secret_number`
while `status == "in_progress"`, and the `game.html` template never prints
`game.secret_number` unless the game has already ended.

---

## 📁 Folder Structure

```text
number-guessing-game/
│
├── app.py                   # App factory, blueprint registration, error handlers
├── config.py                 # Config class + DIFFICULTY_LEVELS
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── models/
│   ├── __init__.py           # Shared `db = SQLAlchemy()` instance
│   ├── user.py                # User model (auth, password hashing)
│   └── game.py                 # Game model (secret number, history, score)
│
├── routes/
│   ├── auth.py                # /register /login /logout
│   ├── main.py                 # / /home /profile
│   ├── game.py                  # /game /game/start /game/<id> /game/<id>/guess
│   └── dashboard.py              # /dashboard /history
│
├── services/
│   ├── game_service.py         # Game rules + scoring (calculate_score)
│   └── statistics_service.py    # Dashboard / profile stats + chart data
│
├── templates/
│   ├── base.html, login.html, register.html, home.html,
│   ├── game.html, dashboard.html, history.html, profile.html, errors.html
│
├── static/
│   ├── css/style.css
│   ├── js/game.js               # AJAX guess submission
│   └── js/dashboard.js           # Chart.js setup
│
└── instance/
    └── database.db             # Created automatically on first run
```

---

## 🚀 Installation

### 1. Clone / open the project folder

```bash
cd number-guessing-game
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
# macOS / Linux
source venv/bin/activate

# Windows (Command Prompt)
venv\Scripts\activate.bat

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env

```

Then open `.env` and set a real `SECRET_KEY` (you can generate one with):

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Run the app

```bash
python app.py
```

The app creates `instance/database.db` automatically on first run and
starts at:

```text
http://127.0.0.1:5000
```

Register an account, then start playing.

---

## 🗄️ Database

SQLite, via Flask-SQLAlchemy. Two tables:

**`users`**: `id, username, email, password_hash, created_at`

**`games`**: `id, user_id, difficulty, min_number, max_number,
attempts_allowed, secret_number, guesses_used, guess_history, status,
result, score, started_at, finished_at, time_taken, created_at`

`games.user_id` is a foreign key to `users.id` (one user → many games).
The database file is created automatically — no manual migration step is
needed for this project's scope.

---

## 📸 Screenshots

_Add screenshots of the login page, game screen, and dashboard here._

---

## 🔭 Future Improvements

The architecture was kept intentionally simple but extensible, so these
can be added later without a rewrite:

- Global leaderboard / rankings across all users
- Multiplayer or head-to-head guessing rooms
- Achievements / badges
- Daily challenges with a shared secret number
- User avatars
- Sound effects on guess feedback
- Additional game modes (e.g. reverse guessing, timed mode)
- Swap SQLite for PostgreSQL for production
- Dockerize the app
- Deploy to a cloud host (Render, Railway, Fly.io, etc.)

---

## 🧪 A Note on Testing

This project was built and reviewed inside a sandboxed environment
without outbound internet access, so `pip install` for Flask-SQLAlchemy /
Flask-Login couldn't be executed there. Every Python file was syntax
checked (`py_compile`), every Jinja2 template was parsed and validated,
every `url_for()` endpoint reference was cross-checked against the actual
route names, and the scoring/game logic was independently verified with
standalone simulations (bisection-search wins, forced losses, invalid
input, boundary guesses). Please run through the checklist below the
first time you start the app locally to confirm everything behaves as
expected in your environment.

**Suggested manual test pass:**
- Register a new account, then try registering the same username/email again (should fail)
- Log out, log back in with the wrong password (should fail), then the right one
- Log in with "remember me" checked, close and reopen the browser
- Play one game per difficulty; try a too-low guess, a too-high guess, a
  correct guess, and (on Easy) deliberately lose by using all 10 attempts
- Try submitting a non-numeric guess and a guess outside the valid range
- Open the dashboard and confirm the cards/charts match your played games
- Open history, filter by difficulty and result, sort by score/guesses/date
- Log in as a second user and confirm you cannot see the first user's
  history or resume their in-progress game by guessing its URL
