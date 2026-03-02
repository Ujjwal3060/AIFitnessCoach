import google.generativeai as genai

genai.configure(api_key="AIzaSyCbfbl9y7mnw3dUjPis35o8ZXAmDmGnXV4")

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_workout_plan(age, height, weight, goal, experience):

    prompt = f"""
You are a professional fitness coach.

Generate a structured 7-day workout plan.

User details:
Age: {age}
Height: {height} cm
Weight: {weight} kg
Goal: {goal}
Experience: {experience}

Include:
• Cardio
• Strength training
• Flexibility
• Sets and reps
• Duration
"""

    response = model.generate_content(prompt)

    return response.text


def generate_diet_plan(age, height, weight, goal):

    prompt = f"""
Create a simple healthy diet plan.

User details:
Age: {age}
Height: {height}
Weight: {weight}
Goal: {goal}

Include:
Breakfast
Lunch
Dinner
Healthy snacks
"""

    response = model.generate_content(prompt)

    return response.text


def generate_weekly_report(workouts, calories, duration, goal):

    prompt = f"""
You are an AI fitness coach.

Analyze the following weekly workout data.

Workouts completed: {workouts}
Calories burned: {calories}
Average workout duration: {duration} minutes
Fitness goal: {goal}

Provide:

1. Performance summary
2. Positive feedback
3. Improvement suggestion
"""

    response = model.generate_content(prompt)

    return response.text