import pandas as pd
from csv_manager import append_row, read_csv
from datetime import date


def log_workout(user_id, workout_name, duration, calories, completed):

    workout = {
        "user_id": user_id,
        "date": str(date.today()),
        "workout_plan": workout_name,
        "duration": duration,
        "calories_burned": calories,
        "completed": completed
    }

    append_row("workouts.csv", workout)


def get_workout_history(user_id):

    workouts = read_csv("workouts.csv")

    return workouts[workouts["user_id"] == user_id]


def update_progress(user_id, weight, height):

    bmi = weight / ((height / 100) ** 2)

    progress = {
        "user_id": user_id,
        "date": str(date.today()),
        "weight": weight,
        "bmi": round(bmi, 2)
    }

    append_row("progress.csv", progress)


def get_progress(user_id):

    progress = read_csv("progress.csv")

    return progress[progress["user_id"] == user_id]
def get_weekly_summary(user_id):

    workouts = read_csv("workouts.csv")

    user_workouts = workouts[workouts["user_id"] == user_id]

    if user_workouts.empty:
        return 0, 0, 0

    total_workouts = len(user_workouts)

    total_calories = user_workouts["calories_burned"].sum()

    avg_duration = user_workouts["duration"].mean()

    return total_workouts, total_calories, round(avg_duration, 2)