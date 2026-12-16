
import streamlit as st
import joblib
import sys
import sklearn
import numpy
import scipy
import pandas as pd
st.write("Python:", sys.version)
st.write("Scikit-learn:", sklearn.__version__)
st.write("NumPy:", numpy.__version__)
st.write("SciPy:", scipy.__version__)

model = joblib.load("best_airline_satisfaction_model_compressed.pkl")

st.set_page_config(
    page_title="Airline Passenger Satisfaction",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Airline Passenger Satisfaction Prediction")
st.write(
    "Enter passenger travel details and service ratings "
    "to predict passenger satisfaction."
)

st.info(
    "This model predicts satisfaction based on a completed "
    "passenger experience and recorded service ratings."
)

st.header("Passenger Information")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    customer_type = st.selectbox(
        "Customer Type",
        ["Loyal Customer", "disloyal Customer"]
    )
    age = st.number_input("Age", min_value=7, max_value=100, value=30)
    travel_type = st.selectbox(
        "Type of Travel",
        ["Business travel", "Personal Travel"]
    )
    travel_class = st.selectbox(
        "Class",
        ["Business", "Eco", "Eco Plus"]
    )
    flight_distance = st.number_input(
        "Flight Distance", min_value=1, value=1000
    )

with col2:
    departure_delay = st.number_input(
        "Departure Delay (minutes)", min_value=0, value=0
    )
    arrival_delay = st.number_input(
        "Arrival Delay (minutes)", min_value=0, value=0
    )

st.header("Passenger Service Ratings")
st.caption("Select a rating from 0 to 5, where 5 is the highest rating.")

col1, col2 = st.columns(2)

with col1:
    departure_arrival_convenience = st.slider(
        "Departure and Arrival Time Convenience", 0, 5, 3
    )
    online_booking = st.slider("Ease of Online Booking", 0, 5, 3)
    checkin = st.slider("Check-in Service", 0, 5, 3)
    online_boarding = st.slider("Online Boarding", 0, 5, 3)
    gate_location = st.slider("Gate Location", 0, 5, 3)
    onboard_service = st.slider("On-board Service", 0, 5, 3)
    seat_comfort = st.slider("Seat Comfort", 0, 5, 3)

with col2:
    leg_room = st.slider("Leg Room Service", 0, 5, 3)
    cleanliness = st.slider("Cleanliness", 0, 5, 3)
    food_drink = st.slider("Food and Drink", 0, 5, 3)
    inflight_service = st.slider("In-flight Service", 0, 5, 3)
    wifi = st.slider("In-flight Wifi Service", 0, 5, 3)
    entertainment = st.slider("In-flight Entertainment", 0, 5, 3)
    baggage = st.slider("Baggage Handling", 1, 5, 3)

if st.button("Predict Passenger Satisfaction", type="primary"):

    input_data = pd.DataFrame([{
        "Gender": gender,
        "Customer Type": customer_type,
        "Age": age,
        "Type of Travel": travel_type,
        "Class": travel_class,
        "Flight Distance": flight_distance,
        "Departure Delay": departure_delay,
        "Arrival Delay": arrival_delay,
        "Departure and Arrival Time Convenience": departure_arrival_convenience,
        "Ease of Online Booking": online_booking,
        "Check-in Service": checkin,
        "Online Boarding": online_boarding,
        "Gate Location": gate_location,
        "On-board Service": onboard_service,
        "Seat Comfort": seat_comfort,
        "Leg Room Service": leg_room,
        "Cleanliness": cleanliness,
        "Food and Drink": food_drink,
        "In-flight Service": inflight_service,
        "In-flight Wifi Service": wifi,
        "In-flight Entertainment": entertainment,
        "Baggage Handling": baggage,
        "Departure_Delayed": int(departure_delay > 0),
        "Arrival_Delayed": int(arrival_delay > 0)
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Passenger is likely to be SATISFIED 😊")
    else:
        st.warning("Passenger is likely to be NEUTRAL OR DISSATISFIED")

st.divider()
st.caption("Machine Learning Major Project | Airline Passenger Satisfaction")
