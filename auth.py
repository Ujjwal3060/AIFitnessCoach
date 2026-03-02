from csv_manager import read_csv, append_row
from security import hash_password, verify_password


def signup_user(name, email, password):

    users = read_csv("users.csv")

    if email in users["email"].values:
        return False, "Email already exists"

    user_id = len(users) + 1

    hashed = hash_password(password)

    user = {
        "user_id": user_id,
        "name": name,
        "email": email,
        "password_hash": hashed
    }

    append_row("users.csv", user)

    return True, "Signup successful"


def login_user(email, password):

    users = read_csv("users.csv")

    user = users[users["email"] == email]

    if user.empty:
        return False, "User not found"

    stored_hash = user.iloc[0]["password_hash"]

    if verify_password(password, stored_hash):
        return True, user.iloc[0]["user_id"]

    return False, "Invalid password"


def save_profile(user_id, age, height, weight, goal, experience):

    profile = {
        "user_id": user_id,
        "age": age,
        "height": height,
        "weight": weight,
        "goal": goal,
        "experience": experience
    }

    append_row("profiles.csv", profile)


def get_profile(user_id):

    profiles = read_csv("profiles.csv")

    profile = profiles[profiles["user_id"] == user_id]

    if profile.empty:
        return None

    return profile.iloc[0]