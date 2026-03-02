import streamlit as st
from auth import signup_user, login_user, save_profile, get_profile
from gemini_engine import generate_workout_plan, generate_diet_plan, generate_weekly_report
from fitness_tracker import log_workout, get_workout_history, update_progress, get_progress, get_weekly_summary


# PAGE CONFIG
st.set_page_config(
    page_title="AI Fitness Coach",
    page_icon="💪",
    layout="wide"
)


# CUSTOM UI STYLE
st.markdown("""
<style>

.stApp {
background: linear-gradient(135deg, #0f172a, #020617);
color: white;
}

h1, h2, h3 {
text-align:center;
}

.big-title {
font-size:50px;
font-weight:bold;
text-align:center;
}

.subtitle {
text-align:center;
font-size:20px;
color:#cbd5f5;
}

.card {
background-color:#111827;
padding:25px;
border-radius:12px;
box-shadow:0px 0px 10px rgba(0,0,0,0.4);
margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None


# TITLE
st.title("AI Fitness Coach")


# SIDEBAR MENU
if st.session_state.logged_in:

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Home",
            "Profile",
            "Workout Plan",
            "Diet Plan",
            "Log Workout",
            "Progress",
            "Weekly Report",
            "Logout"
        ]
    )

else:

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Home",
            "Login",
            "Signup"
        ]
    )


# HOME PAGE
if menu == "Home":

    st.markdown('<p class="big-title">💪 AI Fitness Coach</p>', unsafe_allow_html=True)

    st.markdown('<p class="subtitle">Your Personal AI Powered Fitness Trainer</p>', unsafe_allow_html=True)

    st.markdown("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>🏋️ Workout Plans</h3>
        <p>Generate personalized AI workout routines based on your goals.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>🥗 Diet Recommendations</h3>
        <p>Get AI generated meal plans tailored to your body and fitness goals.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h3>📊 Fitness Tracking</h3>
        <p>Track workouts, calories burned, and progress easily.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    col4, col5 = st.columns(2)

    with col4:
        st.markdown("""
        <div class="card">
        <h3>📈 Progress Monitoring</h3>
        <p>Track your weight and BMI with visual progress charts.</p>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="card">
        <h3>🤖 AI Weekly Reports</h3>
        <p>Get personalized weekly feedback from your AI fitness coach.</p>
        </div>
        """, unsafe_allow_html=True)


# SIGNUP
elif menu == "Signup":

    st.header("Create Account")

    name = st.text_input("Name")

    email = st.text_input("Email")

    password = st.text_input("Password", type="password")

    if st.button("Signup"):

        success, message = signup_user(name, email, password)

        if success:
            st.success(message)

        else:
            st.error(message)


# LOGIN
elif menu == "Login":

    st.header("Login")

    email = st.text_input("Email")

    password = st.text_input("Password", type="password")

    if st.button("Login"):

        success, result = login_user(email, password)

        if success:

            st.session_state.logged_in = True
            st.session_state.user_id = result

            st.success("Login successful")

        else:

            st.error(result)


# PROFILE
elif menu == "Profile":

    st.header("Create Your Fitness Profile")

    age = st.number_input("Age", 10, 100)

    height = st.number_input("Height (cm)", 100, 250)

    weight = st.number_input("Weight (kg)", 30, 200)

    goal = st.selectbox(
        "Fitness Goal",
        ["Weight Loss", "Muscle Gain", "Endurance", "General Fitness"]
    )

    experience = st.selectbox(
        "Experience Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Save Profile"):

        save_profile(
            st.session_state.user_id,
            age,
            height,
            weight,
            goal,
            experience
        )

        st.success("Profile saved successfully!")


# WORKOUT PLAN
elif menu == "Workout Plan":

    profile = get_profile(st.session_state.user_id)

    if profile is None:

        st.warning("Please create your profile first.")

    else:

        if st.button("Generate AI Workout Plan"):

            workout = generate_workout_plan(
                profile["age"],
                profile["height"],
                profile["weight"],
                profile["goal"],
                profile["experience"]
            )

            st.subheader("Your AI Workout Plan")

            st.write(workout)


# DIET PLAN
elif menu == "Diet Plan":

    profile = get_profile(st.session_state.user_id)

    if profile is None:

        st.warning("Please create your profile first.")

    else:

        if st.button("Generate AI Diet Plan"):

            diet = generate_diet_plan(
                profile["age"],
                profile["height"],
                profile["weight"],
                profile["goal"]
            )

            st.subheader("Your AI Diet Plan")

            st.write(diet)


# LOG WORKOUT
elif menu == "Log Workout":

    st.header("Log Your Workout")

    workout_name = st.text_input("Workout Name")

    duration = st.number_input("Duration (minutes)", 5, 300)

    calories = st.number_input("Calories Burned", 0, 2000)

    completed = st.selectbox("Completed", ["Yes", "No"])

    if st.button("Save Workout"):

        log_workout(
            st.session_state.user_id,
            workout_name,
            duration,
            calories,
            completed
        )

        st.success("Workout logged successfully!")

    st.subheader("Workout History")

    history = get_workout_history(st.session_state.user_id)

    if not history.empty:

        st.dataframe(history)


# PROGRESS
elif menu == "Progress":

    st.header("Track Your Progress")

    profile = get_profile(st.session_state.user_id)

    if profile is None:

        st.warning("Please create your profile first.")

    else:

        weight = st.number_input("Current Weight (kg)", 30, 200)

        if st.button("Update Progress"):

            update_progress(
                st.session_state.user_id,
                weight,
                profile["height"]
            )

            st.success("Progress updated!")

        progress = get_progress(st.session_state.user_id)

        if not progress.empty:

            st.subheader("Weight Progress")

            st.line_chart(progress.set_index("date")["weight"])

            st.subheader("BMI History")

            st.dataframe(progress)


# WEEKLY REPORT
elif menu == "Weekly Report":

    st.header("AI Weekly Fitness Report")

    profile = get_profile(st.session_state.user_id)

    workouts, calories, duration = get_weekly_summary(
        st.session_state.user_id
    )

    st.subheader("Weekly Statistics")

    st.write(f"Total Workouts: {workouts}")
    st.write(f"Total Calories Burned: {calories}")
    st.write(f"Average Duration: {duration} minutes")

    if st.button("Generate AI Report"):

        report = generate_weekly_report(
            workouts,
            calories,
            duration,
            profile["goal"]
        )

        st.subheader("AI Coach Feedback")

        st.write(report)


# LOGOUT
elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.user_id = None

    st.success("Logged out successfully")