import streamlit as st
import json
import os

# ---------- File Path ----------
PROFILE_PATH = "user_profile.json"

# ---------- Functions ----------
def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return round(weight / (height_m ** 2), 2)

def load_profile():
    if os.path.exists(PROFILE_PATH):
        with open(PROFILE_PATH, "r") as f:
            return json.load(f)
    return None

def save_profile(profile_data):
    with open(PROFILE_PATH, "w") as f:
        json.dump(profile_data, f, indent=4)

# ---------- Load or Create Profile ----------
profile = load_profile()

if profile:
    # ---------- Dashboard View ----------
    st.title("👤 Your Fitness Profile")
    st.success("Profile loaded successfully!")

    st.markdown("### 📋 Summary")
    st.markdown(f"""
    - **Name**: {profile['name'] or 'N/A'}
    - **Age**: {profile['age']}
    - **Gender**: {profile['gender']}
    - **Height**: {profile['height_cm']} cm
    - **Starting Weight**: {profile['starting_weight']} kg
    - **Goal**: {profile['goal']}
    - **BMI**: {profile['bmi']}
    """)

    st.info("To reset your profile, delete the `user_profile.json` file from your folder.")
else:
    # ---------- Onboarding Form ----------
    st.title("Welcome to MyTracker")
    st.subheader("Please Enter Your Details")

    with st.form("onboarding_form"):
        name = st.text_input("Name (optional)")
        age = st.number_input("Age", min_value=15, max_value=100, value= 25, step=1)
        gender = st.radio("Gender", ["Male", "Female", "Other"])
        height_cm = st.number_input("Height (in cm)", min_value=100, max_value=250, value= 150, step=1)
        starting_weight = st.number_input("Starting Weight (in kg)", min_value=20.0, max_value=200.0, value= 75, step=0.1)
        goal = st.selectbox("What is your goal?", ["Weight Loss", "Weight Gain", "Maintain Weight"])

        submitted = st.form_submit_button("Save My Profile")

        if submitted:
            bmi = calculate_bmi(starting_weight, height_cm)
            profile_data = {
                "name": name,
                "age": age,
                "gender": gender,
                "height_cm": height_cm,
                "starting_weight": starting_weight,
                "goal": goal,
                "bmi": bmi
            }
            save_profile(profile_data)
            st.success("Your Profile has been saved! Please refresh the app to see your dashboard.")