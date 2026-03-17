# PyQuiz — Python Knowledge Quiz App

A sleek web-based quiz application built with **Flask** that tests Python programming knowledge through multiple-choice questions.

---

## Features

- 10 randomized Python MCQ questions (shuffled each run)
- One question at a time with a live progress bar
- Score calculation with grade and percentage
- Answer review after submission (show/hide toggle)
- Restart quiz without refreshing
- Keyboard shortcuts (A/B/C/D to select, Enter to submit)
- Error handling for unanswered questions
- Fully responsive dark-themed UI

---

## Project Structure

```
quiz_app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── templates/
│   ├── base.html           # Base layout template
│   ├── index.html          # Homepage
│   ├── quiz.html           # Quiz question page
│   └── results.html        # Results & review page
└── static/
    ├── css/
    │   └── style.css       # All styles
    └── js/
        └── main.js         # Frontend interactions
```

---

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- pip

### 2. Create a Virtual Environment (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Open in Browser
Visit: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## How It Works

1. **Homepage** — Shows quiz info and a Start button
2. **Quiz** — Displays one question at a time; validates that an answer is selected
3. **Results** — Shows score, percentage, grade, and optional answer review

## Grading Scale

| Score | Grade |
|-------|-------|
| 80–100% | Excellent |
| 60–79%  | Good |
| 40–59%  | Average |
| 0–39%   | Needs Improvement |

---

## Bonus Features Implemented

- ✅ Restart quiz at any time
- ✅ Show/hide correct answers after submission
- ✅ Keyboard shortcuts (A, B, C, D, Enter)
- ✅ Randomized question order
- ✅ Animated score ring on results page
- ✅ Error handling for skipped answers
