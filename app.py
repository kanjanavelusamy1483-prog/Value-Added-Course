
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from database import (
    init_db,
    save_tasks,
    get_tasks,
    toggle_task
)

from planner import generate_plan
from exam_data import get_exams
from lesson_data import get_lesson
from rag_agent import answer_question


app = Flask(__name__)

app.secret_key = "exammate-demo-secret-key"


# Initialize database
init_db()


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    exams = get_exams()

    if request.method == "POST":

        try:
            exam = request.form.get("exam")

            duration = int(request.form.get("duration", 30))

            hours = float(request.form.get("hours", 2))

            start_time = request.form.get(
                "start_time",
                "18:00"
            )

            # Validate exam
            if exam not in exams:
                flash("Please select a valid exam.")
                return redirect(url_for("home"))

            if duration not in [30, 60, 90, 180]:
                flash("Please select a valid preparation duration.")
                return redirect(url_for("home"))

            if hours <= 0 or hours > 12:
                flash("Daily study hours must be between 0 and 12.")
                return redirect(url_for("home"))

            # Save user preferences
            session["exam"] = exam
            session["duration"] = duration
            session["hours"] = hours
            session["start_time"] = start_time

            # Generate personalized timetable
            tasks = generate_plan(
                exam,
                hours,
                start_time,
                duration
            )

            # Save timetable in database
            save_tasks(tasks)

            return redirect(url_for("planner_page"))

        except ValueError as error:
            flash(str(error))
            return redirect(url_for("home"))

        except Exception as error:
            app.logger.exception("Planner generation failed")
            flash("Unable to generate timetable. Please try again.")
            return redirect(url_for("home"))

    return render_template(
        "home.html",
        exams=exams
    )


# --------------------------------------------------
# PERSONALIZED STUDY PLANNER
# --------------------------------------------------

@app.route("/planner")
def planner_page():

    tasks = get_tasks()

    return render_template(
        "planner.html",
        tasks=tasks,
        exam=session.get("exam"),
        duration=session.get("duration"),
        hours=session.get("hours"),
        start_time=session.get("start_time")
    )


# --------------------------------------------------
# EXAM DETAILS
# --------------------------------------------------

@app.route("/exam/<exam_key>")
def exam_details(exam_key):

    exams = get_exams()

    exam = exams.get(exam_key)

    if not exam:
        return "Exam details not found", 404

    return render_template(
        "exam_details.html",
        exam=exam
    )


# --------------------------------------------------
# DAILY LESSONS
# --------------------------------------------------

@app.route("/lesson/<path:topic>")
def lesson(topic):

    # Get lesson content for selected topic
    lesson_content = get_lesson(topic)

    # Pass both topic and lesson to HTML
    return render_template(
        "lesson.html",
        topic=topic,
        lesson=lesson_content
    )


# --------------------------------------------------
# PROGRESS DASHBOARD
# --------------------------------------------------

@app.route("/dashboard")
def dashboard():

    tasks = get_tasks()

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    pending = total - completed

    progress = (
        round((completed / total) * 100)
        if total > 0
        else 0
    )

    return render_template(
        "dashboard.html",
        tasks=tasks,
        progress=progress,
        completed=completed,
        pending=pending,
        total=total,
        exam=session.get("exam"),
        exams=get_exams()
    )


# --------------------------------------------------
# MARK TASK AS COMPLETED
# --------------------------------------------------

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):

    toggle_task(task_id)

    return redirect(url_for("dashboard"))


# --------------------------------------------------
# AI STUDY ASSISTANT
# --------------------------------------------------

@app.route("/ask", methods=["POST"])
def ask():

    question = request.form.get(
        "question",
        ""
    ).strip()

    answer = None

    if question:

        try:
            answer = answer_question(question)

        except Exception:
            app.logger.exception("AI assistant failed")
            answer = "Unable to answer right now. Please try again."

    tasks = get_tasks()

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    pending = total - completed

    progress = (
        round((completed / total) * 100)
        if total > 0
        else 0
    )

    return render_template(
        "dashboard.html",
        tasks=tasks,
        progress=progress,
        completed=completed,
        pending=pending,
        total=total,
        question=question,
        answer=answer,
        exam=session.get("exam"),
        exams=get_exams()
    )


# --------------------------------------------------
# RESET TO HOME
# --------------------------------------------------

@app.route("/home")
def go_home():

    return redirect(url_for("home"))


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )


