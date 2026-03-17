from flask import Flask, render_template, request, session, redirect, url_for
import random
from datetime import timedelta


app = Flask(__name__)
app.secret_key = 'quiz_secret_key_2024'

QUESTIONS = [
    {
        "id": 1,
        "question": "What is the correct way to create a function in Python?",
        "options": ["function myFunc():", "def myFunc():", "create myFunc():", "func myFunc():"],
        "answer": "def myFunc():"
    },
    {
        "id": 2,
        "question": "Which data type is used to store a sequence of characters in Python?",
        "options": ["int", "char", "str", "text"],
        "answer": "str"
    },
    {
        "id": 3,
        "question": "What does the 'len()' function do in Python?",
        "options": [
            "Returns the largest element",
            "Returns the number of items in an object",
            "Converts to lowercase",
            "Checks if a list is empty"
        ],
        "answer": "Returns the number of items in an object"
    },
    {
        "id": 4,
        "question": "Which of the following is used to handle exceptions in Python?",
        "options": ["try/catch", "try/except", "catch/throw", "error/handle"],
        "answer": "try/except"
    },
    {
        "id": 5,
        "question": "What is the output of: print(type([]))?",
        "options": ["<class 'tuple'>", "<class 'dict'>", "<class 'list'>", "<class 'array'>"],
        "answer": "<class 'list'>"
    },
    {
        "id": 6,
        "question": "Which keyword is used to create a class in Python?",
        "options": ["object", "struct", "class", "define"],
        "answer": "class"
    },
    {
        "id": 7,
        "question": "What is the result of 7 // 2 in Python?",
        "options": ["3.5", "4", "3", "2"],
        "answer": "3"
    },
    {
        "id": 8,
        "question": "Which built-in function converts a string to an integer?",
        "options": ["str()", "float()", "int()", "num()"],
        "answer": "int()"
    },
    {
        "id": 9,
        "question": "What does 'pip' stand for in Python?",
        "options": [
            "Python Installation Package",
            "Pip Installs Packages",
            "Python Import Protocol",
            "Package Index Python"
        ],
        "answer": "Pip Installs Packages"
    },
    {
        "id": 10,
        "question": "Which of the following creates an empty dictionary?",
        "options": ["[]", "()", "{}", "set()"],
        "answer": "{}"
    }
]


@app.route('/')
def index():
    return render_template('index.html')

@app.before_request
def make_session_permanent():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(days=1)
    # app.permanent_session_lifetime = timedelta(minutes=5)


@app.route('/session')
def session_data():
    return render_template('viewsession.html')

@app.route('/start', methods=['GET','POST'])
def start():
    session.clear()
    shuffled = random.sample(QUESTIONS, len(QUESTIONS))
    session['questions'] = shuffled
    session['current'] = 0
    session['score'] = 0
    session['answers'] = []
    return redirect(url_for('quiz'))


@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'questions' not in session:
        return redirect(url_for('index'))
    

    questions = session['questions']
    current = session.get('current', 0)

    if request.method == 'POST':
        selected = request.form.get('answer', '').strip()
        q = questions[current]

        if not selected:
            error = "Please select an answer before proceeding."
            return render_template('quiz.html',
                                   question=q,
                                   current=current + 1,
                                   total=len(questions),
                                   error=error)

        is_correct = selected == q['answer']
        if is_correct:
            session['score'] = session.get('score', 0) + 1

        answers = session.get('answers', [])
        answers.append({
            'question': q['question'],
            'selected': selected,
            'correct': q['answer'],
            'is_correct': is_correct,
            'options': q['options']
        })
        session['answers'] = answers
        session['current'] = current + 1
        session.modified = True

        if session['current'] >= len(questions):
            return redirect(url_for('results'))

        return redirect(url_for('quiz'))

    if current >= len(questions):
        return redirect(url_for('results'))

    q = questions[current]
    return render_template('quiz.html',
                           question=q,
                           current=current + 1,
                           total=len(questions),
                        #    error=error,
                            selected=None)


@app.route('/results')
def results():
    if 'score' not in session:
        return redirect(url_for('index'))

    score = session.get('score', 0)
    answers = session.get('answers', [])
    total = len(answers)
    percentage = round((score / total) * 100) if total > 0 else 0

    if percentage >= 80:
        grade = "Excellent"
        grade_class = "grade-excellent"
    elif percentage >= 60:
        grade = "Good"
        grade_class = "grade-good"
    elif percentage >= 40:
        grade = "Average"
        grade_class = "grade-average"
    else:
        grade = "Needs Improvement"
        grade_class = "grade-poor"

    return render_template('results.html',
                           score=score,
                           total=total,
                           percentage=percentage,
                           grade=grade,
                           grade_class=grade_class,
                           answers=answers)


@app.errorhandler(404)
def not_found(e):
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
