from flask import Flask, render_template, request
from utils.agent import ai_decision
from utils.trust import generate_confidence, generate_explanation
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    task = request.form.get('task')

    if not task or task.strip() == "":
        return render_template('index.html', error="Please enter a valid task")

    decision = ai_decision(task)
    confidence = generate_confidence(task)
    explanation = generate_explanation(task, decision)

    return render_template(
        'result.html',
        task=task,
        decision=decision,
        confidence=confidence,
        explanation=explanation
    )


@app.route('/action', methods=['POST'])
def action():
    task = request.form.get('task')
    decision = request.form.get('decision')
    user_action = request.form.get('action')
    confidence = request.form.get('confidence')  # SAME VALUE

    with open("logs.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | Task: {task} | AI Decision: {decision} | User Action: {user_action}\n")

    explanation = f"User selected: {user_action}. Decision recorded successfully."

    return render_template(
        'result.html',
        task=task,
        decision=decision,
        confidence=confidence,
        explanation=explanation
    )


if __name__ == "__main__":
    app.run(debug=True)