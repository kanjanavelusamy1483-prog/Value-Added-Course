
from datetime import datetime, timedelta
from exam_data import get_exams


def add_minutes(time_string, minutes):
    current = datetime.strptime(time_string, "%H:%M")
    result = current + timedelta(minutes=minutes)
    return result.strftime("%H:%M")


def generate_plan(exam, hours, start_time, duration):
    exams = get_exams()

    if exam not in exams:
        raise ValueError("Invalid exam selected")

    if hours <= 0 or duration <= 0:
        raise ValueError("Hours and duration must be positive")

    subjects = exams[exam]["subjects"]

    # Flatten official subjects and topics into a study sequence
    topic_list = []

    for subject, topics in subjects.items():
        for topic in topics:
            topic_list.append({
                "subject": subject,
                "topic": topic
            })

    tasks = []

    total_minutes = int(hours * 60)

    # Reserve time for revision and practice
    if total_minutes >= 60:
        study_minutes = int(total_minutes * 0.80)
        revision_minutes = total_minutes - study_minutes
    else:
        study_minutes = total_minutes
        revision_minutes = 0

    blocks = max(1, min(4, round(hours)))
    block_minutes = max(1, study_minutes // blocks)

    topic_index = 0

    for day in range(1, duration + 1):

        current_time = start_time

        # Every 7th day is revision and practice day
        if day % 7 == 0:
            tasks.append({
                "day": day,
                "subject": "Weekly Revision",
                "topic": "Revise previous topics and take a mock test",
                "start_time": current_time,
                "end_time": add_minutes(current_time, total_minutes),
                "completed": 0
            })
            continue

        for block in range(blocks):

            if topic_index >= len(topic_list):
                topic_index = 0

            selected = topic_list[topic_index]
            end_time = add_minutes(current_time, block_minutes)

            tasks.append({
                "day": day,
                "subject": selected["subject"],
                "topic": selected["topic"],
                "start_time": current_time,
                "end_time": end_time,
                "completed": 0
            })

            current_time = end_time
            topic_index += 1

        if revision_minutes > 0:
            end_time = add_minutes(current_time, revision_minutes)

            tasks.append({
                "day": day,
                "subject": "Daily Revision",
                "topic": "Revise today's lessons and practice MCQs",
                "start_time": current_time,
                "end_time": end_time,
                "completed": 0
            })

    return tasks




  

